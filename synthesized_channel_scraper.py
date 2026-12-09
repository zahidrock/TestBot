"""
Autonomous Synthesized Channel Scraper (V7 — Multi-Format Discovery + Strict End-to-End Segment Verification)
- Multi-format extraction: M3U8, TS, MPD, JSON/API fields, Base64/Escaped JS, Nested M3U8, M3U #EXTINF
- Auto Categorization & Language/Region detection
- Strict Verification: Direct TS binary check | HLS Master -> Media Playlist -> Segment check | DASH MPD -> Segment check
"""
import base64
import json
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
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
  "https://webtv.nettv.com.np/",
  "https://webtv.nettv.com.np",
  "https://ott-resources.geniustv.geniussystems.com.np/nimble/wmsauthsign",
  "https://ott-livetv-resources.geniustv.geniussystems.com.np/subscriber/livetv/v1/namespaces/",
  "https://api.telegram.org/bot",
  "https://roscoche.com/",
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

def _open_stream_url(target_url, timeout=6.0, retries=1):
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

def _is_valid_media_chunk(chunk):
    if not chunk or len(chunk) < 16:
        return False
    head_str = chunk[:256].lstrip().lower()
    if head_str.startswith((b"<!doctype", b"<html", b"<?xml", b"<error", b"{")):
        return False
    if chunk[0] == 0x47:
        return True
    if len(chunk) >= 8 and chunk[4:8] in (b"ftyp", b"styp", b"sidx", b"moof", b"moov", b"mdat"):
        return True
    if chunk[0] == 0xFF and (chunk[1] & 0xF0) == 0xF0:
        return True
    if chunk[:3] == b"ID3":
        return True
    non_ascii = sum(1 for b in chunk[:512] if b >= 0x80 or b < 0x09)
    return non_ascii >= 8

def _check_segment_available(seg_url, timeout=4.0):
    if not seg_url or not seg_url.startswith(("http://", "https://")):
        return False
    resp = _open_stream_url(seg_url, timeout=timeout, retries=1)
    if not resp:
        return False
    try:
        chunk = resp.read(4096)
        return _is_valid_media_chunk(chunk)
    except Exception:
        return False
    finally:
        try:
            resp.close()
        except Exception:
            pass

def _extract_hls_entries(playlist_text, playlist_url):
    variant_urls = []
    segment_urls = []
    lines = [ln.strip() for ln in playlist_text.splitlines() if ln.strip()]
    expect_variant = False
    expect_segment = False
    for ln in lines:
        if ln.startswith("#"):
            up = ln.upper()
            if up.startswith("#EXT-X-STREAM-INF"):
                expect_variant = True
                expect_segment = False
            elif up.startswith("#EXTINF"):
                expect_segment = True
                expect_variant = False
            elif up.startswith("#EXT-X-MAP:"):
                m_uri = re.search(r"URI=\"([^\"]+)\"", ln, re.I)
                if m_uri:
                    init_u = clean_and_resolve_url(m_uri.group(1), playlist_url)
                    if init_u and init_u not in segment_urls:
                        segment_urls.append(init_u)
            continue
        resolved = clean_and_resolve_url(ln, playlist_url)
        if not resolved:
            expect_variant = False
            expect_segment = False
            continue
        path_low = resolved.lower().split("?")[0]
        if expect_variant or path_low.endswith(".m3u8"):
            if resolved not in variant_urls:
                variant_urls.append(resolved)
        elif expect_segment or not path_low.endswith(".m3u"):
            if resolved not in segment_urls:
                segment_urls.append(resolved)
        expect_variant = False
        expect_segment = False
    return variant_urls, segment_urls

def _resolve_dash_template(template, rep_id="", number=1, time_val=0, bandwidth=""):
    out = template.replace("$RepresentationID$", rep_id)
    out = out.replace("$Bandwidth$", str(bandwidth or "1000000"))
    def _fmt_sub(match):
        var_name = match.group(1)
        width = int(match.group(2) or 1)
        val = number if var_name == "Number" else time_val
        return f"{val:0{width}d}"
    out = re.sub(r"\$(Number|Time)(?:%0(\d+)d)?\$", _fmt_sub, out)
    out = out.replace("$$", "$")
    return out

