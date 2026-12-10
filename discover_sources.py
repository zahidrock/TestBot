"""
Autonomous IPTV Discovery & Typed Stream Importer Engine (V8.2)
- Discovers candidate playlists, direct streams (.m3u8, .mpd, .ts, media),
  and JSON/API endpoints from seed domains (including aynaott, jagobd,
  GitHub/IPTV feeds, and optional extra seed URLs) plus existing sources.
- Classifies discovered outputs into distinct typed buckets:
    1. playlists: M3U / M3U8 playlist feeds
    2. direct_streams: direct TS (.ts), HLS manifest (.m3u8), DASH (.mpd), or live media streams
    3. json_api_streams: JSON / API endpoints returning stream entries
- Prevents direct TS / JSON API URLs from being treated as M3U playlist feeds and lost.
- Provides `import_typed_discovery_into_main()` so the Main Engine imports each
  type cleanly into M3U channel entries.
"""
from __future__ import annotations

import json
import os
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

DISCOVERED_SOURCES_JSON = Path(os.getenv("DISCOVERED_SOURCES_JSON", "discovered_sources.json"))
IMPORTED_PLAYLIST_M3U = Path(os.getenv("DISCOVERED_IMPORTED_M3U", "discovered_imported.m3u"))
MAX_WORKERS = max(4, min(20, int(os.getenv("DISCOVERY_WORKERS", "12"))))
HTTP_TIMEOUT = max(3.0, min(20.0, float(os.getenv("DISCOVERY_TIMEOUT", "7.0"))))
MAX_DISCOVERY_SEEDS = max(5, min(200, int(os.getenv("MAX_DISCOVERY_SEEDS", "60"))))

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

DEFAULT_SEED_DOMAINS_AND_FEEDS: List[str] = [
    "https://aynaott.com",
    "https://www.aynaott.com",
    "https://jagobd.com",
    "https://www.jagobd.com",
    "https://iptv-org.github.io/iptv/countries/bd.m3u",
    "https://iptv-org.github.io/iptv/countries/in.m3u",
    "https://iptv-org.github.io/iptv/languages/ben.m3u",
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u",
]

STREAM_PATH_HINTS = (
    ".m3u8",
    ".m3u",
    ".mpd",
    ".ts",
    "/live/",
    "/hls/",
    "/stream",
    "playlist.m3u8",
    "index.m3u8",
    "master.m3u8",
    "chunklist",
)

URL_RE = re.compile(r"https?://[^\s'\"<>()\]]+", re.I)
HREF_SRC_RE = re.compile(r"""(?:href|src|data-src|data-url|file|url)\s*[:=]\s*['"]([^'"]+)['"]""", re.I)

EXCLUDED_DOMAINS = (
    "example.com",
    "localhost",
    "127.0.0.1",
    "w3.org",
    "schema.org",
    "epgshare.online",
    "xmltv",
    "facebook.com",
    "twitter.com",
    "x.com",
    "instagram.com",
    "youtube.com",
    "youtu.be",
    "google.com",
    "gstatic.com",
    "cloudflare.com",
)


def log(msg: str) -> None:
    print(f"[DiscoveryV8.2] {msg}", flush=True)


def load_json_dict(path: Path) -> Dict[str, Any]:
    try:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception as exc:
        log(f"Failed to read {path}: {exc}")
    return {}


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(content, encoding="utf-8")
    os.replace(tmp_path, path)


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    atomic_write_text(path, json.dumps(payload, ensure_ascii=False, indent=2))


def clean_url(raw_u: str, base_url: str = "") -> str:
    if not raw_u or not isinstance(raw_u, str):
        return ""
    u = (
        raw_u.replace("\\/", "/")
        .replace("\\u002f", "/")
        .replace("\\u002F", "/")
        .strip()
        .rstrip(".,;'\"])}> ")
    )
    if not u or u.startswith(("#", "javascript:", "data:", "mailto:")):
        return ""
    if u.startswith(("http://", "https://")):
        return u
    if base_url:
        return urllib.parse.urljoin(base_url, u)
    return ""


def is_excluded_url(url: str) -> bool:
    low = (url or "").lower()
    if any(dom in low for dom in EXCLUDED_DOMAINS):
        return True
    parsed = urllib.parse.urlparse(low)
    if parsed.path.endswith((".css", ".js", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".woff", ".woff2", ".ttf")):
        return True
    return False


