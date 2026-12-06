"""
Autonomous Synthesized Channel Scraper
Built automatically by inspecting external IPTV scraper scripts (ignoring others' .m3u/.m3u8 playlists)
and combining discovered API/web scraping endpoints with structured stream/channel extraction.
"""
import json
import re
import ssl
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_SYNTH_M3U = Path("synthesized_channels.m3u")
OUT_SYNTH_JSON = Path("synthesized_channels.json")

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

DEFAULT_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

# Learned scraping endpoints (API / web pages / directories) from analyzed scripts
LEARNED_SCRAPE_ENDPOINTS = [
    "https://webtv.nettv.com.np/",
    "https://webtv.nettv.com.np",
    "https://ott-resources.geniustv.geniussystems.com.np/nimble/wmsauthsign",
    "https://ott-livetv-resources.geniustv.geniussystems.com.np/subscriber/livetv/v1/namespaces/",
    "https://livetvmax.com/channels/videoland-sports/",
    "https://livetvmax.com/channels/elta-sports1/",
    "https://livetvmax.com/channels/elta-sports2/",
    "https://livetvmax.com/channels/dazn1/",
    "https://livetvmax.com/channels/dazn2/",
    "https://thetvapp.to",
    "http://drewlive24.duckdns.org",
    "https://v2.redeitv.com.br/channels?sort=recent",
    "https://v2.redeitv.com.br/",
    "http://tv.arrownetsylhet.com/",
    "http://176.119.29.52/live/$",
    "http://freeiptv25.netlify.app/live/$",
    "https://api.ipify.org",
    "https://gitee.com/xxy002/zhiboyuan/raw/master/zby.txt",
    "https://gitcode.net/MZ011/BHJK/-/raw/master/BHZB1.txt",
    "http://47.99.102.252/live.txt",
    "http://ttkx.live",
    "http://117.72.68.25",
    "https://live.fanmingming.com/e.xml,https://epg.112114.xyz/pp.xml.gz,https://assets.livednow.com/epg.xml",
    "http://tonkiang.us",
    "https://tinyurl.com",
    "https://www.vavoo.tv/api/app/ping",
    "https://vavoo.to/mediahubmx-resolve.json",
    "https://daddylive.sx/",
    "https://mfp.com",
    "https://tvproxy.com",
    "https://vavoo.to/vavoo-iptv/play/277580225585f503fbfc87",
    "http://rihou.cc",
    "http://ox.my.to/8/3199728.txt",
    "https://qu.ax/MWZsS.txt",
    "http://gg.7749.org/z/i/gdss.txt",
]

STREAM_URL_RE = re.compile(r"https?://[^\s\'\"<>`\\)]+?\.m3u8(?:\?[^\s\'\"<>`\\)]*)?", re.I)

def log(msg):
    print(msg, flush=True)

def fetch_page(url, timeout=10, max_bytes=1_500_000):
    try:
        headers = {"User-Agent": DEFAULT_UA, "Accept": "*/*"}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            return resp.read(max_bytes).decode("utf-8", errors="ignore")
    except Exception:
        return ""

def infer_channel_name(stream_url, fallback_idx):
    try:
        path_parts = [p for p in urllib.parse.urlparse(stream_url).path.split("/") if p]
        for part in reversed(path_parts):
            low = part.lower()
            if low in ("index.m3u8", "playlist.m3u8", "master.m3u8", "live.m3u8", "hls", "live", "stream"):
                continue
            cleaned = re.sub(r"\.m3u8?$", "", part, flags=re.I)
            cleaned = re.sub(r"[-_]+", " ", cleaned).strip()
            if len(cleaned) >= 2:
                return cleaned.title()
    except Exception:
        pass
    return f"Channel {fallback_idx}"

def extract_channels_from_endpoint(ep_url):
    results = []
    body = fetch_page(ep_url)
    if not body:
        return results

    stripped = body.strip()
    if stripped.startswith(("{", "[")):
        try:
            parsed = json.loads(stripped)
            blob = json.dumps(parsed)
            for idx, m_url in enumerate(dict.fromkeys(STREAM_URL_RE.findall(blob)), 1):
                results.append({"name": infer_channel_name(m_url, idx), "url": m_url.strip(), "source_endpoint": ep_url})
            if results:
                return results
        except Exception:
            pass

    for idx, (ext_line, s_url) in enumerate(re.findall(r"(#EXTINF[^\n]+)\n(https?://[^\s\n]+)", body, re.I), 1):
        ch_title = ext_line.rsplit(",", 1)[-1].strip() if "," in ext_line else infer_channel_name(s_url, idx)
        results.append({"name": ch_title or infer_channel_name(s_url, idx), "url": s_url.strip(), "source_endpoint": ep_url})

    seen_urls = {r["url"] for r in results}
    for idx, m_url in enumerate(dict.fromkeys(STREAM_URL_RE.findall(body)), len(results) + 1):
        clean_u = m_url.strip()
        if clean_u not in seen_urls:
            seen_urls.add(clean_u)
            results.append({"name": infer_channel_name(clean_u, idx), "url": clean_u, "source_endpoint": ep_url})

    return results

def main():
    log(f"[SynthScraper] {len(LEARNED_SCRAPE_ENDPOINTS)} ti learned endpoint theke channel collect hocche...")
    collected = []
    seen_u = set()

    with ThreadPoolExecutor(max_workers=24) as pool:
        futures = {pool.submit(extract_channels_from_endpoint, ep): ep for ep in LEARNED_SCRAPE_ENDPOINTS}
        for fut in as_completed(futures):
            for item in fut.result():
                u = item["url"]
                if u not in seen_u:
                    seen_u.add(u)
                    collected.append(item)

    OUT_SYNTH_JSON.write_text(json.dumps({"updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()), "total": len(collected), "channels": collected}, indent=2), encoding="utf-8")
    m3u_lines = ["#EXTM3U"]
    for ch in collected:
        safe_name = ch["name"].replace("\n", " ").replace(",", " ").strip()
        m3u_lines.append(f'#EXTINF:-1 tvg-name="{safe_name}" group-title="Synthesized",{safe_name}')
        m3u_lines.append(ch["url"])
    OUT_SYNTH_M3U.write_text("\n".join(m3u_lines) + "\n", encoding="utf-8")
    log(f"[SynthScraper] Mot {len(collected)} ti channel {OUT_SYNTH_M3U} e save hoyeche.")

if __name__ == "__main__":
    main()