def _extract_dash_probe_segments(mpd_text, mpd_url):
    probe_urls = []
    try:
        xml_clean = re.sub(r"\sxmlns(?:[:a-zA-Z0-9_-]+)?=\"[^\"]+\"", "", mpd_text, count=10)
        root = ET.fromstring(xml_clean)
    except Exception:
        return probe_urls
    mpd_base = mpd_url
    top_base_el = root.find("BaseURL")
    if top_base_el is not None and (top_base_el.text or "").strip():
        mpd_base = clean_and_resolve_url(top_base_el.text.strip(), mpd_url) or mpd_url
    for period in root.findall(".//Period"):
        p_base = mpd_base
        p_base_el = period.find("BaseURL")
        if p_base_el is not None and (p_base_el.text or "").strip():
            p_base = clean_and_resolve_url(p_base_el.text.strip(), p_base) or p_base
        for aset in period.findall(".//AdaptationSet"):
            a_base = p_base
            a_base_el = aset.find("BaseURL")
            if a_base_el is not None and (a_base_el.text or "").strip():
                a_base = clean_and_resolve_url(a_base_el.text.strip(), a_base) or a_base
            aset_tmpl = aset.find("SegmentTemplate")
            aset_slist = aset.find("SegmentList")
            for rep in aset.findall(".//Representation"):
                rep_id = (rep.attrib.get("id") or "1").strip()
                bw = (rep.attrib.get("bandwidth") or "1000000").strip()
                r_base = a_base
                r_base_el = rep.find("BaseURL")
                if r_base_el is not None and (r_base_el.text or "").strip():
                    cand_r_base = clean_and_resolve_url(r_base_el.text.strip(), a_base)
                    if cand_r_base:
                        r_base = cand_r_base
                        if any(r_base.lower().split("?")[0].endswith(ext) for ext in (".mp4", ".m4s", ".webm", ".ts")):
                            if r_base not in probe_urls:
                                probe_urls.append(r_base)
                tmpl = rep.find("SegmentTemplate")
                if tmpl is None:
                    tmpl = aset_tmpl
                if tmpl is not None:
                    start_num = int(tmpl.attrib.get("startNumber") or 1)
                    first_time = 0
                    s_node = tmpl.find(".//SegmentTimeline/S")
                    if s_node is not None and s_node.attrib.get("t"):
                        first_time = int(s_node.attrib["t"])
                    init_attr = (tmpl.attrib.get("initialization") or "").strip()
                    media_attr = (tmpl.attrib.get("media") or "").strip()
                    if init_attr:
                        init_rel = _resolve_dash_template(init_attr, rep_id=rep_id, number=start_num, time_val=first_time, bandwidth=bw)
                        u_init = clean_and_resolve_url(init_rel, r_base)
                        if u_init and u_init not in probe_urls:
                            probe_urls.append(u_init)
                    if media_attr:
                        media_rel = _resolve_dash_template(media_attr, rep_id=rep_id, number=start_num, time_val=first_time, bandwidth=bw)
                        u_media = clean_and_resolve_url(media_rel, r_base)
                        if u_media and u_media not in probe_urls:
                            probe_urls.append(u_media)
                slist = rep.find("SegmentList")
                if slist is None:
                    slist = aset_slist
                if slist is not None:
                    init_el = slist.find("Initialization")
                    if init_el is not None and init_el.attrib.get("sourceURL"):
                        u_init = clean_and_resolve_url(init_el.attrib["sourceURL"], r_base)
                        if u_init and u_init not in probe_urls:
                            probe_urls.append(u_init)
                    for seg_el in slist.findall("SegmentURL")[:2]:
                        if seg_el.attrib.get("media"):
                            u_seg = clean_and_resolve_url(seg_el.attrib["media"], r_base)
                            if u_seg and u_seg not in probe_urls:
                                probe_urls.append(u_seg)
                if len(probe_urls) >= 4:
                    return probe_urls[:4]
    return probe_urls[:4]

