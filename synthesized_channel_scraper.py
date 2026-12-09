"""
Autonomous Synthesized Channel Scraper (V6 — Multi-Format Discovery + 3-Step Stream Verification)
- Multi-format extraction: M3U8, TS, MPD, JSON/API fields, Base64/Escaped JS, Nested M3U8, M3U #EXTINF
- Auto Categorization & Language/Region detection
- 3-Step Verification: HTTP Status + Retry -> HLS Master/Media/MPD Validation -> Segment Availability Check
"""
import base64
import json
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_SYNTH_M3U = Path("synthesized_channels.m3u")
OUT_SYNTH_JSON = Path("synthesized_channels.json")

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

DEFAULT_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
LEARNED_SCRAPE_ENDPOINTS = [
  "http://drewlive24.duckdns.org",
  "https://thetvapp.to",
  "https://tinyurl.com/DrewLive002-epg",
  "https://livetvmax.com/channels/videoland-sports/",
  "https://livetvmax.com/channels/elta-sports1/",
  "https://livetvmax.com/channels/elta-sports2/",
  "https://livetvmax.com/channels/dazn1/",
  "https://livetvmax.com/channels/dazn2/"
]

STREAM_URL_RE = re.compile(r"https?://[^\s\x27\\\"<>`\)]+(?:\.m3u8|\.ts|\.mpd|\.m3u)(?:\?[^\s\x27\\\"<>`\)]*)?|https?://[^\s\x27\\\"<>`\)]*(?:/live/|/hls/|/stream/)[^\s\x27\\\"<>`\)]*", re.I)
ESCAPED_STREAM_RE = re.compile(r"https?:(?:\\/|/)+[^\s\x27\\\"<>`\)]+(?:\.m3u8|\.ts|\.mpd|\.m3u)(?:\\?[^\s\x27\\\"<>`\)]*)?", re.I)
JSON_STREAM_RE = re.compile(r"(?:stream_url|hls|m3u8|play_url|playback_url|manifest|mpd|url|file|source)\s*[:=]\s*[\x27\"]([^\x27\"]+)[\x27\"]", re.I)
DROP_LANG_RE = re.compile(r"\b(tamil|telugu|malayalam|kannada|marathi|punjabi|gujarati|odia|assamese|bhojpuri|urdu|arabic|nepali|spanish|french|german|russian|portuguese|thai|polish)\b", re.I)
SPORTS_RE = re.compile(r"\b(sport|sports|cricket|football|soccer|espn|willow|eurosport|bein|ten sports|star sports|t sports)\b", re.I)
KIDS_RE = re.compile(r"\b(kids|cartoon|animation|anime|nick|disney|pogo|sonic yay|hungama|duronto|rongeen|boomerang|cbeebies)\b", re.I)
INFO_RE = re.compile(r"\b(discovery|animal planet|national geographic|nat geo|history|bbc earth|science|documentary|nasa|dw)\b", re.I)
KOLKATA_MOVIE_RE = re.compile(r"\b(jalsha movies|zee bangla cinema|colors bangla cinema|bangla cinema|bengali cinema|kolkata movie)\b", re.I)
INDIA_BANGLA_RE = re.compile(r"\b(star jalsha|jalsha|zee bangla|sony aath|colors bangla|sun bangla|akash aath|dd bangla|abp ananda|news18 bangla|zee 24 ghanta|kolkata tv|calcutta news)\b", re.I)
BD_RE = re.compile(r"\b(bangladesh|bangladeshi|somoy|jamuna|ekattor|channel 24|dbc|independent|atn bangla|atn news|channel i|banglavision|maasranga|deepto|boishakhi|desh tv|nagorik|gtv|satv|mohona|bijoy|ekhon|global tv|ntv|rtv|btv)\b", re.I)
HINDI_MOVIE_RE = re.compile(r"\b(star gold|sony max|sony wah|zee cinema|zee classic|zee action|zee bollywood|colors cineplex|and pictures|&pictures|b4u movies|goldmines|manoranjan)\b", re.I)
HINDI_RE = re.compile(r"\b(hindi|bollywood|star plus|star bharat|sony sab|sab tv|sony tv|colors tv|zee tv|aaj tak|abp news|ndtv|india tv|news18|republic bharat|dd national|dd news)\b", re.I)
ENG_MOVIE_RE = re.compile(r"\b(star movies|hbo|sony pix|zee cafe|and priv|&priv|movies now|mnx|romedy now|warner|paramount|amc|cinemax|showtime)\b", re.I)