def http_get_sample(url: str, max_bytes: int = 524288, timeout: float = HTTP_TIMEOUT) -> Tuple[int, Dict[str, str], bytes, str]:
    headers = {
        "User-Agent": UA,
        "Accept": "*/*",
        "Connection": "close",
    }
    try:
        req = urllib.request.Request(url, headers=headers, method="GET")
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            status = int(getattr(resp, "status", 200) or 200)
            final_url = resp.geturl() or url
            hdrs = {str(k).lower(): str(v) for k, v in (resp.headers.items() if resp.headers else [])}
            data = resp.read(max_bytes) if max_bytes > 0 else resp.read()
            return status, hdrs, data or b"", final_url
    except urllib.error.HTTPError as exc:
        hdrs = {str(k).lower(): str(v) for k, v in (exc.headers.items() if exc.headers else [])}
        return int(exc.code), hdrs, b"", exc.geturl() or url
    except Exception:
        return 0, {}, b"", url


def collect_seed_targets(existing_data: Optional[Dict[str, Any]] = None) -> List[str]:
    seeds: List[str] = []
    seen: Set[str] = set()

    def add_seed(raw: Any) -> None:
        if len(seeds) >= MAX_DISCOVERY_SEEDS:
            return
        u = clean_url(str(raw or ""))
        if u and not is_excluded_url(u) and u not in seen:
            seen.add(u)
            seeds.append(u)

    env_seeds = os.getenv("DISCOVERY_EXTRA_SEEDS", "")
    for part in re.split(r"[,\n;]+", env_seeds):
        add_seed(part)

    for s in DEFAULT_SEED_DOMAINS_AND_FEEDS:
        add_seed(s)

    if isinstance(existing_data, dict):
        for key in ("playlists", "direct_streams", "json_api_streams", "all_bot_playlists", "all_upstream_sources"):
            items = existing_data.get(key)
            if isinstance(items, list):
                for x in items[:25]:
                    add_seed(x.get("url") if isinstance(x, dict) else x)

    return seeds


def scrape_seed_for_candidates(seed_url: str) -> List[str]:
    """
    Fetches a seed page, feed, or domain and extracts candidate playlist,
    direct stream, and JSON/API URLs.
    """
    found: List[str] = []
    seen: Set[str] = set()

    def add_found(u: str) -> None:
        cleaned = clean_url(u, seed_url)
        if cleaned and not is_excluded_url(cleaned) and cleaned not in seen:
            seen.add(cleaned)
            found.append(cleaned)

    add_found(seed_url)

    st, _, data, final_url = http_get_sample(seed_url, max_bytes=786432, timeout=HTTP_TIMEOUT)
    if st not in (200, 206) or not data:
        return found

    if final_url and final_url != seed_url:
        add_found(final_url)

    txt = data.decode("utf-8", errors="ignore")
    base = final_url or seed_url
    seed_host = (urllib.parse.urlparse(base).hostname or "").lower()

    for line in txt.splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            u = clean_url(s, base)
            if u and any(hint in u.lower() for hint in STREAM_PATH_HINTS):
                add_found(u)

    for match in URL_RE.findall(txt):
        u = clean_url(match, base)
        if not u:
            continue
        low_u = u.lower()
        u_host = (urllib.parse.urlparse(u).hostname or "").lower()
        if any(hint in low_u for hint in STREAM_PATH_HINTS) or (seed_host and u_host == seed_host and any(k in low_u for k in ("tv", "live", "channel", "watch", "player", "api", "json"))):
            add_found(u)

    for attr_match in HREF_SRC_RE.findall(txt):
        u = clean_url(attr_match, base)
        if not u:
            continue
        low_u = u.lower()
        if any(hint in low_u for hint in STREAM_PATH_HINTS) or any(k in low_u for k in ("tv", "live", "channel", "watch", "player", "api", "json")):
            add_found(u)

    return found


