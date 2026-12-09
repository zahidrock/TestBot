"""
Autonomous IPTV Source & Bot Discovery Engine (V6 — ETag Body Cache + Bounded Reliability + End-to-End Segment Verification)
- Discovers IPTV repositories, playlist bots, and upstream M3U/M3U8/MPD sources across GitHub, GitLab, Codeberg
- Caches both HTTP ETag and response body so 304 Not Modified responses restore full prior payloads
- Tracks per-source reliability strictly from endpoints tested in the current run (active_hits <= total_checks)
- Verifies streams end-to-end:
  * M3U/M3U8 playlist feeds: validates at least one actual playable stream down to its binary Media Segment
  * HLS Master -> Variant Media Playlist -> Media Segment binary chunk verification
  * DASH MPD Manifest -> Initialization / Media Segment binary chunk verification
- Saves consolidated discovery output to `discovered_sources.json` and learning metrics to `source_learning_stats.json`
"""
import copy
import hashlib
import json
import os
import random
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ENABLE_GITHUB_API = os.getenv("ENABLE_GITHUB_API", "1").strip().lower() in ("1", "true", "yes")

OUT_DISCOVERED_JSON = Path("discovered_sources.json")
ETAG_CACHE_JSON = Path("github_etag_cache.json")
SOURCE_STATS_JSON = Path("source_learning_stats.json")
SLOT_STATE_JSON = Path("discovery_slot_state.json")
TOTAL_SLOTS = 6

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

GH_HEADERS = {
    "User-Agent": UA,
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2026-03-10",
}
if GITHUB_TOKEN:
    GH_HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"

DISCOVERY_QUERIES = [
    "iptv m3u bangladesh",
    "bdix iptv m3u8",
    "bangla tv playlist m3u",
    "kolkata bangla iptv m3u",
    "iptv-org bangladesh",
    "live tv m3u8 playlist",
    "somoy tv jamuna tv m3u",
    "indian tv channels m3u8",
    "sports cricket live m3u8",
    "iptv playlist auto update",
    "m3u8 aggregator github",
    "free iptv m3u playlist",
]

PLAYLIST_FILENAMES = (
    "playlist.m3u",
    "playlist.m3u8",
    "playlist_clean.m3u",
    "index.m3u",
    "index.m3u8",
    "tv.m3u",
    "bd.m3u",
    "bangla.m3u",
    "bangladesh.m3u",
    "in.m3u",
    "india.m3u",
    "live.m3u",
)

URL_RE = re.compile(
    r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~:/?#\[\]@!$&'()*+,;=-]*)?"
)

EXCLUDED_DOMAINS = (
    "example.com",
    "localhost",
    "127.0.0.1",
    "w3.org",
    "schema.org",
    "epgshare.online",
    "xmltv",
)


def log(msg: str) -> None:
    print(msg, flush=True)


def load_json_file(path: Path, fallback: Any) -> Any:
    if not path.exists():
        return fallback
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return fallback


def save_json_file(path: Path, payload: Any) -> None:
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    tmp_path.replace(path)


def get_current_slot_idx() -> int:
    st = load_json_file(SLOT_STATE_JSON, {})
    if not isinstance(st, dict):
        return 0
    try:
        if st.get("next_slot") is not None:
            return int(st["next_slot"]) % TOTAL_SLOTS
        if st.get("last_ran_slot") is not None:
            return (int(st["last_ran_slot"]) + 1) % TOTAL_SLOTS
    except Exception:
        pass
    return 0


def advance_and_save_slot_state(current_slot_idx: int) -> None:
    next_slot = (int(current_slot_idx) + 1) % TOTAL_SLOTS
    payload = {
        "last_ran_slot": int(current_slot_idx),
        "next_slot": int(next_slot),
        "total_slots": TOTAL_SLOTS,
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
    }
    save_json_file(SLOT_STATE_JSON, payload)
    log(
        f"[SlotState] Completed discovery slot {int(current_slot_idx) + 1}/{TOTAL_SLOTS}; "
        f"next run will use slot {next_slot + 1}/{TOTAL_SLOTS}."
    )


