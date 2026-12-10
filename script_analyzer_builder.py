"""
TestBot Synthesized Scraper Builder V2.2
----------------------------------------
Reads source URLs from discovered_sources.json (and optional SYNTH_SOURCE_URLS),
fetches source feeds, extracts candidate stream URLs, verifies candidates,
and writes the canonical files expected by the GitHub Actions workflow:

  synthesized_channels.m3u
  synthesized_channels.json
  synthesized_channels_meta.json

Important:
- SSL verification remains disabled to match the project's current setting.
- Endpoint records are updated ONLY after an endpoint was actually fetched/probed.
- Empty discovery results do not penalize previously known endpoints.
- Writes are atomic; empty/failed runs preserve the previous good outputs.
- Blocks localhost/private/link-local destinations and re-checks redirect targets.
"""
from __future__ import annotations

import ipaddress
import json
import os
import re
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

DISCOVERED_PATH = Path(os.getenv("DISCOVERED_SOURCES_JSON", "discovered_sources.json"))
OUTPUT_M3U = Path(os.getenv("SYNTH_OUTPUT_M3U", "synthesized_channels.m3u"))
OUTPUT_JSON = Path(os.getenv("SYNTH_OUTPUT_JSON", "synthesized_channels.json"))
OUTPUT_META = Path(os.getenv("SYNTH_OUTPUT_META_JSON", "synthesized_channels_meta.json"))
ENDPOINT_DB = Path(os.getenv("SYNTH_ENDPOINT_DB_JSON", "synthesized_endpoints.json"))

RUN_ID = os.getenv("SYNTH_RUN_ID", "").strip()
TIMEOUT = max(3.0, min(25.0, float(os.getenv("SYNTH_TIMEOUT", "8"))))
MAX_SOURCES = max(1, min(500, int(os.getenv("SYNTH_MAX_SOURCES", "120"))))
MAX_CANDIDATES_PER_SOURCE = max(1, min(100, int(os.getenv("SYNTH_MAX_CANDIDATES", "30"))))
MAX_WORKERS = max(1, min(20, int(os.getenv("SYNTH_WORKERS", "10"))))
MIN_OUTPUT_CHANNELS = max(1, int(os.getenv("SYNTH_MIN_OUTPUT_CHANNELS", "1")))
MAX_REDIRECTS = 5
USER_AGENT = "Mozilla/5.0 (compatible; TestBotV2/2.2; +https://github.com/zahidrock/TestBot)"

# Preserve the repository's current SSL behavior as requested by the owner.
SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

URL_RE = re.compile(r'https?://[^\s\'"<>()\]]+', re.I)
DRM_MARKERS = ("widevine", "playready", "sample-aes", "cenc:default_kid")
HTML_MARKERS = (
    "<!doctype html",
    "<html",
    "<form",
    "<input",
    "access denied",
    "unauthorized",
    "token expired",
    "stream expired",
    "login required",
    "sign in",
    "log in",
    "404 not found",
)

_DNS_CACHE_LOCK = threading.Lock()
_DNS_PUBLIC_CACHE: Dict[str, Tuple[bool, float]] = {}
_DNS_CACHE_TTL = 300.0


def log(message: str) -> None:
    print(f"[SynthV2.2] {message}", flush=True)


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, path)


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    except Exception as exc:
        log(f"Cannot read {path}: {exc}")
        return {}


def is_public_host(host: str) -> bool:
    """Reject loopback, private, link-local, reserved and non-global IP destinations."""
    clean_host = (host or "").strip().strip("[]").lower()
    if not clean_host or clean_host == "localhost" or clean_host.endswith((".localhost", ".local")):
        return False

    now = time.monotonic()
    with _DNS_CACHE_LOCK:
        cached = _DNS_PUBLIC_CACHE.get(clean_host)
        if cached and cached[1] > now:
            return cached[0]

    allowed = False
    try:
        addresses = {ipaddress.ip_address(clean_host)}
        allowed = bool(addresses) and all(addr.is_global for addr in addresses)
    except ValueError:
        try:
            infos = socket.getaddrinfo(clean_host, None, type=socket.SOCK_STREAM)
            addresses = {ipaddress.ip_address(item[4][0]) for item in infos if item and item[4]}
            allowed = bool(addresses) and all(addr.is_global for addr in addresses)
        except Exception:
            allowed = False

    with _DNS_CACHE_LOCK:
        _DNS_PUBLIC_CACHE[clean_host] = (allowed, now + _DNS_CACHE_TTL)

    return allowed


