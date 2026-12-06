import json
import re
import ssl
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_PREMIUM_M3U = Path("premium_candidates.m3u")
OUT_PREMIUM_JSON = Path("premium_candidates.json")
HARVESTED_JSON = Path("harvested_playlists.json")
DISCOVERED_JSON = Path("discovered_sources.json")

WORKERS = 40
REQUEST_TIMEOUT = 8
MAX_FEED_BYTES = 3_500_000

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

# Legitimate FAST / public / open-directory feeds (no DRM/auth bypass)
AUTHORIZED_FAST_AND_PUBLIC_FEEDS = [
    ("FAST-TV", "https://i.mjh.nz/SamsungTVPlus/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/PlutoTV/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/Plex/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/Roku/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/Stirr/all.m3u8"),
    ("FAST-TV", "https://www.apsattv.com/lg.m3u"),
    ("FAST-TV", "https://www.apsattv.com/vizio.m3u"),
    ("FAST-TV", "https://www.apsattv.com/xumo.m3u"),
    ("FAST-TV", "https://www.apsattv.com/distrotv.m3u"),
    ("FAST-TV", "https://www.apsattv.com/localnow.m3u"),
    ("FAST-TV", "https://www.apsattv.com/tubi.m3u"),
    ("FAST-TV", "https://www.apsattv.com/redbox.m3u"),
    ("OpenDir", "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8"),
    ("IPTV-org", "https://iptv-org.github.io/iptv/categories/movies.m3u"),
    ("IPTV-org", "https://iptv-org.github.io/iptv/categories/sports.m3u"),
    ("IPTV-org", "https://iptv-org.github.io/iptv/categories/entertainment.m3u"),
    ("IPTV-org", "https://iptv-org.github.io/iptv/categories/documentary.m3u"),
    ("IPTV-org", "https://iptv-org.github.io/iptv/categories/kids.m3u"),
]

# Well-known premium / high-demand channel brand patterns to match against public/FAST feeds
PREMIUM_PATTERNS = {
    "Sports": re.compile(
        r"\b(star sports|sony ten|sony sports|ten sports|t sports|willow|eurosport|"
        r"bein sports|sky sports|tnt sports|fox sports|espn|dazn|super sport|dd sports|sports 18|fancode)\b",
        re.I,
    ),
    "Movies": re.compile(
        r"\b(hbo|star movies|star gold|sony max|sony pix|zee cinema|zee bangla cinema|"
        r"jalsha movies|colors cineplex|and pictures|amc|cinemax|showtime|tcm|paramount|mgm|lionsgate|starz|rakuten)\b",
        re.I,
    ),
    "Informative": re.compile(
        r"\b(discovery|animal planet|national geographic|nat geo|history|bbc earth|travel xp|science channel|nasa|dw documentary|cgtn documentary)\b",
        re.I,
    ),
    "Kids & Animation": re.compile(
        r"\b(cartoon network|disney|nickelodeon|nick|pogo|sony yay|hungama|duronto|cbeebies|pbs kids|boomerang|animax)\b",
        re.I,
    ),
    "Entertainment & News": re.compile(
        r"\b(star plus|star jalsha|zee tv|zee bangla|sony sab|sony aath|colors|colors bangla|"
        r"bbc|cnn|al jazeera|sky news|cnbc|bloomberg|comedy central|tlc|mtv|vh1)\b",
        re.I,
    ),
}

BLOCKED_PLACEHOLDER_RE = re.compile(r"(\[[^\]]+\]|\{[^}]+\}|<[^>]+>)")
TOKEN_QUERY_RE = re.compile(r"(\?|&)(token|hdnts|wmsAuthSign|signature|auth|expires|policy)=", re.I)


def log(msg):
    print(msg, flush=True)


def fetch_url(url, timeout=REQUEST_TIMEOUT, max_bytes=MAX_FEED_BYTES):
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


def parse_m3u_text(text, source_label, feed_url):
    items = []
    meta = None
    vlc_ua, vlc_ref = "", ""

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            def attr(k):
                m = re.search(rf'{k}="([^"]*)"', line, re.I)
                return m.group(1).strip() if m else ""

            title = line.rsplit(",", 1)[-1].strip() if "," in line else ""
            if not title or title.startswith("#EXT"):
                title = attr("tvg-name") or "Channel"

            meta = {
                "name": title,
                "tvg_id": attr("tvg-id"),
                "group": attr("group-title") or "General",
                "lang": (attr("tvg-language") or attr("language")).lower(),
                "source": source_label,
                "feed_url": feed_url,
            }
            vlc_ua, vlc_ref = "", ""
        elif line.startswith("#EXTVLCOPT:"):
            opt = line.split(":", 1)[1].strip()
            if opt.lower().startswith("http-user-agent="):
                vlc_ua = opt.split("=", 1)[1].strip()
            elif opt.lower().startswith("http-referrer="):
                vlc_ref = opt.split("=", 1)[1].strip()
        elif meta and not line.startswith("#"):
            stream_u = line.split("#")[0].strip()
            if stream_u.startswith(("http://", "https://")):
                if "|" not in stream_u and (vlc_ua or vlc_ref):
                    opts = []
                    if vlc_ua:
                        opts.append(f"User-Agent={vlc_ua}")
                    if vlc_ref:
                        opts.append(f"Referer={vlc_ref}")
                    stream_u = f"{stream_u}|{'&'.join(opts)}"

                base_u = stream_u.split("|", 1)[0].strip()
                if not BLOCKED_PLACEHOLDER_RE.search(base_u) and not TOKEN_QUERY_RE.search(base_u):
                    meta["url"] = stream_u
                    items.append(meta)
            meta = None
            vlc_ua, vlc_ref = "", ""

    return items


