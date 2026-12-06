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

DISCOVERED_FILE = Path("discovered_sources.json")
SLEEPING_FILE = Path("sleeping_sources.json")
OUT_M3U = Path("harvested_playlists.m3u")
OUT_JSON = Path("harvested_playlists.json")

WORKERS = 60
REQUEST_TIMEOUT = 8
MAX_PLAYLIST_BYTES = 3_000_000
MAX_SUB_LINKS_PER_PLAYLIST = 80

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

SEED_PLAYLISTS = [
    "https://iptv-org.github.io/iptv/countries/bd.m3u",
    "https://iptv-org.github.io/iptv/countries/in.m3u",
    "https://iptv-org.github.io/iptv/languages/ben.m3u",
    "https://iptv-org.github.io/iptv/languages/hin.m3u",
    "https://iptv-org.github.io/iptv/languages/eng.m3u",
    "https://iptv-org.github.io/iptv/categories/sports.m3u",
    "https://iptv-org.github.io/iptv/categories/kids.m3u",
    "https://iptv-org.github.io/iptv/categories/documentary.m3u",
    "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/IPTV-Playlist.m3u",
    "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/International-Playlist.m3u",
    "https://raw.githubusercontent.com/abusaeeidx/Mrgify-BDIX-IPTV/main/playlist.m3u",
    "https://raw.githubusercontent.com/time2shine/Rokon-IPTV/main/playlist.m3u",
]

PLAYLIST_URL_RE = re.compile(
    r"https?://[^\s'\"<>`\\)]+?\.(?:m3u8?|pls)(?:\?[^\s'\"<>`\\)]*)?",
    re.I,
)

AUDIO_EXT_RE = re.compile(r"\.(mp3|aac|ogg|oga|wav|flac|m4a|wma|opus)(\?|$)", re.I)
VOD_EXT_RE = re.compile(r"\.(mp4|mkv|avi|mov|wmv|flv|webm|m4v|mpg|mpeg|3gp|vob)(\?|$)", re.I)
VOD_PATH_RE = re.compile(r"/(vod|movies?|films?|series|episodes?|season|natok|drama)/", re.I)
PLACEHOLDER_RE = re.compile(r"(\[[^\]]+\]|\{[^}]+\}|<[^>]+>)")


def log(msg):
    print(msg, flush=True)


