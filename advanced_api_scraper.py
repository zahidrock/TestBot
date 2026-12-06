import json
import re
import ssl
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_API_M3U = Path("advanced_api_channels.m3u")
OUT_API_JSON = Path("advanced_api_channels.json")
ANALYZED_REPORT_JSON = Path("analyzed_scripts_report.json")
DISCOVERED_JSON = Path("discovered_sources.json")

WORKERS = 32
REQUEST_TIMEOUT = 9
MAX_RESPONSE_BYTES = 2_500_000
MAX_JSON_DEPTH = 7

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

# Public OTT / open JSON & channel feeds to inspect for structured channel + stream pairs
PUBLIC_API_ENDPOINTS = [
    "https://iptv-org.github.io/api/streams.json",
    "https://iptv-org.github.io/api/channels.json",
    "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    "https://i.mjh.nz/SamsungTVPlus/all.m3u8",
    "https://i.mjh.nz/PlutoTV/all.m3u8",
    "https://i.mjh.nz/Plex/all.m3u8",
]

NAME_KEYS = (
    "title", "name", "channel_name", "channelName", "tvg_name",
    "tvgName", "stream_name", "label", "slug", "id", "channel"
)
URL_KEYS = (
    "stream_url", "streamUrl", "hls", "hls_url", "m3u8", "m3u8_url",
    "play_url", "playUrl", "playback_url", "playbackUrl", "url", "stream"
)

STREAM_URL_RE = re.compile(
    r"https?://[^\s'\"<>`\\)]+?\.m3u8(?:\?[^\s'\"<>`\\)]*)?",
    re.I,
)
BAD_URL_RE = re.compile(
    r"(\[[^\]]+\]|\{[^}]+\}|<[^>]+>|/login|/auth|/signin|/signup|/ads?|doubleclick|googlesyndication)",
    re.I,
)
AUDIO_EXT_RE = re.compile(r"\.(mp3|aac|ogg|oga|wav|flac|m4a|wma|opus)(\?|$)", re.I)
VOD_EXT_RE = re.compile(r"\.(mp4|mkv|avi|mov|wmv|flv|webm|m4v|mpg|mpeg|3gp|vob)(\?|$)", re.I)


def log(msg):
    print(msg, flush=True)


def is_valid_stream_url(url):
    if not url or not isinstance(url, str):
        return False
    u = url.strip().replace("\\/", "/").replace("\\u0026", "&")
    if not u.startswith(("http://", "https://")):
        return False
    if BAD_URL_RE.search(u):
        return False
    low = u.lower()
    if AUDIO_EXT_RE.search(low) or VOD_EXT_RE.search(low):
        return False
    return ".m3u8" in low or "/live/" in low or "/hls/" in low


def fetch_endpoint_text(url, timeout=REQUEST_TIMEOUT, max_bytes=MAX_RESPONSE_BYTES):
    if not url or not url.startswith(("http://", "https://")):
        return ""
    try:
        headers = {
            "User-Agent": UA,
            "Accept": "application/json, text/plain, */*;q=0.9",
            "Accept-Language": "en-US,en;q=0.9",
        }
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            status = getattr(resp, "status", resp.getcode())
            if status not in (200, 206):
                return ""
            return resp.read(max_bytes).decode("utf-8", errors="ignore")
    except Exception:
        return ""


def infer_name_from_url(url, fallback="Live Stream"):
    try:
        parsed = urllib.parse.urlparse(url.split("|")[0])
        parts = [p for p in parsed.path.split("/") if p]
        skip = {
            "index.m3u8", "playlist.m3u8", "master.m3u8", "live.m3u8",
            "chunklist.m3u8", "hls", "live", "stream", "streams", "tv", "mono.m3u8"
        }
        for part in reversed(parts):
            low = part.lower()
            if low in skip or low.isdigit() or len(part) >= 18:
                continue
            cleaned = re.sub(r"\.m3u8?$", "", part, flags=re.I)
            cleaned = re.sub(r"([a-z])([A-Z])", r"\1 \2", cleaned)
            cleaned = re.sub(r"[-_]+", " ", cleaned).strip()
            if len(cleaned) >= 2 and not cleaned.isdigit():
                return cleaned.title()
    except Exception:
        pass
    return fallback