def match_premium_category(channel):
    name = channel.get("name", "")
    group = channel.get("group", "")
    tvg_id = channel.get("tvg_id", "")
    haystack = f"{name} {group} {tvg_id}"

    for cat_name, pattern in PREMIUM_PATTERNS.items():
        if pattern.search(haystack):
            return cat_name
    return ""


def collect_from_feeds():
    feed_list = list(AUTHORIZED_FAST_AND_PUBLIC_FEEDS)

    if DISCOVERED_JSON.exists():
        try:
            d_data = json.loads(DISCOVERED_JSON.read_text(encoding="utf-8"))
            for u in (d_data.get("all_upstream_sources", []) + d_data.get("all_bot_playlists", [])):
                if isinstance(u, str) and u.startswith(("http://", "https://")):
                    low = u.lower()
                    if any(k in low for k in ("fast", "pluto", "samsung", "plex", "roku", "tubi", "xumo", "sports", "movies", "kids", "doc")):
                        feed_list.append(("Discovered-FAST/Public", u.strip()))
        except Exception:
            pass

    # Deduplicate feeds by URL
    unique_feeds = []
    seen_f = set()
    for lbl, f_url in feed_list:
        if f_url not in seen_f:
            seen_f.add(f_url)
            unique_feeds.append((lbl, f_url))

    log(f"[PremiumResearch] {len(unique_feeds)} ti authorized FAST/public feed scan kora hocche...")
    matched = []
    done = 0

    def worker(entry):
        lbl, fu = entry
        txt = fetch_url(fu)
        if not txt or "#EXTINF" not in txt:
            return []
        parsed = parse_m3u_text(txt, lbl, fu)
        hits = []
        for ch in parsed:
            prem_cat = match_premium_category(ch)
            if prem_cat:
                ch_copy = dict(ch)
                ch_copy["premium_category"] = prem_cat
                ch_copy["access_mode"] = "public_fast_or_free_feed"
                hits.append(ch_copy)
        return hits

    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = [ex.submit(worker, item) for item in unique_feeds]
        for fut in as_completed(futs):
            done += 1
            try:
                matched.extend(fut.result())
            except Exception:
                pass
            if done % 10 == 0 or done == len(unique_feeds):
                log(f"[PremiumResearch] Feed progress: {done}/{len(unique_feeds)} | Premium candidates: {len(matched)}")

    return matched


def collect_from_harvested_json():
    if not HARVESTED_JSON.exists():
        return []
    hits = []
    try:
        data = json.loads(HARVESTED_JSON.read_text(encoding="utf-8"))
        for ch in data.get("channels", []):
            if not isinstance(ch, dict):
                continue
            u = (ch.get("url") or "").strip()
            base_u = u.split("|", 1)[0].strip()
            if not base_u or BLOCKED_PLACEHOLDER_RE.search(base_u) or TOKEN_QUERY_RE.search(base_u):
                continue
            prem_cat = match_premium_category(ch)
            if prem_cat:
                ch_copy = dict(ch)
                ch_copy["source"] = ch.get("source") or "Harvested-Public"
                ch_copy["premium_category"] = prem_cat
                ch_copy["access_mode"] = "public_fast_or_free_feed"
                hits.append(ch_copy)
    except Exception as e:
        log(f"[PremiumResearch] harvested_playlists.json read warning: {e}")
    return hits


def save_outputs(channels):
    payload = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "note": "Legitimate public/FAST/free-feed premium candidates only; subject to live & speed validation.",
        "total": len(channels),
        "channels": channels,
    }
    OUT_PREMIUM_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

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

        name = esc(ch.get("name") or "Channel")
        tvg_id = esc(ch.get("tvg_id") or "")
        grp = esc(ch.get("premium_category") or ch.get("group") or "Premium-Public")
        lines.append(
            f'#EXTINF:-1 tvg-id="{tvg_id}" tvg-name="{name}" '
            f'tvg-logo="" group-title="{grp}",{name}'
        )
        if ua:
            lines.append(f"#EXTVLCOPT:http-user-agent={ua}")
        if ref:
            lines.append(f"#EXTVLCOPT:http-referrer={ref}")
        lines.append(clean_u)

    OUT_PREMIUM_M3U.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    t0 = time.time()
    feed_hits = collect_from_feeds()
    harvest_hits = collect_from_harvested_json()

    unique = []
    seen_urls = set()
    for item in (feed_hits + harvest_hits):
        u = (item.get("url") or "").strip()
        base_u = u.split("|", 1)[0].strip()
        if not base_u or base_u in seen_urls:
            continue
        seen_urls.add(base_u)
        unique.append(item)

    save_outputs(unique)
    elapsed = time.time() - t0
    log(
        f"[PremiumResearch] Somponno! {len(unique)} ti বৈধ public/FAST premium candidate "
        f"{OUT_PREMIUM_M3U} o {OUT_PREMIUM_JSON} e save hoyeche ({elapsed:.1f}s)."
    )


if __name__ == "__main__":
    main()