def log(msg):
    print(msg, flush=True)

def clean_and_resolve_url(raw_u, base_url=""):
    if not raw_u or not isinstance(raw_u, str):
        return ""
    u = raw_u.replace("\\/", "/").replace("\\u002f", "/").replace("\\u002F", "/").strip()
    u = u.rstrip(".,;\x27\\\")]}> ")
    if u.startswith(("http://", "https://")):
        return u
    if base_url and u and not u.startswith(("#", "javascript:", "data:")):
        return urllib.parse.urljoin(base_url, u)
    return ""

def looks_like_stream_url(u):
    if not u or not u.startswith(("http://", "https://")):
        return False
    low = u.lower()
    path_only = low.split("?")[0]
    if any(path_only.endswith(ext) for ext in (".m3u8", ".ts", ".mpd", ".m3u")):
        return True
    return any(seg in low for seg in ("/live/", "/hls/", "/stream/", ".m3u8?", ".ts?"))

def extract_from_json_node(node, base_url="", out=None):
    if out is None:
        out = set()
    if isinstance(node, dict):
        host_hint = base_url
        for hk in ("base_url", "baseUrl", "server", "cdn", "host", "domain"):
            hv = node.get(hk)
            if isinstance(hv, str) and hv.startswith(("http://", "https://")):
                host_hint = hv.rstrip("/") + "/"
                break
        for k, v in node.items():
            kl = str(k).lower()
            if isinstance(v, str):
                cand = clean_and_resolve_url(v, host_hint)
                if cand and (looks_like_stream_url(cand) or kl in ("stream_url", "hls", "m3u8", "play_url", "playback_url", "manifest", "mpd")):
                    out.add(cand)
                else:
                    for m in STREAM_URL_RE.findall(v):
                        rc = clean_and_resolve_url(m, host_hint)
                        if rc:
                            out.add(rc)
            elif isinstance(v, (dict, list)):
                extract_from_json_node(v, host_hint, out)
    elif isinstance(node, list):
        for item in node:
            extract_from_json_node(item, base_url, out)
    return out

def extract_base64_urls(text, base_url=""):
    found = set()
    for b64 in re.findall(r"[A-Za-z0-9+/=]{24,}", text):
        try:
            padded = b64 + ("=" * ((4 - len(b64) % 4) % 4))
            dec = base64.b64decode(padded, validate=False).decode("utf-8", errors="ignore")
            if "http" in dec or ".m3u8" in dec or ".ts" in dec:
                for m in STREAM_URL_RE.findall(dec):
                    rc = clean_and_resolve_url(m, base_url)
                    if rc:
                        found.add(rc)
        except Exception:
            continue
    return found