def slot_window(items: List[Any], slot_idx: int, slots: int = TOTAL_SLOTS, window_size: int = 3) -> List[Any]:
    if not items:
        return []
    total = len(items)
    if total <= window_size:
        return list(items)
    start = (slot_idx * max(1, total // slots)) % total
    return [items[(start + i) % total] for i in range(window_size)]


class GitHubAPIClient:
    """
    GitHub API client with persistent ETag + Response Body caching.
    On HTTP 304 Not Modified, restores and returns a deepcopy of the cached body
    so unchanged repositories and search payloads remain available.
    """

    def __init__(
        self,
        headers: Optional[Dict[str, str]] = None,
        cache_path: Path = ETAG_CACHE_JSON,
        ttl_seconds: int = 86400,
        max_entries: int = 600,
    ) -> None:
        self.headers: Dict[str, str] = dict(headers or GH_HEADERS)
        self.cache_path: Path = Path(cache_path)
        self.ttl_seconds: int = ttl_seconds
        self.max_entries: int = max_entries
        self.pause_until: float = 0.0
        self.etag_cache: Dict[str, Dict[str, Any]] = self._load_cache()

    def _make_cache_key(self, url: str, params: Optional[Dict[str, Any]] = None) -> str:
        raw = json.dumps({"url": url, "params": params or {}}, sort_keys=True)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def _load_cache(self) -> Dict[str, Dict[str, Any]]:
        raw = load_json_file(self.cache_path, {})
        if not isinstance(raw, dict):
            return {}
        cleaned: Dict[str, Dict[str, Any]] = {}
        for k, v in raw.items():
            if isinstance(v, dict):
                cleaned[k] = v
            elif isinstance(v, str):
                cleaned[k] = {"etag": v, "body": None, "updated_at": 0.0}
        return cleaned

    def _prune_cache_if_needed(self) -> None:
        if len(self.etag_cache) <= self.max_entries:
            return
        ordered = sorted(
            self.etag_cache.items(),
            key=lambda kv: float((kv[1] or {}).get("updated_at") or 0.0),
            reverse=True,
        )
        self.etag_cache = dict(ordered[: self.max_entries])

    def _save_cache(self) -> None:
        try:
            self._prune_cache_if_needed()
            save_json_file(self.cache_path, self.etag_cache)
        except Exception:
            pass

    def _build_full_url(self, url: str, params: Optional[Dict[str, Any]] = None) -> str:
        if not params:
            return url
        sep = "&" if "?" in url else "?"
        return f"{url}{sep}{urllib.parse.urlencode(params)}"

    def _perform_http_get(
        self, full_url: str, req_headers: Dict[str, str], timeout: int = 15
    ) -> Tuple[int, Dict[str, str], Any]:
        if time.time() < self.pause_until:
            return 429, {}, None
        try:
            time.sleep(random.uniform(0.3, 0.7))
            req = urllib.request.Request(full_url, headers=req_headers)
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                status = getattr(resp, "status", None) or resp.getcode() or 200
                resp_headers = {k: v for k, v in resp.headers.items()}
                raw_bytes = resp.read(2_000_000)
                if not raw_bytes:
                    return int(status), resp_headers, {}
                parsed = json.loads(raw_bytes.decode("utf-8", errors="ignore"))
                return int(status), resp_headers, parsed
        except urllib.error.HTTPError as e:
            resp_headers = {k: v for k, v in e.headers.items()} if e.headers else {}
            if e.code == 304:
                return 304, resp_headers, None
            if e.code in (403, 429):
                ra = int(resp_headers.get("Retry-After", 0) or 0)
                cool = min(max(ra, 25) if ra > 0 else 45, 75)
                self.pause_until = time.time() + cool
                log(f"[GitHubAPIClient Safe-Pause {e.code}] cooling down for {cool}s.")
            return int(e.code), resp_headers, None
        except Exception:
            return 0, {}, None

    def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        allow_expired_on_304: bool = True,
        timeout: int = 15,
    ) -> Any:
        cache_key = self._make_cache_key(url, params)
        cached_entry = self.etag_cache.get(cache_key) or {}
        cached_etag = cached_entry.get("etag")
        cached_body = cached_entry.get("body")
        cached_at = float(cached_entry.get("updated_at") or 0.0)

        req_headers = dict(self.headers)
        if cached_etag and cached_body is not None:
            req_headers["If-None-Match"] = cached_etag

        full_url = self._build_full_url(url, params)
        status_code, resp_headers, payload = self._perform_http_get(
            full_url, req_headers, timeout=timeout
        )

        if status_code == 304:
            if cached_body is not None:
                is_fresh = (time.time() - cached_at) <= self.ttl_seconds
                if is_fresh or allow_expired_on_304:
                    cached_entry["updated_at"] = time.time()
                    self.etag_cache[cache_key] = cached_entry
                    self._save_cache()
                    return copy.deepcopy(cached_body)
            return {}

        if status_code == 200 and payload is not None:
            new_etag = (
                resp_headers.get("ETag")
                or resp_headers.get("Etag")
                or resp_headers.get("etag")
            )
            self.etag_cache[cache_key] = {
                "etag": new_etag,
                "body": copy.deepcopy(payload),
                "updated_at": time.time(),
            }
            self._save_cache()
            return payload

        if cached_body is not None and status_code in (0, 403, 429, 500, 502, 503, 504):
            return copy.deepcopy(cached_body)

        return {}


def clean_and_resolve_url(raw_u: str, base_url: str = "") -> str:
    if not raw_u or not isinstance(raw_u, str):
        return ""
    u = raw_u.replace("\\/", "/").replace("\\u002f", "/").replace("\\u002F", "/").strip()
    u = u.rstrip(".,;'\"])}> ")
    if u.startswith(("http://", "https://")):
        return u
    if base_url and u and not u.startswith(("#", "javascript:", "data:")):
        return urllib.parse.urljoin(base_url, u)
    return ""


def _open_stream_url(target_url: str, timeout: float = 6.0, retries: int = 1):
    headers = {"User-Agent": UA, "Accept": "*/*"}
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


def _is_valid_media_chunk(chunk: bytes) -> bool:
    """Verifies downloaded bytes represent real TS, fMP4/ISOBMFF, AAC, or binary media payload."""
    if not chunk or len(chunk) < 16:
        return False
    head_str = chunk[:256].lstrip().lower()
    for bad_prefix in (b"<!doctype", b"<html", b"<?xml", b"<error", b"{"):
        if head_str.startswith(bad_prefix):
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


def _check_segment_available(seg_url: str, timeout: float = 4.0) -> bool:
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


def _extract_hls_entries(playlist_text: str, playlist_url: str) -> Tuple[List[str], List[str]]:
    variant_urls: List[str] = []
    segment_urls: List[str] = []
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
                m_uri = re.search(r'URI="([^"]+)"', ln, re.I)
                if m_uri:
                    init_u = clean_and_resolve_url(m_uri.group(1), playlist_url)
                    if init_u:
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


def _resolve_dash_template(
    template: str, rep_id: str = "", number: int = 1, time_val: int = 0, bandwidth: str = ""
) -> str:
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


def _extract_dash_probe_segments(mpd_text: str, mpd_url: str) -> List[str]:
    probe_urls: List[str] = []
    try:
        xml_clean = re.sub(r'\sxmlns(?:[:a-zA-Z0-9_-]+)?="[^"]+"', "", mpd_text, count=10)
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


def verify_stream_end_to_end(stream_url: str, timeout: float = 6.0) -> Tuple[bool, str]:
    """
    Strict End-to-End Stream Verification:
      - Direct TS: HTTP 200/206 + valid TS binary payload
      - HLS: Master Playlist -> Variant Media Playlist -> Media Segment download
      - DASH: MPD Manifest -> Initialization / Media Segment download
    Never marks a stream active on manifest tags alone without verifying a real media segment.
    """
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

    # DASH Manifest -> Media Segment
    if "<mpd" in low:
        if 'type="static"' in low or "type='static'" in low:
            return False, "dash_static_vod"
        dash_segments = _extract_dash_probe_segments(txt, stream_url)
        if not dash_segments:
            return False, "dash_no_segment_url"
        for seg_u in dash_segments[:3]:
            if _check_segment_available(seg_u, timeout=4.0):
                return True, "verified_dash_segment"
        return False, "dash_segment_unavailable"

    # HLS Master -> Media Playlist -> Media Segment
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


def extract_upstream_links_from_text(text: str, base_url: str = "") -> List[str]:
    if not text:
        return []
    found: List[str] = []
    seen = set()
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        cand = clean_and_resolve_url(s, base_url)
        if cand:
            low = cand.lower()
            if not any(dom in low for dom in EXCLUDED_DOMAINS):
                path_only = low.split("?")[0]
                if path_only.endswith((".m3u", ".m3u8", ".mpd", ".ts")) or "/live/" in low or "/hls/" in low:
                    if cand not in seen:
                        seen.add(cand)
                        found.append(cand)
    for m in URL_RE.findall(text):
        u = clean_and_resolve_url(m, base_url)
        if not u:
            continue
        low = u.lower()
        if any(dom in low for dom in EXCLUDED_DOMAINS):
            continue
        path_only = low.split("?")[0]
        if path_only.endswith((".m3u", ".m3u8", ".mpd", ".ts")) or "/live/" in low or "/hls/" in low:
            if u not in seen:
                seen.add(u)
                found.append(u)
    return found


def http_probe_url(url: str, timeout: float = 8.0, max_bytes: int = 262144) -> Tuple[bool, str]:
    """
    Probes an endpoint (either a playlist feed or a direct stream/manifest URL).
    - If it is a direct stream/manifest (HLS media/master, DASH MPD, TS), runs full end-to-end segment verification.
    - If it is an aggregated M3U channel list (#EXTINF), extracts candidate streams and verifies
      that at least one stream passes full end-to-end segment verification before marking the feed active.
    """
    if not url or not url.startswith(("http://", "https://")):
        return False, ""
    resp = _open_stream_url(url, timeout=timeout, retries=1)
    if not resp:
        return False, ""
    try:
        raw = resp.read(max_bytes)
    except Exception:
        return False, ""
    finally:
        try:
            resp.close()
        except Exception:
            pass

    if not raw:
        return False, ""

    if raw[0] == 0x47 and _is_valid_media_chunk(raw):
        return True, ""

    txt = raw.decode("utf-8", errors="ignore")
    low = txt.lower()

    # Direct DASH MPD or HLS stream/master playlist
    if "<mpd" in low or ("#extm3u" in low and "#extinf" not in low):
        ok, _reason = verify_stream_end_to_end(url, timeout=6.0)
        return ok, txt if ok else ""

    # Aggregated M3U playlist containing #EXTINF entries: verify sample streams end-to-end
    if "#extm3u" in low or "#extinf" in low:
        candidate_streams = [
            u for u in extract_upstream_links_from_text(txt, base_url=url)
            if not u.lower().split("?")[0].endswith(".m3u")
        ]
        if not candidate_streams:
            return False, ""
        sample_streams = candidate_streams[:4]
        for s_url in sample_streams:
            ok, _reason = verify_stream_end_to_end(s_url, timeout=5.5)
            if ok:
                return True, txt
        return False, ""

    return False, ""


def update_source_learning_stats(
    stats_store: Dict[str, Dict[str, Any]],
    run_endpoint_results: Iterable[Dict[str, Any]],
    default_priority: float = 0.5,
) -> Dict[str, Dict[str, Any]]:
    """
    Updates per-source reliability and priority weights using ONLY endpoints
    actually tested during the current run.
    """
    per_source_run_counts: Dict[str, Dict[str, int]] = {}

    for item in run_endpoint_results:
        if not item.get("checked", False):
            continue
        source_id = str(item.get("source_id") or "").strip()
        if not source_id:
            continue

        bucket = per_source_run_counts.setdefault(
            source_id, {"checked": 0, "active": 0}
        )
        bucket["checked"] += 1
        if bool(item.get("is_active", False)):
            bucket["active"] += 1

    now_ts = time.time()

    for source_id, counts in per_source_run_counts.items():
        run_checked = counts["checked"]
        run_active = min(run_checked, max(0, counts["active"]))

        record = stats_store.setdefault(
            source_id,
            {
                "active_hits": 0,
                "total_checks": 0,
                "reliability": default_priority,
                "priority_weight": default_priority,
                "last_updated": now_ts,
            },
        )

        prev_checks = max(0, int(record.get("total_checks", 0)))
        prev_active = min(prev_checks, max(0, int(record.get("active_hits", 0))))

        new_total_checks = prev_checks + run_checked
        new_active_hits = prev_active + run_active

        record["active_hits"] = new_active_hits
        record["total_checks"] = new_total_checks

        if new_total_checks > 0:
            raw_reliability = new_active_hits / new_total_checks
            reliability = min(1.0, max(0.0, raw_reliability))
        else:
            reliability = default_priority

        confidence = min(1.0, new_total_checks / 20.0)
        priority_weight = round(
            (confidence * reliability) + ((1.0 - confidence) * default_priority),
            6,
        )

        record["reliability"] = round(reliability, 6)
        record["priority_weight"] = priority_weight
        record["last_updated"] = now_ts

    return stats_store


def discover_github_bots(
    gh_client: GitHubAPIClient, slot_idx: int
) -> Tuple[List[Dict[str, Any]], List[Tuple[str, str]]]:
    bots: List[Dict[str, Any]] = []
    candidate_endpoints: List[Tuple[str, str]] = []

    if not ENABLE_GITHUB_API:
        log("[Zero-GH-API] GitHub API skipped in discover_sources.py.")
        return bots, candidate_endpoints

    active_queries = slot_window(DISCOVERY_QUERIES, slot_idx, slots=TOTAL_SLOTS, window_size=3)
    log(f"[Discovery-Slot {slot_idx + 1}/{TOTAL_SLOTS}] Queries: {active_queries}")

    seen_repos = set()
    for q in active_queries:
        data = gh_client.get(
            "https://api.github.com/search/repositories",
            params={"q": q, "sort": "updated", "per_page": 20, "page": 1},
        )
        if not isinstance(data, dict):
            continue
        for repo in data.get("items", [])[:10]:
            full_name = (repo.get("full_name") or "").strip()
            branch = (repo.get("default_branch") or "main").strip()
            if not full_name or full_name in seen_repos:
                continue
            seen_repos.add(full_name)
            source_id = f"github:{full_name}"
            bots.append(
                {
                    "platform": "github",
                    "repo": full_name,
                    "branch": branch,
                    "source_id": source_id,
                    "stars": int(repo.get("stargazers_count") or 0),
                }
            )
            for fname in PLAYLIST_FILENAMES[:6]:
                raw_url = f"https://raw.githubusercontent.com/{full_name}/{branch}/{fname}"
                candidate_endpoints.append((source_id, raw_url))

    return bots, candidate_endpoints


def main() -> None:
    slot_idx = get_current_slot_idx()
    gh_client = GitHubAPIClient(headers=GH_HEADERS, cache_path=ETAG_CACHE_JSON)
    stats_store = load_json_file(SOURCE_STATS_JSON, {})
    if not isinstance(stats_store, dict):
        stats_store = {}

    existing_disc = load_json_file(OUT_DISCOVERED_JSON, {})
    if not isinstance(existing_disc, dict):
        existing_disc = {}

    bots, fresh_candidates = discover_github_bots(gh_client, slot_idx)

    prev_upstreams: List[str] = [
        u for u in existing_disc.get("all_upstream_sources", []) if isinstance(u, str)
    ]
    prev_bot_playlists: List[str] = [
        u for u in existing_disc.get("all_bot_playlists", []) if isinstance(u, str)
    ]

    recheck_pool: List[Tuple[str, str]] = []
    for u in slot_window(prev_bot_playlists + prev_upstreams, slot_idx, slots=TOTAL_SLOTS, window_size=40):
        m = re.match(r"https?://raw\.githubusercontent\.com/([^/]+/[^/]+)/", u)
        src_id = f"github:{m.group(1)}" if m else f"upstream:{urllib.parse.urlparse(u).netloc}"
        recheck_pool.append((src_id, u))

    seen_urls = set()
    to_check: List[Tuple[str, str]] = []
    for src_id, ep_url in fresh_candidates + recheck_pool:
        if ep_url not in seen_urls:
            seen_urls.add(ep_url)
            to_check.append((src_id, ep_url))

    run_endpoint_results: List[Dict[str, Any]] = []
    active_bot_playlists: List[str] = []
    discovered_upstreams: List[str] = []

    with ThreadPoolExecutor(max_workers=20) as pool:
        future_map = {
            pool.submit(http_probe_url, ep_url): (src_id, ep_url)
            for src_id, ep_url in to_check
        }
        for fut in as_completed(future_map):
            src_id, ep_url = future_map[fut]
            is_active, body_txt = fut.result()
            run_endpoint_results.append(
                {
                    "source_id": src_id,
                    "endpoint": ep_url,
                    "checked": True,
                    "is_active": bool(is_active),
                }
            )
            if is_active:
                active_bot_playlists.append(ep_url)
                discovered_upstreams.extend(extract_upstream_links_from_text(body_txt, base_url=ep_url))

    stats_store = update_source_learning_stats(stats_store, run_endpoint_results)
    save_json_file(SOURCE_STATS_JSON, stats_store)

    merged_bots_map: Dict[str, Dict[str, Any]] = {}
    for b in existing_disc.get("bots", []):
        if isinstance(b, dict) and b.get("repo"):
            merged_bots_map[b["repo"].lower()] = b
    for b in bots:
        key = b["repo"].lower()
        src_stats = stats_store.get(b["source_id"], {})
        b["reliability"] = src_stats.get("reliability", 0.5)
        b["priority_weight"] = src_stats.get("priority_weight", 0.5)
        merged_bots_map[key] = b

    sorted_bots = sorted(
        merged_bots_map.values(),
        key=lambda item: float(item.get("priority_weight") or 0.5),
        reverse=True,
    )

    merged_bot_playlists = list(dict.fromkeys(active_bot_playlists + prev_bot_playlists))[:2500]
    merged_upstreams = list(dict.fromkeys(discovered_upstreams + prev_upstreams))[:5000]

    discovered_payload = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "slot": f"{slot_idx + 1}/{TOTAL_SLOTS}",
        "checked_this_run": len(run_endpoint_results),
        "active_this_run": len(active_bot_playlists),
        "bots_count": len(sorted_bots),
        "bots": sorted_bots,
        "all_bot_playlists": merged_bot_playlists,
        "all_upstream_sources": merged_upstreams,
    }
    save_json_file(OUT_DISCOVERED_JSON, discovered_payload)
    advance_and_save_slot_state(slot_idx)

    log(
        f"[Discovery V6] Done! Checked: {len(run_endpoint_results)} | "
        f"Active this run: {len(active_bot_playlists)} | "
        f"Total DB playlists: {len(merged_bot_playlists)} | "
        f"Tracked sources: {len(stats_store)}"
    )


if __name__ == "__main__":
    main()