def classify_discovery_url(url: str, sample_bytes: bytes = b"", headers: Optional[Dict[str, str]] = None) -> str:
    """
    Classifies a URL into one of three distinct discovery categories:
      - 'playlists': M3U / M3U8 playlist feeds
      - 'direct_streams': direct TS (.ts), HLS manifest (.m3u8), DASH (.mpd), or live media streams
      - 'json_api_streams': JSON / API endpoints
    """
    cleaned = (url or "").strip()
    parsed = urllib.parse.urlparse(cleaned)
    path_low = parsed.path.lower()
    ctype = (headers or {}).get("content-type", "").lower()
    txt = sample_bytes.decode("utf-8", errors="ignore") if sample_bytes else ""
    low_txt = txt.lstrip().lower()

    if (
        path_low.endswith((".json", ".api"))
        or "/api/" in path_low
        or "application/json" in ctype
        or low_txt.startswith(("{", "["))
    ):
        try:
            if low_txt.startswith(("{", "[")):
                json.loads(txt)
                return "json_api_streams"
        except Exception:
            pass
        if path_low.endswith((".json", ".api")) or "/api/" in path_low or "application/json" in ctype:
            return "json_api_streams"

    has_extinf = "#extinf" in low_txt
    has_extm3u = "#extm3u" in low_txt
    has_ext_x_stream = "#ext-x-stream-inf" in low_txt
    has_ext_x_target = "#ext-x-targetduration" in low_txt

    if path_low.endswith((".m3u", ".m3u8")):
        if has_extinf or (has_extm3u and not has_ext_x_stream and not has_ext_x_target and txt.count("http") > 2):
            return "playlists"
        if has_extm3u:
            return "direct_streams"
        return "playlists"

    if path_low.endswith((".ts", ".mpd", ".m4s", ".aac", ".mp3")) or (
        sample_bytes and (
            sample_bytes[0] == 0x47
            or (len(sample_bytes) >= 8 and sample_bytes[4:8] in (b"ftyp", b"moof", b"mdat"))
            or "<mpd" in low_txt
            or has_extm3u
        )
    ):
        return "direct_streams"

    return "playlists"


def build_typed_discovery_buckets(
    candidate_urls: Iterable[str],
    probe_samples: bool = True,
) -> Dict[str, List[str]]:
    """
    Partitions candidate URLs into `playlists`, `direct_streams`, and `json_api_streams`.
    """
    unique_urls: List[str] = []
    seen: Set[str] = set()
    for raw in (candidate_urls or []):
        u = clean_url(str(raw or ""))
        if not u or is_excluded_url(u):
            continue
        if u not in seen:
            seen.add(u)
            unique_urls.append(u)

    samples: Dict[str, Tuple[bytes, Dict[str, str], str]] = {}
    if probe_samples and unique_urls:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            fmap = {pool.submit(http_get_sample, u, 131072, HTTP_TIMEOUT): u for u in unique_urls[:160]}
            for fut in as_completed(fmap):
                u = fmap[fut]
                try:
                    st, hdrs, data, final_u = fut.result()
                    if st in (200, 206):
                        samples[u] = (data, hdrs, final_u)
                except Exception:
                    pass

    buckets: Dict[str, List[str]] = {
        "playlists": [],
        "direct_streams": [],
        "json_api_streams": [],
    }
    bucket_seen: Dict[str, Set[str]] = {k: set() for k in buckets}

    for u in unique_urls:
        data, hdrs, final_u = samples.get(u, (b"", {}, u))
        kind = classify_discovery_url(final_u or u, sample_bytes=data, headers=hdrs)
        target_u = final_u or u
        if target_u not in bucket_seen[kind]:
            bucket_seen[kind].add(target_u)
            buckets[kind].append(target_u)

    return buckets


def _infer_channel_name_from_url(url: str, fallback_prefix: str = "Channel") -> str:
    parsed = urllib.parse.urlparse(url)
    stem = Path(parsed.path).stem
    cleaned = re.sub(r"[_-]+", " ", stem).strip()
    if cleaned and cleaned.lower() not in ("index", "playlist", "master", "live", "stream", "chunklist"):
        return cleaned.title()
    host_parts = (parsed.hostname or fallback_prefix).split(".")
    host_label = host_parts[0] if host_parts else fallback_prefix
    return f"{fallback_prefix} ({host_label})"