def resolve_nested_m3u8_links(m3u8_url, max_depth=2, max_children=12):
    nested = []
    visited = {m3u8_url}
    queue = [(m3u8_url, 0)]
    while queue and len(nested) < max_children:
        cur_url, depth = queue.pop(0)
        if depth >= max_depth:
            continue
        try:
            req = urllib.request.Request(cur_url, headers={"User-Agent": DEFAULT_UA, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=6, context=SSL_CTX) as resp:
                txt = resp.read(262_144).decode("utf-8", errors="ignore")
        except Exception:
            continue
        for line in txt.splitlines():
            s_line = line.strip()
            if not s_line or s_line.startswith("#"):
                continue
            resolved = clean_and_resolve_url(s_line, cur_url)
            if not resolved or resolved in visited:
                continue
            visited.add(resolved)
            if looks_like_stream_url(resolved):
                nested.append(resolved)
                if len(nested) >= max_children:
                    break
                if ".m3u8" in resolved.lower().split("?")[0] and depth + 1 < max_depth:
                    queue.append((resolved, depth + 1))
    return nested

def auto_categorize(name, url=""):
    t = f"{name} {url}".lower()
    if DROP_LANG_RE.search(t):
        return None
    path_low = url.lower().split("?")[0]
    if ".m3u" in path_low and not path_low.endswith((".m3u8", ".ts", ".mpd")):
        return None
    is_music = bool(re.search(r"\b(music|song|gaan|mtv|vevo|sangeet|9xm|zing)\b", t))
    if SPORTS_RE.search(t): return "Sports"
    if KIDS_RE.search(t): return "Kids & Animation"
    if INFO_RE.search(t): return "Informative"
    if KOLKATA_MOVIE_RE.search(t): return "Kolkata Movies"
    if INDIA_BANGLA_RE.search(t): return "Bangla Music" if is_music else "Bangla (India)"
    if BD_RE.search(t) or "jagobd" in t or "aynaott" in t: return "Bangla Music" if is_music else "Bangladesh"
    if HINDI_MOVIE_RE.search(t): return "Hindi Movies"
    if HINDI_RE.search(t): return "Hindi Music" if is_music else "India"
    if ENG_MOVIE_RE.search(t): return "English Movies"
    if re.search(r"\b(bbc|cnn|cnbc|bloomberg|al jazeera|france 24|nhk|cgtn|cbs|nbc|abc|fox|itv|sky|comedy central|tlc|mtv|vh1)\b", t):
        return "English Music" if is_music else "English Entertainment"
    return "Unknown"

def infer_channel_name(stream_url, fallback_idx):
    try:
        path_parts = [p for p in urllib.parse.urlparse(stream_url).path.split("/") if p]
        for part in reversed(path_parts):
            low = part.lower()
            if low in ("index.m3u8", "playlist.m3u8", "master.m3u8", "live.m3u8", "hls", "live", "stream", "chunklist.m3u8", "manifest.mpd"):
                continue
            cleaned = re.sub(r"\.(m3u8?|ts|mpd)$", "", part, flags=re.I)
            cleaned = re.sub(r"([a-z])([A-Z])", r"\1 \2", cleaned)
            cleaned = re.sub(r"[-_]+", " ", cleaned).strip()
            if len(cleaned) >= 2 and not cleaned.isdigit():
                return cleaned.title()
    except Exception:
        pass
    return f"Channel {fallback_idx}"

def _open_stream_url(target_url, timeout=5.5, retries=1):
    headers = {"User-Agent": DEFAULT_UA, "Accept": "*/*"}
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(target_url, headers=headers)
            resp = urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX)
            status = getattr(resp, "status", None) or resp.getcode()
            if status in (200, 206):
                return resp
            resp.close()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(0.6 * (attempt + 1))
                continue
            return None
        except Exception:
            if attempt < retries:
                time.sleep(0.5 * (attempt + 1))
                continue
            return None
    return None

def _check_segment_available(seg_url, timeout=3.5):
    if not seg_url or not seg_url.startswith(("http://", "https://")):
        return False
    resp = _open_stream_url(seg_url, timeout=timeout, retries=1)
    if not resp:
        return False
    try:
        chunk = resp.read(2048)
        return len(chunk) > 0
    except Exception:
        return False
    finally:
        try:
            resp.close()
        except Exception:
            pass

def _extract_first_media_entry(playlist_text, playlist_url):
    variant_m3u8 = ""
    segment_url = ""
    lines = [ln.strip() for ln in playlist_text.splitlines() if ln.strip()]
    for idx, ln in enumerate(lines):
        if ln.startswith("#"):
            continue
        resolved = clean_and_resolve_url(ln, playlist_url)
        if not resolved:
            continue
        prev_tag = lines[idx - 1].upper() if idx > 0 and lines[idx - 1].startswith("#") else ""
        if "#EXT-X-STREAM-INF" in prev_tag or ".m3u8" in resolved.lower().split("?")[0]:
            if not variant_m3u8:
                variant_m3u8 = resolved
        elif not segment_url:
            segment_url = resolved
    return variant_m3u8, segment_url