def walk_json_for_streams(node, endpoint_url, parent_name="", depth=0, out=None):
    if out is None:
        out = []
    if depth > MAX_JSON_DEPTH or node is None:
        return out

    if isinstance(node, dict):
        # Pick best available name in current dict
        current_name = parent_name
        for nk in NAME_KEYS:
            val = node.get(nk)
            if isinstance(val, str) and val.strip():
                cand_name = val.strip()
                if not cand_name.startswith(("http://", "https://")) and len(cand_name) <= 80:
                    current_name = cand_name
                    break

        # Check direct stream keys in current dict
        for uk in URL_KEYS:
            uval = node.get(uk)
            if isinstance(uval, str) and is_valid_stream_url(uval):
                clean_u = uval.strip().replace("\\/", "/").replace("\\u0026", "&")
                ch_name = current_name or infer_name_from_url(clean_u)
                out.append({
                    "name": ch_name,
                    "url": clean_u,
                    "tvg_id": str(node.get("tvg_id") or node.get("id") or "").strip(),
                    "group": str(node.get("group") or node.get("category") or "API-Stream").strip(),
                    "source_endpoint": endpoint_url,
                })

        # Recurse into nested values
        for k, v in node.items():
            if isinstance(v, (dict, list)):
                next_parent = current_name if k.lower() in ("stream", "streams", "channel", "item", "data", "record") else parent_name
                walk_json_for_streams(v, endpoint_url, parent_name=next_parent, depth=depth + 1, out=out)

    elif isinstance(node, list):
        for elem in node[:2000]:
            if isinstance(elem, (dict, list)):
                walk_json_for_streams(elem, endpoint_url, parent_name=parent_name, depth=depth + 1, out=out)
            elif isinstance(elem, str) and is_valid_stream_url(elem):
                clean_u = elem.strip().replace("\\/", "/").replace("\\u0026", "&")
                out.append({
                    "name": parent_name or infer_name_from_url(clean_u),
                    "url": clean_u,
                    "tvg_id": "",
                    "group": "API-Stream",
                    "source_endpoint": endpoint_url,
                })

    return out


def collect_candidate_endpoints():
    endpoints = list(PUBLIC_API_ENDPOINTS)

    if ANALYZED_REPORT_JSON.exists():
        try:
            rep = json.loads(ANALYZED_REPORT_JSON.read_text(encoding="utf-8"))
            for ep in rep.get("learned_endpoints", []):
                if isinstance(ep, str) and ep.startswith(("http://", "https://")) and not BAD_URL_RE.search(ep):
                    endpoints.append(ep.strip())
        except Exception:
            pass

    if DISCOVERED_JSON.exists():
        try:
            disc = json.loads(DISCOVERED_JSON.read_text(encoding="utf-8"))
            for key in ("all_upstream_sources", "all_bot_playlists"):
                for u in disc.get(key, []):
                    if isinstance(u, str) and u.startswith(("http://", "https://")) and not BAD_URL_RE.search(u):
                        low = u.lower()
                        if low.endswith(".json") or "api" in low or ".m3u8" in low:
                            endpoints.append(u.strip())
        except Exception:
            pass

    unique_eps = []
    seen = set()
    for ep in endpoints:
        if ep not in seen:
            seen.add(ep)
            unique_eps.append(ep)
    return unique_eps[:120]


def process_endpoint(ep_url):
    body = fetch_endpoint_text(ep_url)
    if not body:
        return []

    stripped = body.strip()
    found = []

    if stripped.startswith(("{", "[")):
        try:
            parsed = json.loads(stripped)
            walk_json_for_streams(parsed, ep_url, out=found)
        except Exception:
            pass

    if not found:
        for idx, m_url in enumerate(dict.fromkeys(STREAM_URL_RE.findall(body)), 1):
            clean_u = m_url.strip()
            if is_valid_stream_url(clean_u):
                found.append({
                    "name": infer_name_from_url(clean_u, f"API Channel {idx}"),
                    "url": clean_u,
                    "tvg_id": "",
                    "group": "API-Stream",
                    "source_endpoint": ep_url,
                })

    return found


def write_api_outputs(channels):
    payload = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "total": len(channels),
        "channels": channels,
    }
    OUT_API_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def esc(v):
        return str(v or "").replace('"', "'").replace("\n", " ").strip()

    lines = ["#EXTM3U"]
    for ch in channels:
        name = esc(ch.get("name") or "API Stream")
        tvg_id = esc(ch.get("tvg_id") or "")
        grp = esc(ch.get("group") or "API-Stream")
        lines.append(
            f'#EXTINF:-1 tvg-id="{tvg_id}" tvg-name="{name}" '
            f'tvg-logo="" group-title="{grp}",{name}'
        )
        lines.append(ch["url"].strip())

    OUT_API_M3U.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    t0 = time.time()
    endpoints = collect_candidate_endpoints()
    log(f"[AdvancedAPIScraper] {len(endpoints)} ti API/JSON/stream endpoint inspect kora hocche...")

    raw_items = []
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(process_endpoint, ep): ep for ep in endpoints}
        for fut in as_completed(futs):
            try:
                raw_items.extend(fut.result())
            except Exception:
                pass

    unique_items = []
    seen_urls = set()
    for item in raw_items:
        u = (item.get("url") or "").strip()
        if not u or u in seen_urls:
            continue
        seen_urls.add(u)
        unique_items.append(item)

    write_api_outputs(unique_items)
    elapsed = time.time() - t0
    log(
        f"[AdvancedAPIScraper] Somponno! {len(unique_items)} ti structured API channel "
        f"{OUT_API_M3U} o {OUT_API_JSON} e save hoyeche ({elapsed:.1f}s)."
    )


if __name__ == "__main__":
    main()