def parse_playlist_feed_to_entries(feed_url: str, default_group: str = "Bangla") -> List[Dict[str, str]]:
    status, _, data, final_url = http_get_sample(feed_url, max_bytes=2_000_000, timeout=HTTP_TIMEOUT)
    if status not in (200, 206) or not data:
        return []
    txt = data.decode("utf-8", errors="ignore")
    entries: List[Dict[str, str]] = []
    pending_extinf = ""
    for raw_line in txt.splitlines():
        line = raw_line.strip()
        if not line or line.upper().startswith("#EXTM3U"):
            continue
        if line.upper().startswith("#EXTINF"):
            pending_extinf = line
            continue
        if line.startswith("#"):
            continue
        stream_u = clean_url(line, final_url or feed_url)
        if stream_u:
            name = _infer_channel_name_from_url(stream_u, "Playlist")
            grp = default_group
            if "," in pending_extinf:
                name = pending_extinf.split(",", 1)[1].strip() or name
            m_grp = re.search(r'group-title="([^"]*)"', pending_extinf, re.I)
            if m_grp and m_grp.group(1).strip():
                grp = m_grp.group(1).strip()
            entries.append({
                "name": name,
                "group": grp,
                "url": stream_u,
                "source_type": "playlist",
                "source_url": feed_url,
            })
            pending_extinf = ""
    return entries


def convert_direct_stream_to_entry(stream_url: str, default_group: str = "Direct TS") -> Dict[str, str]:
    """
    Converts a direct TS / HLS / DASH stream URL directly into an M3U channel entry
    instead of treating it as an M3U playlist feed.
    """
    cleaned = clean_url(stream_url)
    name = _infer_channel_name_from_url(cleaned, "Direct Stream")
    return {
        "name": name,
        "group": default_group,
        "url": cleaned,
        "source_type": "direct_stream",
        "source_url": cleaned,
    }


def _extract_streams_from_json_obj(obj: Any, base_url: str, out: List[Tuple[str, str, str]]) -> None:
    if isinstance(obj, list):
        for item in obj:
            _extract_streams_from_json_obj(item, base_url, out)
    elif isinstance(obj, dict):
        name = str(obj.get("name") or obj.get("title") or obj.get("tvg_name") or "").strip()
        group = str(obj.get("group") or obj.get("category") or obj.get("group_title") or "JSON API").strip()
        for key in ("url", "stream_url", "m3u8", "hls", "mpd", "ts", "link"):
            val = obj.get(key)
            if isinstance(val, str):
                u = clean_url(val, base_url)
                if u:
                    ch_name = name or _infer_channel_name_from_url(u, "API Stream")
                    out.append((ch_name, group, u))
        for val in obj.values():
            if isinstance(val, (dict, list)):
                _extract_streams_from_json_obj(val, base_url, out)


def parse_json_api_to_entries(api_url: str, default_group: str = "JSON API") -> List[Dict[str, str]]:
    status, _, data, final_url = http_get_sample(api_url, max_bytes=2_000_000, timeout=HTTP_TIMEOUT)
    if status not in (200, 206) or not data:
        return []
    txt = data.decode("utf-8", errors="ignore")
    extracted: List[Tuple[str, str, str]] = []
    try:
        parsed = json.loads(txt)
        _extract_streams_from_json_obj(parsed, final_url or api_url, extracted)
    except Exception:
        for m in URL_RE.findall(txt):
            u = clean_url(m, final_url or api_url)
            if u and any(ext in u.lower() for ext in (".m3u8", ".mpd", ".ts")):
                extracted.append((_infer_channel_name_from_url(u, "API Stream"), default_group, u))

    entries: List[Dict[str, str]] = []
    seen: Set[str] = set()
    for name, grp, u in extracted:
        if u not in seen:
            seen.add(u)
            entries.append({
                "name": name,
                "group": grp or default_group,
                "url": u,
                "source_type": "json_api_stream",
                "source_url": api_url,
            })
    return entries


def render_imported_m3u(entries: Iterable[Dict[str, str]]) -> str:
    lines: List[str] = ['#EXTM3U url-tvg="" x-tvg-url=""']
    seen: Set[str] = set()
    for item in (entries or []):
        if not isinstance(item, dict):
            continue
        u = str(item.get("url") or "").strip()
        if not u or u in seen:
            continue
        seen.add(u)
        name = str(item.get("name") or "Live TV").strip()
        grp = str(item.get("group") or "General").strip()
        lines.append(f'#EXTINF:-1 group-title="{grp}",{name}')
        lines.append(u)
    return "\n".join(lines) + "\n"