def verify_stream_3step(stream_url, timeout=5.5):
    if not stream_url or not stream_url.startswith(("http://", "https://")):
        return False, "invalid_url"
    # Step 1: HTTP Status Check with retry
    resp = _open_stream_url(stream_url, timeout=timeout, retries=1)
    if not resp:
        return False, "http_unreachable"
    try:
        sample = resp.read(65536)
    except Exception:
        return False, "read_error"
    finally:
        try:
            resp.close()
        except Exception:
            pass
    if not sample:
        return False, "empty_response"
    if sample[0] == 0x47:
        return True, "verified_ts"
    txt = sample.decode("utf-8", errors="ignore")
    low = txt.lower()
    if "#ext-x-endlist" in low:
        return False, "vod_endlist"
    if any(k in low for k in ("sample-aes", "widevine", "playready")):
        return False, "drm_protected"
    if "<mpd" in low and ("<period" in low or "<representation" in low or "</mpd>" in low):
        return True, "verified_mpd"
    # Step 2: HLS Playlist Validation (Master -> Media resolution)
    if "#extm3u" in low:
        variant_url, seg_url = _extract_first_media_entry(txt, stream_url)
        if variant_url and not seg_url:
            v_resp = _open_stream_url(variant_url, timeout=timeout, retries=1)
            if not v_resp:
                return False, "variant_unreachable"
            try:
                v_sample = v_resp.read(65536)
            except Exception:
                return False, "variant_read_error"
            finally:
                try:
                    v_resp.close()
                except Exception:
                    pass
            v_txt = v_sample.decode("utf-8", errors="ignore")
            v_low = v_txt.lower()
            if "#ext-x-endlist" in v_low:
                return False, "variant_vod_endlist"
            if any(k in v_low for k in ("sample-aes", "widevine", "playready")):
                return False, "variant_drm"
            _, seg_url = _extract_first_media_entry(v_txt, variant_url)
        # Step 3: Segment Availability Check
        if seg_url:
            if _check_segment_available(seg_url, timeout=3.5):
                return True, "verified_hls_segment"
            return False, "segment_unavailable"
        if any(tag in low for tag in ("#extinf", "#ext-x-targetduration", "#ext-x-stream-inf")):
            return True, "verified_hls_manifest"
    return False, "not_valid_stream"

def is_stream_playable_hls(stream_url, timeout=5.5):
    ok, _reason = verify_stream_3step(stream_url, timeout=timeout)
    return ok

def extract_channels_from_endpoint(ep_url):
    results = []
    try:
        headers = {"User-Agent": DEFAULT_UA, "Accept": "*/*"}
        req = urllib.request.Request(ep_url, headers=headers)
        with urllib.request.urlopen(req, timeout=9, context=SSL_CTX) as resp:
            body = resp.read(1_500_000).decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as e:
        return [], f"HTTP {e.code}"
    except urllib.error.URLError as e:
        return [], f"net:{str(e.reason)[:25]}"
    except Exception as e:
        return [], f"err:{type(e).__name__}"
    if not body: return [], "empty"
    collected_urls = set()
    extinf_meta = {}
    for ext_line, s_url in re.findall(r"(#EXTINF[^\r\n]+)[\r\n]+([^\s\r\n]+)", body, re.I):
        resolved_s = clean_and_resolve_url(s_url, ep_url)
        if resolved_s and looks_like_stream_url(resolved_s):
            collected_urls.add(resolved_s)
            ch_title = ext_line.rsplit(",", 1)[-1].strip() if "," in ext_line else ""
            gm = re.search(r"group-title=\"([^\"]*)\"", ext_line, re.I)
            raw_grp = gm.group(1).strip() if gm else ""
            extinf_meta[resolved_s] = (ch_title, raw_grp)
    stripped = body.strip()
    if stripped.startswith(("{", "[")):
        try:
            parsed = json.loads(stripped)
            extract_from_json_node(parsed, ep_url, collected_urls)
            blob = json.dumps(parsed).replace("\\/", "/")
            for m_url in STREAM_URL_RE.findall(blob) + ESCAPED_STREAM_RE.findall(blob):
                rc = clean_and_resolve_url(m_url, ep_url)
                if rc and looks_like_stream_url(rc):
                    collected_urls.add(rc)
            for _k, j_val in JSON_STREAM_RE.findall(blob):
                rc = clean_and_resolve_url(j_val, ep_url)
                if rc and looks_like_stream_url(rc):
                    collected_urls.add(rc)
        except Exception:
            pass
    for m_url in STREAM_URL_RE.findall(body) + ESCAPED_STREAM_RE.findall(body):
        rc = clean_and_resolve_url(m_url, ep_url)
        if rc and looks_like_stream_url(rc):
            collected_urls.add(rc)
    collected_urls.update(extract_base64_urls(body, ep_url))
    nested_seeds = [u for u in list(collected_urls) if ".m3u8" in u.lower().split("?")[0]][:5]
    for n_seed in nested_seeds:
        for child_u in resolve_nested_m3u8_links(n_seed):
            collected_urls.add(child_u)
    for idx, u_val in enumerate(sorted(collected_urls), 1):
        ch_title, raw_grp = extinf_meta.get(u_val, ("", ""))
        nm = ch_title or infer_channel_name(u_val, idx)
        grp = auto_categorize(f"{nm} {raw_grp}", u_val)
        if grp:
            results.append({"name": nm, "url": u_val, "group": grp, "source_endpoint": ep_url})
    if not results: return [], "no_stream_found"
    return results, None