def verify_stream_3step(stream_url, timeout=6.0):
    if not stream_url or not stream_url.startswith(("http://", "https://")):
        return False, "invalid_url"
    resp = _open_stream_url(stream_url, timeout=timeout, retries=1)
    if not resp:
        return False, "http_unreachable"
    try:
        sample = resp.read(131072)
    except Exception:
        return False, "read_error"
    finally:
        try:
            resp.close()
        except Exception:
            pass
    if not sample:
        return False, "empty_response"
    if sample[0] == 0x47 and _is_valid_media_chunk(sample):
        return True, "verified_direct_ts"
    txt = sample.decode("utf-8", errors="ignore")
    low = txt.lower()
    if any(k in low for k in ("sample-aes", "widevine", "playready", "cenc:default_kid")):
        return False, "drm_protected"
    if "<mpd" in low:
        if "type=\"static\"" in low or "type='static'" in low:
            return False, "dash_static_vod"
        dash_segments = _extract_dash_probe_segments(txt, stream_url)
        if not dash_segments:
            return False, "dash_no_segment_url"
        for seg_u in dash_segments[:3]:
            if _check_segment_available(seg_u, timeout=4.0):
                return True, "verified_dash_segment"
        return False, "dash_segment_unavailable"
    if "#extm3u" in low:
        if "#ext-x-endlist" in low:
            return False, "hls_vod_endlist"
        variant_urls, seg_urls = _extract_hls_entries(txt, stream_url)
        if variant_urls and not seg_urls:
            last_variant_err = "hls_variant_unreachable"
            for var_u in variant_urls[:2]:
                v_resp = _open_stream_url(var_u, timeout=timeout, retries=1)
                if not v_resp:
                    continue
                try:
                    v_sample = v_resp.read(131072)
                except Exception:
                    last_variant_err = "hls_variant_read_error"
                    continue
                finally:
                    try:
                        v_resp.close()
                    except Exception:
                        pass
                v_txt = v_sample.decode("utf-8", errors="ignore")
                v_low = v_txt.lower()
                if "#extm3u" not in v_low:
                    last_variant_err = "hls_variant_not_m3u8"
                    continue
                if "#ext-x-endlist" in v_low:
                    last_variant_err = "hls_variant_vod"
                    continue
                if any(k in v_low for k in ("sample-aes", "widevine", "playready")):
                    last_variant_err = "hls_variant_drm"
                    continue
                _, v_segs = _extract_hls_entries(v_txt, var_u)
                if not v_segs:
                    last_variant_err = "hls_media_playlist_no_segments"
                    continue
                for s_u in v_segs[:2]:
                    if _check_segment_available(s_u, timeout=4.0):
                        return True, "verified_hls_master_to_segment"
                last_variant_err = "hls_variant_segment_unavailable"
            return False, last_variant_err
        if seg_urls:
            for s_u in seg_urls[:2]:
                if _check_segment_available(s_u, timeout=4.0):
                    return True, "verified_hls_media_segment"
            return False, "hls_segment_unavailable"
        return False, "hls_no_playable_segments"
    return False, "not_valid_stream"

def is_stream_playable_hls(stream_url, timeout=6.0):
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
    log(f"[SynthScraper V7] Collecting channels from {len(LEARNED_SCRAPE_ENDPOINTS)} learned endpoints...")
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
        f"[SynthScraper V7] Working endpoints: {working_endpoints}/{len(LEARNED_SCRAPE_ENDPOINTS)} | "
        f"Playable verified: {len(verified_channels)}/{len(raw_candidates)} | "
        f"Saved {len(final_list)} categorized channels to {OUT_SYNTH_M3U} | Errors: {err_summary}"
    )
if __name__ == "__main__":
    main()