def import_typed_discovery_into_main(
    discovery_payload: Dict[str, Any],
    out_m3u_path: Path = IMPORTED_PLAYLIST_M3U,
) -> Dict[str, Any]:
    """
    Imports each typed bucket (`playlists`, `direct_streams`, `json_api_streams`)
    into unified M3U channel entries so direct TS and JSON API streams are preserved.
    """
    playlists = [str(u).strip() for u in (discovery_payload.get("playlists") or []) if str(u).strip()]
    direct_streams = [str(u).strip() for u in (discovery_payload.get("direct_streams") or []) if str(u).strip()]
    json_api_streams = [str(u).strip() for u in (discovery_payload.get("json_api_streams") or []) if str(u).strip()]

    imported_entries: List[Dict[str, str]] = []
    from_playlists_cnt = 0
    from_direct_cnt = 0
    from_json_cnt = 0

    for p_url in playlists[:40]:
        p_entries = parse_playlist_feed_to_entries(p_url, default_group="Playlist")
        imported_entries.extend(p_entries)
        from_playlists_cnt += len(p_entries)

    for d_url in direct_streams:
        d_entry = convert_direct_stream_to_entry(d_url, default_group="Direct TS")
        imported_entries.append(d_entry)
        from_direct_cnt += 1

    for j_url in json_api_streams[:40]:
        j_entries = parse_json_api_to_entries(j_url, default_group="JSON API")
        imported_entries.extend(j_entries)
        from_json_cnt += len(j_entries)

    m3u_text = render_imported_m3u(imported_entries)
    atomic_write_text(out_m3u_path, m3u_text)

    summary = {
        "updated_at": int(time.time()),
        "out_m3u": str(out_m3u_path),
        "total_entries": len(imported_entries),
        "from_playlists": from_playlists_cnt,
        "from_direct_streams": from_direct_cnt,
        "from_json_api_streams": from_json_cnt,
        "entries": imported_entries,
    }
    log(
        f"[TypedImporter] Total M3U entries: {len(imported_entries)} "
        f"(playlists={from_playlists_cnt}, direct_streams={from_direct_cnt}, json_api_streams={from_json_cnt})"
    )
    return summary


def run_discovery() -> Dict[str, Any]:
    existing = load_json_dict(DISCOVERED_SOURCES_JSON)
    seeds = collect_seed_targets(existing)
    log(f"Scraping {len(seeds)} seed domains/feeds for new streams and playlists...")

    discovered_pool: List[str] = []
    seen_pool: Set[str] = set()

    def add_pool(u: str) -> None:
        cleaned = clean_url(u)
        if cleaned and not is_excluded_url(cleaned) and cleaned not in seen_pool:
            seen_pool.add(cleaned)
            discovered_pool.append(cleaned)

    for s in seeds:
        add_pool(s)

    if seeds:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            fmap = {pool.submit(scrape_seed_for_candidates, s): s for s in seeds}
            for fut in as_completed(fmap):
                try:
                    for cand in fut.result():
                        add_pool(cand)
                except Exception as exc:
                    log(f"Seed scrape error: {exc}")

    buckets = build_typed_discovery_buckets(discovered_pool, probe_samples=True)
    payload = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "seeds_scraped": len(seeds),
        "candidates_found": len(discovered_pool),
        "playlists": buckets["playlists"],
        "direct_streams": buckets["direct_streams"],
        "json_api_streams": buckets["json_api_streams"],
        "all_bot_playlists": buckets["playlists"],
        "all_upstream_sources": buckets["direct_streams"] + buckets["json_api_streams"],
    }
    atomic_write_json(DISCOVERED_SOURCES_JSON, payload)
    import_typed_discovery_into_main(payload, IMPORTED_PLAYLIST_M3U)
    log(
        f"Discovered -> playlists={len(buckets['playlists'])}, "
        f"direct_streams={len(buckets['direct_streams'])}, "
        f"json_api_streams={len(buckets['json_api_streams'])}"
    )
    return payload


def main() -> int:
    run_discovery()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