def is_safe_http_url(url: str) -> bool:
    cleaned = (url or "").strip()
    if not cleaned:
        return False
    parsed = urllib.parse.urlparse(cleaned)
    if parsed.scheme.lower() not in ("http", "https"):
        return False
    return is_public_host(parsed.hostname or "")


class _SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urljoin(req.full_url, newurl or "")
        if not is_safe_http_url(target):
            raise urllib.error.URLError(f"Blocked unsafe redirect target: {target}")
        return super().redirect_request(req, fp, code, msg, headers, target)


_OPENER = urllib.request.build_opener(
    urllib.request.HTTPSHandler(context=SSL_CTX),
    _SafeRedirectHandler(),
)


def resolve_url(raw_url: str, base_url: str = "") -> str:
    if not raw_url or not isinstance(raw_url, str):
        return ""
    cleaned = (
        raw_url.replace("\\/", "/")
        .replace("\\u002f", "/")
        .replace("\\u002F", "/")
        .strip()
        .strip("\"'")
        .rstrip(".,;)]}>")
    )
    if not cleaned or cleaned.startswith(("#", "javascript:", "data:", "mailto:")):
        return ""
    if cleaned.startswith(("http://", "https://")):
        resolved = cleaned
    elif base_url:
        resolved = urllib.parse.urljoin(base_url, cleaned)
    else:
        return ""
    return resolved if is_safe_http_url(resolved) else ""


def http_get(
    url: str,
    max_bytes: int = 262144,
    timeout: float = TIMEOUT,
    referer: Optional[str] = None,
) -> Tuple[int, Dict[str, str], bytes, str]:
    if not is_safe_http_url(url):
        return 0, {}, b"", url

    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "*/*",
        "Connection": "close",
    }
    if referer and is_safe_http_url(referer):
        headers["Referer"] = referer

    current_url = url
    redirects = 0
    while redirects <= MAX_REDIRECTS:
        try:
            req = urllib.request.Request(current_url, headers=headers, method="GET")
            with _OPENER.open(req, timeout=timeout) as resp:
                status = int(getattr(resp, "status", 200) or 200)
                final_url = resp.geturl() or current_url
                if not is_safe_http_url(final_url):
                    return 0, {}, b"", final_url
                hdrs = {
                    str(k).lower(): str(v)
                    for k, v in (resp.headers.items() if resp.headers else [])
                }
                data = resp.read(max_bytes) if max_bytes > 0 else resp.read()
                return status, hdrs, data or b"", final_url
        except urllib.error.HTTPError as exc:
            hdrs = {
                str(k).lower(): str(v)
                for k, v in (exc.headers.items() if exc.headers else [])
            }
            if exc.code in (301, 302, 303, 307, 308):
                loc = hdrs.get("location", "")
                next_url = urllib.parse.urljoin(current_url, loc) if loc else ""
                if not next_url or not is_safe_http_url(next_url):
                    return 0, hdrs, b"", next_url or current_url
                current_url = next_url
                redirects += 1
                continue
            body = b""
            try:
                body = exc.read(4096) or b""
            except Exception:
                body = b""
            return int(exc.code), hdrs, body, exc.geturl() or current_url
        except Exception:
            return 0, {}, b"", current_url

    return 0, {}, b"", current_url


def looks_like_html_or_login(text: str, headers: Optional[Dict[str, str]] = None) -> bool:
    ctype = (headers or {}).get("content-type", "").lower()
    low = (text or "").lstrip().lower()
    if "text/html" in ctype or "application/xhtml+xml" in ctype:
        return True
    if low.startswith(("<!doctype html", "<html", "<head", "<body", "<script")):
        return True
    if "<form" in low and ("login" in low or "password" in low or "sign in" in low):
        return True
    return any(marker in low[:2048] for marker in HTML_MARKERS)


def has_drm_marker(text: str) -> bool:
    low = (text or "").lower()
    return any(marker in low for marker in DRM_MARKERS)


def is_mpeg_ts_bytes(data: bytes) -> bool:
    if not data or len(data) < 16:
        return False
    if len(data) >= 188 * 2:
        for offset in range(min(len(data) - 188, 512)):
            if data[offset] == 0x47 and data[offset + 188] == 0x47:
                return True
    return data[0] == 0x47