def main():
    log(f"[SynthScraper V6] {len(LEARNED_SCRAPE_ENDPOINTS)} ti learned endpoint theke channel collect hocche...")
    raw_candidates = []
    seen_u = set()
    err_counter = Counter()
    working_endpoints = 0
    with ThreadPoolExecutor(max_workers=20) as pool:
        futures = {pool.submit(extract_channels_from_endpoint, ep): ep for ep in LEARNED_SCRAPE_ENDPOINTS}
        for fut in as_completed(futures):
            items, err_reason = fut.result()
            if err_reason:
                err_counter[err_reason] += 1
            elif items:
                working_endpoints += 1
                for item in items:
                    u = item["url"]
                    if u not in seen_u:
                        seen_u.add(u)
                        raw_candidates.append(item)
    verified_channels = []
    unverified_channels = []
    verify_stats = Counter()
    batch_sz = 400
    for b_idx in range(0, len(raw_candidates), batch_sz):
        batch_slice = raw_candidates[b_idx:b_idx + batch_sz]
        with ThreadPoolExecutor(max_workers=32) as vpool:
            vfut = {vpool.submit(verify_stream_3step, ch["url"]): ch for ch in batch_slice}
            for fut in as_completed(vfut):
                ch_rec = dict(vfut[fut])
                ok, v_reason = fut.result()
                verify_stats[v_reason] += 1
                if ok:
                    ch_rec["verification_status"] = "VERIFIED"
                    ch_rec["verification_detail"] = v_reason
                    verified_channels.append(ch_rec)
                else:
                    ch_rec["verification_status"] = "UNVERIFIED"
                    ch_rec["verification_detail"] = v_reason
                    unverified_channels.append(ch_rec)
    final_list = verified_channels
    OUT_SYNTH_JSON.write_text(
        json.dumps(
            {
                "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
                "working_endpoints": working_endpoints,
                "total_endpoints": len(LEARNED_SCRAPE_ENDPOINTS),
                "verified_playable": len(verified_channels),
                "unverified_count": len(unverified_channels),
                "verification_breakdown": dict(verify_stats.most_common()),
                "total": len(final_list),
                "errors": dict(err_counter.most_common(6)),
                "channels": final_list,
                "unverified_channels": unverified_channels[:1500],
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    m3u_lines = ["#EXTM3U"]
    for ch in final_list:
        safe_name = ch["name"].replace("\n", " ").replace(",", " ").strip()
        grp_name = ch.get("group") or "English Entertainment"
        m3u_lines.append(f"#EXTINF:-1 tvg-name=\"{safe_name}\" group-title=\"{grp_name}\",{safe_name}")
        m3u_lines.append(ch["url"])
    OUT_SYNTH_M3U.write_text("\n".join(m3u_lines) + "\n", encoding="utf-8")
    err_summary = ", ".join(f"{k}:{v}" for k, v in err_counter.most_common(5)) or "none"
    log(
        f"[SynthScraper V6] Working endpoints: {working_endpoints}/{len(LEARNED_SCRAPE_ENDPOINTS)} | "
        f"Playable verified: {len(verified_channels)}/{len(raw_candidates)} | "
        f"Saved {len(final_list)} categorized channels to {OUT_SYNTH_M3U} | Errors: {err_summary}"
    )
if __name__ == "__main__":
    main()