def fetch_text(url, timeout=REQUEST_TIMEOUT, max_bytes=MAX_PLAYLIST_BYTES):
    if not url or not url.startswith(("http://", "https://")):
        return ""
    try:
        headers = {
            "User-Agent": UA,
            "Accept": "*/*",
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


def infer_name_from_url(url):
    try:
        parsed = urllib.parse.urlparse(url.split("|")[0])
        parts = [p for p in parsed.path.split("/") if p]
        skip = {
            "index.m3u8", "playlist.m3u8", "master.m3u8", "live.m3u8",
            "chunklist.m3u8", "hls", "live", "stream", "streams", "tv", "mono.m3u8"
        }
        for part in reversed(parts):
            low = part.lower()
            if low in skip or low.isdigit():
                continue
            cleaned = re.sub(r"\.m3u8?$", "", part, flags=re.I)
            cleaned = re.sub(r"([a-z])([A-Z])", r"\1 \2", cleaned)
            cleaned = re.sub(r"[-_]+", " ", cleaned).strip()
            if len(cleaned) >= 2 and not cleaned.isdigit():
                return cleaned.title()
    except Exception:
        pass
    return "Live Channel"


def is_junk_stream_url(url):
    if not url or not url.startswith(("http://", "https://")):
        return True
    low = url.lower()
    if PLACEHOLDER_RE.search(url):
        return True
    if AUDIO_EXT_RE.search(low) or VOD_EXT_RE.search(low) or VOD_PATH_RE.search(low):
        return True
    return False


def parse_m3u_entries(text, source_url):
    entries = []
    meta = None
    vlc_ua, vlc_ref = "", ""

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        if line.startswith("#EXTINF"):
            def get_attr(attr_name):
                m = re.search(rf'{attr_name}="([^"]*)"', line, re.I)
                return m.group(1).strip() if m else ""

            title = line.rsplit(",", 1)[-1].strip() if "," in line else ""
            if not title or title.startswith("#EXT"):
                title = get_attr("tvg-name") or "Live Channel"

            meta = {
                "name": title,
                "tvg_id": get_attr("tvg-id"),
                "group": get_attr("group-title") or "Harvested",
                "lang": (get_attr("tvg-language") or get_attr("language")).lower(),
                "source_playlist": source_url,
            }
            vlc_ua, vlc_ref = "", ""

        elif line.startswith("#EXTVLCOPT:"):
            opt = line.split(":", 1)[1].strip()
            if opt.lower().startswith("http-user-agent="):
                vlc_ua = opt.split("=", 1)[1].strip()
            elif opt.lower().startswith("http-referrer="):
                vlc_ref = opt.split("=", 1)[1].strip()

        elif meta and not line.startswith("#"):
            stream_url = line.split("#")[0].strip()
            if stream_url.startswith(("http://", "https://")):
                if "|" not in stream_url and (vlc_ua or vlc_ref):
                    opts = []
                    if vlc_ua:
                        opts.append(f"User-Agent={vlc_ua}")
                    if vlc_ref:
                        opts.append(f"Referer={vlc_ref}")
                    stream_url = f"{stream_url}|{'&'.join(opts)}"

                base_u = stream_url.split("|", 1)[0].strip()
                if not is_junk_stream_url(base_u):
                    meta["url"] = stream_url
                    entries.append(meta)

            meta = None
            vlc_ua, vlc_ref = "", ""

    return entries


def collect_playlist_urls():
    urls = list(SEED_PLAYLISTS)
    sleeping_set = set()

    if SLEEPING_FILE.exists():
        try:
            s_data = json.loads(SLEEPING_FILE.read_text(encoding="utf-8"))
            sleeping_set = set(s_data.get("sleeping_urls", []))
        except Exception:
            pass

    if DISCOVERED_FILE.exists():
        try:
            d_data = json.loads(DISCOVERED_FILE.read_text(encoding="utf-8"))
            for key in ("all_bot_playlists", "all_upstream_sources", "playlists", "sources"):
                val = d_data.get(key, [])
                if isinstance(val, list):
                    for item in val:
                        if isinstance(item, str):
                            urls.append(item.strip())
                        elif isinstance(item, dict) and isinstance(item.get("url"), str):
                            urls.append(item["url"].strip())
        except Exception as e:
            log(f"[DeepHarvester] discovered_sources.json read warning: {e}")

    # Keep unique valid playlist/feed URLs, skipping sleeping URLs unless in SEED_PLAYLISTS
    seed_set = set(SEED_PLAYLISTS)
    cleaned = []
    seen = set()
    for u in urls:
        if not u or not u.startswith(("http://", "https://")):
            continue
        if u in seen:
            continue
        if u in sleeping_set and u not in seed_set:
            continue
        seen.add(u)
        cleaned.append(u)

    return cleaned


def harvest_single_playlist(url, depth=0):
    body = fetch_text(url)
    if not body:
        return []

    if "#EXTINF" in body:
        parsed = parse_m3u_entries(body, url)
        if len(parsed) <= 6000:
            return parsed
        return parsed[:6000]

    # Non-#EXTINF text/json/html: extract nested playlist or stream URLs
    found = []
    sub_links = list(dict.fromkeys(PLAYLIST_URL_RE.findall(body)))[:MAX_SUB_LINKS_PER_PLAYLIST]
    for sub_u in sub_links:
        clean_sub = sub_u.strip()
        if is_junk_stream_url(clean_sub):
            continue
        if depth == 0 and clean_sub.lower().endswith((".m3u", ".m3u8", ".pls")) and clean_sub != url:
            nested = harvest_single_playlist(clean_sub, depth=1)
            if nested:
                found.extend(nested)
                continue
        found.append({
            "name": infer_name_from_url(clean_sub),
            "tvg_id": "",
            "group": "Harvested",
            "lang": "",
            "url": clean_sub,
            "source_playlist": url,
        })
    return found


def write_harvest_outputs(channels):
    payload = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "total": len(channels),
        "channels": channels,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def esc(val):
        return str(val or "").replace('"', "'").replace("\n", " ").strip()

    lines = ["#EXTM3U"]
    for ch in channels:
        raw_url = ch["url"]
        ua, ref = "", ""
        if "|" in raw_url:
            clean_u, extra = raw_url.split("|", 1)
            for part in extra.split("&"):
                if "=" in part:
                    k, v = part.split("=", 1)
                    if k.strip().lower() == "user-agent":
                        ua = v.strip()
                    elif k.strip().lower() == "referer":
                        ref = v.strip()
        else:
            clean_u = raw_url

        name = esc(ch.get("name") or "Live Channel")
        tvg_id = esc(ch.get("tvg_id") or "")
        group = esc(ch.get("group") or "Harvested")
        lang = esc(ch.get("lang") or "")
        lang_part = f' tvg-language="{lang}"' if lang else ""

        lines.append(
            f'#EXTINF:-1 tvg-id="{tvg_id}" tvg-name="{name}" '
            f'tvg-logo=""{lang_part} group-title="{group}",{name}'
        )
        if ua:
            lines.append(f"#EXTVLCOPT:http-user-agent={ua}")
        if ref:
            lines.append(f"#EXTVLCOPT:http-referrer={ref}")
        lines.append(clean_u)

    OUT_M3U.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    t0 = time.time()
    target_urls = collect_playlist_urls()
    log(f"[DeepHarvester] {len(target_urls)} ti playlist/feed theke channel harvest shuru hocche...")

    all_items = []
    done = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as executor:
        futures = {executor.submit(harvest_single_playlist, u, 0): u for u in target_urls}
        for fut in as_completed(futures):
            done += 1
            try:
                res = fut.result()
                if res:
                    all_items.extend(res)
            except Exception:
                pass
            if done % 250 == 0 or done == len(target_urls):
                log(f"[DeepHarvester] Progress: {done}/{len(target_urls)} feeds | Raw harvested: {len(all_items)}")

    unique_channels = []
    seen_urls = set()
    for item in all_items:
        u = item.get("url", "").strip()
        base_u = u.split("|", 1)[0].strip()
        if not base_u or base_u in seen_urls:
            continue
        seen_urls.add(base_u)
        unique_channels.append(item)

    write_harvest_outputs(unique_channels)
    elapsed = time.time() - t0
    log(
        f"[DeepHarvester] Somponno! {len(unique_channels)} ti unique channel "
        f"{OUT_M3U} o {OUT_JSON} e save hoyeche ({elapsed:.1f}s)."
    )


if __name__ == "__main__":
    main()