def is_valid_segment_bytes(data: bytes) -> bool:
    if not data or len(data) < 16:
        return False
    if is_mpeg_ts_bytes(data):
        return True
    if len(data) >= 8 and data[4:8] in (b"ftyp", b"styp", b"sidx", b"moof", b"moov", b"mdat", b"emsg"):
        return True
    if len(data) >= 2 and data[0] == 0xFF and (data[1] & 0xF0) == 0xF0:
        return True
    if data[:3] == b"ID3" or data[:4] in (b"OggS", b"\x1a\x45\xdf\xa3"):
        return True
    head_txt = data[:512].lstrip().decode("utf-8", errors="ignore").lower()
    if any(tok in head_txt for tok in HTML_MARKERS) or has_drm_marker(head_txt):
        return False
    if head_txt.startswith(("<?xml", "{", "error", "404", "403")):
        return False
    return sum(1 for b in data[:512] if b >= 0x80 or b < 0x09) >= 8


def parse_hls_manifest_entries(manifest_text: str, manifest_url: str) -> Tuple[List[str], List[str]]:
    variants: List[str] = []
    segments: List[str] = []
    expect_variant = False

    for raw_line in (manifest_text or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            if line.upper().startswith("#EXT-X-STREAM-INF"):
                expect_variant = True
            elif line.upper().startswith("#EXT-X-MAP:"):
                m = re.search(r'URI=(?:"([^"]+)"|\'([^\']+)\'|([^\s,]+))', line, re.I)
                if m:
                    u = resolve_url(m.group(1) or m.group(2) or m.group(3) or "", manifest_url)
                    if u and u not in segments:
                        segments.append(u)
            continue

        u = resolve_url(line, manifest_url)
        if not u:
            expect_variant = False
            continue

        if expect_variant or urllib.parse.urlparse(u).path.lower().endswith(".m3u8"):
            if u not in variants:
                variants.append(u)
        else:
            if u not in segments:
                segments.append(u)
        expect_variant = False

    return variants, segments


def verify_hls_manifest(manifest_text: str, manifest_url: str, depth: int = 0) -> Tuple[bool, str]:
    low = (manifest_text or "").lower()
    if "#extm3u" not in low:
        return False, "not_hls_manifest"
    if has_drm_marker(low):
        return False, "drm_protected"
    if "#ext-x-endlist" in low and "#ext-x-media-sequence" not in low:
        return False, "hls_static_vod"

    variants, segments = parse_hls_manifest_entries(manifest_text, manifest_url)
    if not variants and not segments:
        return False, "hls_empty_manifest"

    for seg_url in segments[:3]:
        s_status, s_hdrs, s_bytes, _ = http_get(seg_url, max_bytes=16384, timeout=min(TIMEOUT, 6.0), referer=manifest_url)
        if s_status in (200, 206) and s_bytes:
            if not looks_like_html_or_login(s_bytes.decode("utf-8", errors="ignore"), s_hdrs):
                if is_valid_segment_bytes(s_bytes):
                    return True, "verified_hls_segment"

    if depth < 2:
        for var_url in variants[:3]:
            v_status, v_hdrs, v_bytes, v_final = http_get(var_url, max_bytes=262144, timeout=TIMEOUT, referer=manifest_url)
            if v_status in (200, 206) and v_bytes:
                v_text = v_bytes.decode("utf-8", errors="ignore")
                if looks_like_html_or_login(v_text, v_hdrs) or has_drm_marker(v_text):
                    continue
                if "#extm3u" in v_text.lower():
                    ok, rsn = verify_hls_manifest(v_text, v_final or var_url, depth=depth + 1)
                    if ok:
                        return True, f"verified_hls_variant:{rsn}"
                elif is_valid_segment_bytes(v_bytes):
                    return True, "verified_hls_variant_media"

    return False, "hls_no_playable_segment"


def verify_dash_manifest(mpd_text: str, mpd_url: str) -> Tuple[bool, str]:
    low = (mpd_text or "").lower()
    if "<mpd" not in low:
        return False, "not_dash_mpd"
    if has_drm_marker(low):
        return False, "drm_protected"
    if 'type="static"' in low or "type='static'" in low:
        return False, "dash_static_vod"

    seg_urls: List[str] = []
    try:
        clean_xml = re.sub(r'\sxmlns(?:[:\w-]+)?="[^"]+"', "", mpd_text, count=12)
        root = ET.fromstring(clean_xml)
    except Exception:
        return False, "dash_xml_parse_error"

    for rep in root.findall(".//Representation"):
        tmpl = rep.find("SegmentTemplate")
        if tmpl is not None:
            start_num = int(tmpl.attrib.get("startNumber") or 1)
            rep_id = rep.attrib.get("id", "1")
            bw = rep.attrib.get("bandwidth", "1000000")
            for attr in ("initialization", "media"):
                tmpl_val = tmpl.attrib.get(attr, "")
                if tmpl_val:
                    exp = tmpl_val.replace("$RepresentationID$", rep_id).replace("$Bandwidth$", bw)
                    exp = re.sub(
                        r"\$Number(?:%0(\d+)d)?\$",
                        lambda m: f"{start_num:0{int(m.group(1) or 1)}d}",
                        exp,
                    )
                    u = resolve_url(exp.replace("$$", "$"), mpd_url)
                    if u and u not in seg_urls:
                        seg_urls.append(u)
        if len(seg_urls) >= 3:
            break

    for seg_url in seg_urls[:3]:
        s_status, s_hdrs, s_bytes, _ = http_get(seg_url, max_bytes=16384, timeout=min(TIMEOUT, 6.0), referer=mpd_url)
        if s_status in (200, 206) and s_bytes:
            if not looks_like_html_or_login(s_bytes.decode("utf-8", errors="ignore"), s_hdrs):
                if is_valid_segment_bytes(s_bytes):
                    return True, "verified_dash_segment"

    return False, "dash_no_playable_segment"


def verify_candidate_stream(url: str) -> Tuple[bool, str, str]:
    """Returns (verified, kind, reason)."""
    if not is_safe_http_url(url):
        return False, "blocked", "unsafe_or_private_host"

    status, hdrs, data, final_url = http_get(url, max_bytes=262144, timeout=TIMEOUT)
    if status not in (200, 206) or not data:
        return False, "unknown", f"http_{status}" if status else "fetch_failed"

    text = data.decode("utf-8", errors="ignore")
    if looks_like_html_or_login(text, hdrs):
        return False, "unknown", "html_or_login_page"
    if has_drm_marker(text):
        return False, "unknown", "drm_protected"

    path_low = urllib.parse.urlparse(final_url or url).path.lower()
    ctype_low = hdrs.get("content-type", "").lower()
    low = text.lower()

    if "#extm3u" in low or path_low.endswith(".m3u8") or "mpegurl" in ctype_low:
        ok, rsn = verify_hls_manifest(text, final_url or url)
        return ok, "hls", rsn

    if "<mpd" in low or path_low.endswith(".mpd") or "dash+xml" in ctype_low:
        ok, rsn = verify_dash_manifest(text, final_url or url)
        return ok, "dash", rsn

    if is_mpeg_ts_bytes(data) or path_low.endswith(".ts"):
        ok = is_mpeg_ts_bytes(data)
        return ok, "ts", "verified_mpeg_ts" if ok else "invalid_ts_sync"

    if is_valid_segment_bytes(data):
        return True, "media", "verified_media_stream"

    return False, "unknown", "unverified_payload"


def collect_source_urls() -> List[str]:
    urls: List[str] = []
    seen: Set[str] = set()

    def add_url(raw: Any) -> None:
        if len(urls) >= MAX_SOURCES:
            return
        u = resolve_url(str(raw or ""))
        if u and u not in seen:
            seen.add(u)
            urls.append(u)

    env_urls = os.getenv("SYNTH_SOURCE_URLS", "")
    for part in re.split(r"[,\n;]+", env_urls):
        add_url(part)

    disc = read_json(DISCOVERED_PATH)
    if isinstance(disc, dict):
        for bucket_key in (
            "playlists",
            "direct_streams",
            "json_api_streams",
            "all_bot_playlists",
            "all_upstream_sources",
            "sources",
            "feeds",
        ):
            items = disc.get(bucket_key)
            if isinstance(items, list):
                for item in items:
                    if isinstance(item, dict):
                        add_url(item.get("url") or item.get("source_url") or item.get("link"))
                    else:
                        add_url(item)
    elif isinstance(disc, list):
        for item in disc:
            if isinstance(item, dict):
                add_url(item.get("url") or item.get("source_url"))
            else:
                add_url(item)

    return urls[:MAX_SOURCES]


def _infer_channel_title(url: str, fallback_index: int) -> str:
    parsed = urllib.parse.urlparse(url)
    stem = Path(parsed.path).stem
    cleaned = re.sub(r"[_-]+", " ", stem).strip()
    if cleaned and cleaned.lower() not in ("index", "playlist", "master", "live", "stream", "chunklist", "manifest"):
        return cleaned.title()
    host = (parsed.hostname or "Stream").split(".")[0].title()
    return f"{host} Channel {fallback_index}"


def _extract_from_json_node(node: Any, base_url: str, out: List[Tuple[str, str, str]]) -> None:
    if isinstance(node, list):
        for item in node:
            _extract_from_json_node(item, base_url, out)
    elif isinstance(node, dict):
        name = str(node.get("name") or node.get("title") or node.get("tvg_name") or "").strip()
        group = str(node.get("group") or node.get("category") or node.get("group_title") or "Synthesized").strip()
        for key in ("url", "stream_url", "m3u8", "hls", "mpd", "ts", "link"):
            val = node.get(key)
            if isinstance(val, str):
                u = resolve_url(val, base_url)
                if u:
                    out.append((name, group, u))
        for val in node.values():
            if isinstance(val, (dict, list)):
                _extract_from_json_node(val, base_url, out)


def extract_candidates_from_feed(source_url: str) -> Tuple[bool, List[Dict[str, str]]]:
    """
    Fetches a source feed and returns (fetched_ok, candidate_items).
    Each candidate item is a dict: {"url": str, "name": str, "group": str}.
    """
    if not is_safe_http_url(source_url):
        return False, []

    status, hdrs, data, final_url = http_get(source_url, max_bytes=2_000_000, timeout=TIMEOUT)
    if status not in (200, 206) or not data:
        return False, []

    text = data.decode("utf-8", errors="ignore")
    if looks_like_html_or_login(text, hdrs):
        return False, []

    candidates: List[Dict[str, str]] = []
    seen: Set[str] = set()

    def add_cand(raw_u: str, name: str = "", group: str = "Synthesized") -> None:
        if len(candidates) >= MAX_CANDIDATES_PER_SOURCE:
            return
        u = resolve_url(raw_u, final_url or source_url)
        if not u or u in seen:
            return
        seen.add(u)
        candidates.append({
            "url": u,
            "name": (name or "").strip(),
            "group": (group or "Synthesized").strip() or "Synthesized",
        })

    low = text.lstrip().lower()
    if low.startswith(("{", "[")) or "application/json" in hdrs.get("content-type", "").lower():
        try:
            parsed_json = json.loads(text)
            json_hits: List[Tuple[str, str, str]] = []
            _extract_from_json_node(parsed_json, final_url or source_url, json_hits)
            for n, g, u in json_hits:
                add_cand(u, n, g)
            if candidates:
                return True, candidates
        except Exception:
            pass

    pending_name = ""
    pending_group = "Synthesized"
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.upper().startswith("#EXTM3U"):
            continue
        if line.upper().startswith("#EXTINF"):
            if "," in line:
                pending_name = line.split(",", 1)[1].strip()
            m_grp = re.search(r'group-title=(?:"([^"]*)"|\'([^\']*)\')', line, re.I)
            if m_grp:
                pending_group = (m_grp.group(1) if m_grp.group(1) is not None else m_grp.group(2) or "Synthesized").strip()
            continue
        if line.startswith("#"):
            continue
        if line.startswith(("http://", "https://")) or not line.startswith("/"):
            add_cand(line, pending_name, pending_group)
            pending_name = ""
            pending_group = "Synthesized"

    for match in URL_RE.findall(text):
        low_m = match.lower()
        if any(tok in low_m for tok in (".m3u8", ".mpd", ".ts", "/live/", "/hls/")):
            add_cand(match, "", "Synthesized")

    # If the source URL itself looks like a direct stream or manifest, include it as fallback candidate
    path_low = urllib.parse.urlparse(final_url or source_url).path.lower()
    if not candidates and any(ext in path_low for ext in (".m3u8", ".mpd", ".ts")):
        add_cand(final_url or source_url, "", "Synthesized")

    return True, candidates


def compute_verified_score(
    prev_score: float,
    raw_count: int,
    verified_count: int,
    probed_count: int,
    healthy: bool,
) -> float:
    base = float(prev_score if prev_score is not None else 0.5)
    if not healthy or verified_count <= 0:
        penalty = 0.15 if raw_count > 0 else 0.10
        return round(max(0.0, min(1.0, base - penalty)), 4)

    denom = max(1, probed_count if probed_count > 0 else max(verified_count, raw_count))
    hit_ratio = min(1.0, verified_count / float(denom))
    bonus = min(0.15, verified_count * 0.02)
    return round(max(0.0, min(1.0, base + (hit_ratio * 0.25) + bonus - 0.05)), 4)


def update_probed_endpoint_record(
    endpoints_map: Dict[str, Any],
    source_url: str,
    fetched_ok: bool,
    raw_candidates: List[str],
    verified_entries: List[Dict[str, Any]],
    probed_count: int,
    now_ts: int,
) -> Dict[str, Any]:
    """
    Updates ONLY an endpoint that was actually fetched/probed in this run.
    Raw URLs alone never mark an endpoint healthy/active or raise its score.
    """
    existing = endpoints_map.get(source_url) if isinstance(endpoints_map.get(source_url), dict) else {}
    prev_score = float(existing.get("score", 0.5))

    raw_count = len(raw_candidates)
    verified_count = len(verified_entries)
    healthy = bool(fetched_ok) and verified_count > 0

    new_score = compute_verified_score(
        prev_score=prev_score,
        raw_count=raw_count,
        verified_count=verified_count,
        probed_count=probed_count,
        healthy=healthy,
    )

    record = {
        "url": source_url,
        "healthy": healthy,
        "active": healthy,
        "status": "active" if healthy else ("unverified_raw_only" if raw_count > 0 else "inactive"),
        "score": new_score,
        "last_probed": now_ts,
        "fetched_ok": bool(fetched_ok),
        "raw_count": raw_count,
        "verified_count": verified_count,
        "probed_count": probed_count,
        "raw_candidates": raw_candidates[:200],
        "verified_streams": verified_entries[:200],
        "consecutive_failures": 0 if healthy else int(existing.get("consecutive_failures", 0)) + 1,
    }
    endpoints_map[source_url] = record
    return record


def render_m3u(channels: Iterable[Dict[str, Any]]) -> str:
    lines: List[str] = ['#EXTM3U url-tvg="" x-tvg-url="" playlist-name="TestBot Synthesized Channels"']
    seen_urls: Set[str] = set()
    idx = 0
    for ch in channels:
        if not isinstance(ch, dict):
            continue
        url = str(ch.get("url") or "").strip()
        if not url or url in seen_urls:
            continue
        seen_urls.add(url)
        idx += 1
        name = str(ch.get("name") or "").strip() or _infer_channel_title(url, idx)
        group = str(ch.get("group") or "Synthesized").strip() or "Synthesized"
        kind = str(ch.get("kind") or "stream").strip()
        lines.append(f'#EXTINF:-1 group-title="{group}" tvg-type="{kind}",{name}')
        lines.append(url)
    return "\n".join(lines) + "\n"


def run_builder() -> int:
    now_ts = int(time.time())
    source_urls = collect_source_urls()
    log(f"Collected {len(source_urls)} safe candidate source URLs (run_id={RUN_ID or 'local'}).")

    endpoint_db = read_json(ENDPOINT_DB)
    if not isinstance(endpoint_db, dict):
        endpoint_db = {}
    endpoints_map = endpoint_db.setdefault("endpoints", {})
    if not isinstance(endpoints_map, dict):
        endpoints_map = {}
        endpoint_db["endpoints"] = endpoints_map

    if not source_urls:
        log("No discovery sources found; preserving existing endpoint DB and previous good outputs.")
        return 0

    # Step 1: Fetch source feeds concurrently
    fetched_sources: List[Tuple[str, bool, List[Dict[str, str]]]] = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        fmap = {pool.submit(extract_candidates_from_feed, u): u for u in source_urls}
        for fut in as_completed(fmap):
            src_u = fmap[fut]
            try:
                ok, cands = fut.result()
            except Exception as exc:
                log(f"Source fetch error for {src_u}: {exc}")
                ok, cands = False, []
            fetched_sources.append((src_u, ok, cands))

    # Step 2: Deduplicate candidate URLs for verification while retaining per-source mapping
    unique_probe_urls: List[str] = []
    seen_probe: Set[str] = set()
    cand_meta_by_url: Dict[str, Dict[str, str]] = {}

    for src_u, ok, cands in fetched_sources:
        if not ok:
            continue
        for c in cands:
            cu = c["url"]
            if cu not in cand_meta_by_url:
                cand_meta_by_url[cu] = {"name": c.get("name", ""), "group": c.get("group", "Synthesized"), "source": src_u}
            if cu not in seen_probe:
                seen_probe.add(cu)
                unique_probe_urls.append(cu)

    verification_results: Dict[str, Tuple[bool, str, str]] = {}
    if unique_probe_urls:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            vmap = {pool.submit(verify_candidate_stream, u): u for u in unique_probe_urls}
            for fut in as_completed(vmap):
                u = vmap[fut]
                try:
                    verification_results[u] = fut.result()
                except Exception as exc:
                    verification_results[u] = (False, "unknown", f"err:{type(exc).__name__}")

    # Step 3: Update ONLY actually fetched/probed endpoints and aggregate verified channels
    verified_channels: List[Dict[str, Any]] = []
    seen_verified_urls: Set[str] = set()
    probed_endpoints_count = 0
    healthy_endpoints_count = 0

    for src_u, ok, cands in fetched_sources:
        raw_list = [c["url"] for c in cands]
        src_verified: List[Dict[str, Any]] = []
        probed_for_src = 0

        if ok:
            probed_endpoints_count += 1
            for c in cands:
                cu = c["url"]
                if cu in verification_results:
                    probed_for_src += 1
                    is_ver, kind, reason = verification_results[cu]
                    if is_ver:
                        entry = {
                            "url": cu,
                            "name": c.get("name") or _infer_channel_title(cu, len(verified_channels) + 1),
                            "group": c.get("group") or "Synthesized",
                            "kind": kind,
                            "reason": reason,
                            "source": src_u,
                        }
                        src_verified.append(entry)
                        if cu not in seen_verified_urls:
                            seen_verified_urls.add(cu)
                            verified_channels.append(entry)

        rec = update_probed_endpoint_record(
            endpoints_map=endpoints_map,
            source_url=src_u,
            fetched_ok=ok,
            raw_candidates=raw_list,
            verified_entries=src_verified,
            probed_count=probed_for_src,
            now_ts=now_ts,
        )
        if rec.get("healthy"):
            healthy_endpoints_count += 1

    endpoint_db["updated_at"] = now_ts
    atomic_write(ENDPOINT_DB, json.dumps(endpoint_db, ensure_ascii=False, indent=2))

    # Step 4: Write canonical outputs atomically only if verified channel threshold is met
    if len(verified_channels) < MIN_OUTPUT_CHANNELS:
        log(
            f"Verified channels ({len(verified_channels)}) < MIN_OUTPUT_CHANNELS ({MIN_OUTPUT_CHANNELS}); "
            f"preserving previous good outputs."
        )
        return 0

    m3u_content = render_m3u(verified_channels)
    json_payload = {
        "run_id": RUN_ID,
        "updated_at": now_ts,
        "channel_count": len(verified_channels),
        "channels": verified_channels,
    }
    meta_payload = {
        "run_id": RUN_ID,
        "updated_at": now_ts,
        "sources_collected": len(source_urls),
        "endpoints_probed": probed_endpoints_count,
        "endpoints_healthy": healthy_endpoints_count,
        "unique_candidates_probed": len(unique_probe_urls),
        "verified_channels_count": len(verified_channels),
    }

    atomic_write(OUTPUT_M3U, m3u_content)
    atomic_write(OUTPUT_JSON, json.dumps(json_payload, ensure_ascii=False, indent=2))
    atomic_write(OUTPUT_META, json.dumps(meta_payload, ensure_ascii=False, indent=2))

    log(
        f"Done: {len(verified_channels)} verified channels written "
        f"({healthy_endpoints_count}/{probed_endpoints_count} endpoints healthy)."
    )
    return 0


def main() -> int:
    return run_builder()


if __name__ == "__main__":
    raise SystemExit(main())
