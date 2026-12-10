"""
Autonomous IPTV Auto-Update, Health Separation & Safe Recovery Engine (V3.0)
- Loads discovered sources & RR queue endpoints, parses M3U feeds, and probes streams end-to-end.
- Performs protocol-aware GET verification (HLS manifest + media segment, DASH MPD + segment,
  MPEG-TS 0x47 sync signature) while rejecting HTML/login/error pages, empty payloads, and DRM.
- Enforces Network Failure Guard, HTTP 429 Guard, and Host-wide Failure Guard so temporary
  blocks or outages never wipe out valid channels.
- Keeps Source Health strictly separate from Channel Category filtering via four independent metrics:
    1. feed_ok: whether fetching/parsing the feed succeeded
    2. extracted_urls: count of stream URLs found/extracted
    3. playable_streams: count of verified alive/playable streams
    4. allowed_category_matches: count of playable streams in allowed categories
- Protects output playlists with pre-prune snapshots, MIN_KEEP_RATIO (0.85) validation,
  atomic writes, and independent last-good backup promotion.
"""
import json
import os
import re
import shutil
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Set, Tuple

# ----------------------------- Configuration -----------------------------

DISCOVERED_SOURCES_JSON = Path(os.getenv("DISCOVERED_SOURCES_JSON", "discovered_sources.json"))
SOURCE_HEALTH_JSON = Path(os.getenv("SOURCE_HEALTH_JSON", "source_health.json"))
SLEEPING_SOURCES_JSON = Path(os.getenv("SLEEPING_SOURCES_JSON", "sleeping_sources.json"))

OUTPUT_M3U = Path(os.getenv("AUTO_UPDATE_OUTPUT_M3U", "playlist.m3u"))
MASTER_M3U = Path(os.getenv("AUTO_UPDATE_MASTER_M3U", "playlist_all.m3u"))
BACKUP_M3U = Path(os.getenv("AUTO_UPDATE_BACKUP_M3U", "playlist.last_good.m3u"))
MASTER_BACKUP_M3U = Path(os.getenv("AUTO_UPDATE_MASTER_BACKUP_M3U", "playlist_all.last_good.m3u"))
SNAPSHOT_DIR = Path(os.getenv("AUTO_UPDATE_SNAPSHOT_DIR", ".pruner_snapshots"))
MAX_SNAPSHOTS = max(3, min(30, int(os.getenv("AUTO_UPDATE_MAX_SNAPSHOTS", "10"))))

DEFAULT_ALLOWED_GROUPS: Tuple[str, ...] = (
    "bangladesh",
    "bangla",
    "kolkata",
    "west bengal",
    "india",
    "sports",
    "news",
    "entertainment",
    "kids",
    "music",
)

MAX_FEEDS_PER_RUN = max(1, min(200, int(os.getenv("AUTO_UPDATE_MAX_FEEDS", "60"))))
MAX_STREAM_PROBES = max(0, min(1000, int(os.getenv("AUTO_UPDATE_MAX_PROBES", "300"))))
MAX_WORKERS = max(4, min(24, int(os.getenv("AUTO_UPDATE_WORKERS", "12"))))
HTTP_TIMEOUT = max(3.0, min(20.0, float(os.getenv("AUTO_UPDATE_TIMEOUT", "7.0"))))
MAX_SAMPLE_BYTES = max(16384, min(524288, int(os.getenv("AUTO_UPDATE_SAMPLE_BYTES", "131072"))))

MAX_FAIL_STRIKES = max(1, min(15, int(os.getenv("SOURCE_MAX_FAIL_STRIKES", "3"))))
DEFAULT_SLEEP_SECONDS = max(60, int(os.getenv("SOURCE_SLEEP_SECONDS", "3600")))
VERIFY_STREAMS = os.getenv("AUTO_UPDATE_VERIFY_STREAMS", "1").lower() in ("1", "true", "yes")

# Playlist retention & runtime protection guards
MIN_KEEP_RATIO = max(0.10, min(1.00, float(os.getenv("MIN_KEEP_RATIO", "0.85"))))
MIN_VALID_STREAMS = max(1, int(os.getenv("AUTO_UPDATE_MIN_VALID_STREAMS", "5")))
NETWORK_FAIL_ABORT_RATIO = max(0.20, min(0.95, float(os.getenv("AUTO_UPDATE_NET_FAIL_ABORT_RATIO", "0.45"))))
HTTP_429_PAUSE_SECONDS = max(5.0, min(120.0, float(os.getenv("AUTO_UPDATE_429_PAUSE_SECONDS", "20.0"))))
HOST_FAIL_THRESHOLD = max(2, min(20, int(os.getenv("AUTO_UPDATE_HOST_FAIL_THRESHOLD", "4"))))

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

_HTML_LOGIN_SIGNATURES = (
    "<!doctype html",
    "<html",
    "<head",
    "<body",
    "<form",
    "<input",
    'name="password"',
    "name='password'",
    'type="password"',
    "type='password'",
    "sign in",
    "log in",
    "login",
    "unauthorized",
    "access denied",
    "forbidden",
    "token expired",
    "stream expired",
    "session expired",
)

_DRM_SIGNATURES = (
    "sample-aes",
    "widevine",
    "playready",
    "cenc:default_kid",
)


# ----------------------------- Guard State -------------------------------

class RuntimeGuardState:
    """Thread-safe guard against HTTP 429 rate limits, host-wide outages, and global network drops."""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.host_pause_until: Dict[str, float] = {}
        self.host_consecutive_net_fails: Dict[str, int] = defaultdict(int)
        self.host_protected: Set[str] = set()
        self.global_429_count: int = 0
        self.total_checked: int = 0
        self.network_errors: int = 0

    def is_host_guarded(self, host: str) -> bool:
        if not host:
            return False
        with self.lock:
            if time.time() < self.host_pause_until.get(host, 0.0):
                return True
            return host in self.host_protected

    def record_outcome(self, host: str, status: int, alive: bool, reason: str) -> None:
        with self.lock:
            self.total_checked += 1
            if status == 429:
                self.global_429_count += 1
                if host:
                    self.host_pause_until[host] = time.time() + HTTP_429_PAUSE_SECONDS
                    self.host_protected.add(host)
                return

            if status == 0 or reason == "network_error":
                self.network_errors += 1
                if host:
                    self.host_consecutive_net_fails[host] += 1
                    if self.host_consecutive_net_fails[host] >= HOST_FAIL_THRESHOLD:
                        self.host_protected.add(host)
                return

            if alive and host:
                self.host_consecutive_net_fails[host] = 0

    def network_failure_ratio(self) -> float:
        with self.lock:
            if self.total_checked <= 0:
                return 0.0
            return self.network_errors / float(self.total_checked)


# ----------------------------- Utilities ---------------------------------

def log(msg: str) -> None:
    print(msg, flush=True)


def load_json_dict(path: Path) -> Dict[str, Any]:
    try:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception as exc:
        log(f"[AutoUpdate] Failed to read {path}: {exc}")
    return {}


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(content, encoding="utf-8")
    os.replace(tmp_path, path)


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    atomic_write_text(path, json.dumps(payload, ensure_ascii=False, indent=2))


def atomic_copy_file(src: Path, dst: Path) -> None:
    if not src.exists():
        raise FileNotFoundError(f"Source file missing for atomic copy: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = dst.with_name(f".{dst.name}.tmp.{os.getpid()}")
    shutil.copy2(src, tmp_path)
    os.replace(tmp_path, dst)


def normalize_group_name(group: Any) -> str:
    return str(group or "").strip().lower()


def parse_allowed_groups(allowed_groups: Optional[Iterable[str]] = None) -> Set[str]:
    if allowed_groups is not None:
        raw_items = list(allowed_groups)
    else:
        env_val = os.getenv("ALLOWED_GROUPS", "").strip()
        if env_val:
            raw_items = [part.strip() for part in env_val.split(",")]
        else:
            raw_items = list(DEFAULT_ALLOWED_GROUPS)
    return {normalize_group_name(item) for item in raw_items if normalize_group_name(item)}


def resolve_url(raw_url: str, base_url: str = "") -> str:
    if not raw_url or not isinstance(raw_url, str):
        return ""
    cleaned = (
        raw_url.replace("\\/", "/")
        .replace("\\u002f", "/")
        .replace("\\u002F", "/")
        .strip()
        .strip("\"'")
    )
    if not cleaned or cleaned.startswith(("#", "javascript:", "data:", "mailto:")):
        return ""
    if cleaned.startswith(("http://", "https://")):
        return cleaned
    if base_url:
        return urllib.parse.urljoin(base_url, cleaned)
    return ""


# ------------------------ HTTP & Stream Verification ---------------------

def http_get_bytes(
    url: str,
    max_bytes: int = MAX_SAMPLE_BYTES,
    timeout: float = HTTP_TIMEOUT,
    referer: Optional[str] = None,
) -> Tuple[int, Dict[str, str], bytes, str]:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "*/*",
        "Connection": "close",
    }
    if referer:
        headers["Referer"] = referer

    try:
        req = urllib.request.Request(url, headers=headers, method="GET")
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            status = int(getattr(resp, "status", 200) or 200)
            final_url = resp.geturl() or url
            resp_headers = {
                str(k).lower(): str(v)
                for k, v in (resp.headers.items() if resp.headers else [])
            }
            data = resp.read(max_bytes) if max_bytes > 0 else resp.read()
            return status, resp_headers, data or b"", final_url
    except urllib.error.HTTPError as exc:
        err_headers = {
            str(k).lower(): str(v)
            for k, v in (exc.headers.items() if exc.headers else [])
        }
        err_body = b""
        try:
            err_body = exc.read(4096) or b""
        except Exception:
            err_body = b""
        return int(exc.code), err_headers, err_body, exc.geturl() or url
    except Exception:
        return 0, {}, b"", url


def is_mpeg_ts_bytes(data: bytes) -> bool:
    if not data:
        return False
    if len(data) >= 188 * 2:
        for offset in range(min(len(data) - 188, 512)):
            if data[offset] == 0x47 and data[offset + 188] == 0x47:
                return True
    if data[0] == 0x47 and len(data) >= 16:
        return True
    return False


def is_media_segment_bytes(data: bytes) -> bool:
    if not data or len(data) < 16:
        return False
    if is_mpeg_ts_bytes(data):
        return True
    if len(data) >= 8 and data[4:8] in (b"ftyp", b"styp", b"sidx", b"moof", b"moov", b"mdat", b"emsg"):
        return True
    if len(data) >= 2 and data[0] == 0xFF and (data[1] & 0xF0) == 0xF0:
        return True
    if data[:3] == b"ID3":
        return True
    if data[:4] in (b"OggS", b"\x1a\x45\xdf\xa3"):
        return True

    head_txt = data[:512].lstrip().decode("utf-8", errors="ignore").lower()
    if any(sig in head_txt for sig in _HTML_LOGIN_SIGNATURES):
        return False
    if head_txt.startswith(("<?xml", "{", "error", "not found", "404", "403", "expired")):
        return False

    non_ascii = sum(1 for b in data[:512] if b >= 0x80 or b < 0x09)
    return non_ascii >= 8


def looks_like_html_or_login(text: str, headers: Optional[Dict[str, str]] = None) -> bool:
    ctype = (headers or {}).get("content-type", "").lower()
    low = (text or "").lstrip().lower()

    if "text/html" in ctype or "application/xhtml+xml" in ctype:
        return True
    if low.startswith(("<!doctype html", "<html", "<head", "<body", "<script")):
        return True
    if "<form" in low and ("login" in low or "password" in low or "sign in" in low):
        return True
    if any(
        marker in low[:2048]
        for marker in (
            "<title>login",
            "<title>sign in",
            "please log in",
            "please login",
            "invalid token",
            "token expired",
            "stream expired",
            "channel offline",
            "stream offline",
        )
    ):
        return True
    return False


def parse_hls_manifest(manifest_text: str, manifest_url: str) -> Tuple[List[str], List[str]]:
    variants: List[str] = []
    segments: List[str] = []
    expect_variant = False
    expect_segment = False

    for raw_line in (manifest_text or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            upper = line.upper()
            if upper.startswith("#EXT-X-STREAM-INF"):
                expect_variant = True
                expect_segment = False
            elif upper.startswith("#EXTINF"):
                expect_segment = True
                expect_variant = False
            elif upper.startswith("#EXT-X-MAP:"):
                m = re.search(r'URI=(?:"([^"]+)"|\'([^\']+)\'|([^\s,]+))', line, re.I)
                if m:
                    uri_raw = m.group(1) or m.group(2) or m.group(3) or ""
                    resolved = resolve_url(uri_raw, manifest_url)
                    if resolved and resolved not in segments:
                        segments.append(resolved)
            continue

        resolved = resolve_url(line, manifest_url)
        if not resolved:
            expect_variant = False
            expect_segment = False
            continue

        path_only = urllib.parse.urlparse(resolved).path.lower()
        if expect_variant or path_only.endswith(".m3u8"):
            if resolved not in variants:
                variants.append(resolved)
        else:
            if resolved not in segments:
                segments.append(resolved)

        expect_variant = False
        expect_segment = False

    return variants, segments


def verify_hls_segment_url(seg_url: str, referer: str, timeout: float = 5.0) -> bool:
    status, headers, payload, _ = http_get_bytes(
        seg_url,
        max_bytes=16384,
        timeout=timeout,
        referer=referer,
    )
    if status not in (200, 206) or not payload:
        return False
    if looks_like_html_or_login(payload.decode("utf-8", errors="ignore"), headers):
        return False
    return is_media_segment_bytes(payload)


def verify_hls_manifest(
    manifest_text: str,
    manifest_url: str,
    timeout: float = 6.0,
    depth: int = 0,
) -> Tuple[bool, str]:
    low = (manifest_text or "").lower()
    if "#extm3u" not in low:
        return False, "invalid_hls_manifest"
    if any(drm in low for drm in _DRM_SIGNATURES):
        return False, "drm_protected"
    if "#ext-x-endlist" in low and "#ext-x-media-sequence" not in low:
        return False, "hls_vod_endlist"

    variants, segments = parse_hls_manifest(manifest_text, manifest_url)
    if not variants and not segments:
        return False, "hls_empty_manifest"

    for seg_url in segments[:3]:
        if verify_hls_segment_url(seg_url, referer=manifest_url, timeout=min(timeout, 5.0)):
            return True, "verified_hls_segment"

    if depth < 2:
        for var_url in variants[:3]:
            v_status, v_headers, v_bytes, v_final = http_get_bytes(
                var_url,
                max_bytes=MAX_SAMPLE_BYTES,
                timeout=timeout,
                referer=manifest_url,
            )
            if v_status not in (200, 206) or not v_bytes:
                continue
            v_text = v_bytes.decode("utf-8", errors="ignore")
            if looks_like_html_or_login(v_text, v_headers):
                continue
            if "#extm3u" not in v_text.lower():
                if is_media_segment_bytes(v_bytes):
                    return True, "verified_hls_variant_media"
                continue
            ok, reason = verify_hls_manifest(v_text, v_final or var_url, timeout=timeout, depth=depth + 1)
            if ok:
                return True, f"verified_hls_variant:{reason}"

    return False, "hls_no_playable_segment"


def extract_dash_sample_segments(mpd_text: str, mpd_url: str) -> List[str]:
    urls: List[str] = []
    try:
        sanitized = re.sub(r'\sxmlns(?:[:\w-]+)?="[^"]+"', "", mpd_text, count=12)
        root = ET.fromstring(sanitized)
    except Exception:
        return urls

    root_base = mpd_url
    root_base_el = root.find("BaseURL")
    if root_base_el is not None and (root_base_el.text or "").strip():
        root_base = resolve_url(root_base_el.text.strip(), root_base) or root_base

    for period in root.findall(".//Period"):
        p_base = root_base
        p_base_el = period.find("BaseURL")
        if p_base_el is not None and (p_base_el.text or "").strip():
            p_base = resolve_url(p_base_el.text.strip(), p_base) or p_base

        for aset in period.findall(".//AdaptationSet"):
            a_base = p_base
            a_base_el = aset.find("BaseURL")
            if a_base_el is not None and (a_base_el.text or "").strip():
                a_base = resolve_url(a_base_el.text.strip(), a_base) or a_base

            aset_tmpl = aset.find("SegmentTemplate")
            for rep in aset.findall(".//Representation"):
                r_base = a_base
                r_base_el = rep.find("BaseURL")
                if r_base_el is not None and (r_base_el.text or "").strip():
                    r_base = resolve_url(r_base_el.text.strip(), r_base) or r_base

                seg_tmpl = rep.find("SegmentTemplate") or aset_tmpl
                if seg_tmpl is not None:
                    start_num = int(seg_tmpl.attrib.get("startNumber") or 1)
                    rep_id = rep.attrib.get("id", "1")
                    bw = rep.attrib.get("bandwidth", "1000000")
                    for attr in ("initialization", "media"):
                        tmpl_val = seg_tmpl.attrib.get(attr, "")
                        if tmpl_val:
                            expanded = (
                                tmpl_val.replace("$RepresentationID$", rep_id)
                                .replace("$Bandwidth$", bw)
                            )
                            expanded = re.sub(
                                r"\$Number(?:%0(\d+)d)?\$",
                                lambda m: f"{start_num:0{int(m.group(1) or 1)}d}",
                                expanded,
                            )
                            expanded = expanded.replace("$$", "$")
                            resolved = resolve_url(expanded, r_base)
                            if resolved and resolved not in urls:
                                urls.append(resolved)

                seg_list = rep.find("SegmentList") or aset.find("SegmentList")
                if seg_list is not None:
                    init_el = seg_list.find("Initialization")
                    if init_el is not None and init_el.attrib.get("sourceURL"):
                        resolved = resolve_url(init_el.attrib["sourceURL"], r_base)
                        if resolved and resolved not in urls:
                            urls.append(resolved)
                    for seg_el in seg_list.findall("SegmentURL")[:2]:
                        resolved = resolve_url(seg_el.attrib.get("media", ""), r_base)
                        if resolved and resolved not in urls:
                            urls.append(resolved)

                if len(urls) >= 4:
                    return urls[:4]

    return urls[:4]


def verify_dash_manifest(mpd_text: str, mpd_url: str, timeout: float = 6.0) -> Tuple[bool, str]:
    low = (mpd_text or "").lower()
    if "<mpd" not in low:
        return False, "invalid_dash_manifest"
    if any(drm in low for drm in _DRM_SIGNATURES):
        return False, "drm_protected"
    if 'type="static"' in low or "type='static'" in low:
        return False, "dash_static_vod"

    segments = extract_dash_sample_segments(mpd_text, mpd_url)
    for seg_url in segments[:3]:
        if verify_hls_segment_url(seg_url, referer=mpd_url, timeout=min(timeout, 5.0)):
            return True, "verified_dash_segment"

    return False, "dash_no_playable_segment"


def check_stream_playable(
    url: str,
    guard: Optional[RuntimeGuardState] = None,
    timeout: float = HTTP_TIMEOUT,
) -> Dict[str, Any]:
    """
    Performs protocol-aware stream verification via GET with runtime guard integration:
    - Returns {"alive": bool, "keep": bool, "reason": str, "status": int}
    - `keep=True` when a stream is alive OR protected by a transient network/429 guard.
    """
    cleaned = (url or "").strip()
    if not cleaned.startswith(("http://", "https://")):
        return {"alive": False, "keep": False, "reason": "invalid_url", "status": 0}

    host = urllib.parse.urlparse(cleaned).netloc.lower()
    if guard is not None and guard.is_host_guarded(host):
        return {"alive": False, "keep": True, "reason": "host_guarded_skip", "status": 429}

    status, headers, payload, final_url = http_get_bytes(
        cleaned,
        max_bytes=MAX_SAMPLE_BYTES,
        timeout=timeout,
    )

    if status == 429:
        if guard is not None:
            guard.record_outcome(host, 429, False, "http_429")
        return {"alive": False, "keep": True, "reason": "http_429_rate_limited", "status": 429}

    if status == 0:
        if guard is not None:
            guard.record_outcome(host, 0, False, "network_error")
        return {"alive": False, "keep": True, "reason": "network_error", "status": 0}

    if status not in (200, 206) or not payload:
        reason = f"http_{status}" if status not in (200, 206) else "empty_response"
        if guard is not None:
            guard.record_outcome(host, status, False, reason)
        return {"alive": False, "keep": False, "reason": reason, "status": status}

    text_sample = payload.decode("utf-8", errors="ignore")
    low_sample = text_sample.lower()

    if looks_like_html_or_login(text_sample, headers):
        if guard is not None:
            guard.record_outcome(host, status, False, "html_or_login_page")
        return {"alive": False, "keep": False, "reason": "html_or_login_page", "status": status}

    if any(drm in low_sample for drm in _DRM_SIGNATURES):
        if guard is not None:
            guard.record_outcome(host, status, False, "drm_protected")
        return {"alive": False, "keep": False, "reason": "drm_protected", "status": status}

    path_lower = urllib.parse.urlparse(final_url or cleaned).path.lower()
    ctype_lower = headers.get("content-type", "").lower()

    if "#extm3u" in low_sample or path_lower.endswith(".m3u8") or "mpegurl" in ctype_lower:
        ok, reason = verify_hls_manifest(text_sample, final_url or cleaned, timeout=timeout, depth=0)
        if guard is not None:
            guard.record_outcome(host, status, ok, reason)
        return {"alive": ok, "keep": ok, "reason": reason, "status": status}

    if "<mpd" in low_sample or path_lower.endswith(".mpd") or "dash+xml" in ctype_lower:
        ok, reason = verify_dash_manifest(text_sample, final_url or cleaned, timeout=timeout)
        if guard is not None:
            guard.record_outcome(host, status, ok, reason)
        return {"alive": ok, "keep": ok, "reason": reason, "status": status}

    if is_mpeg_ts_bytes(payload) or path_lower.endswith(".ts"):
        ok = is_mpeg_ts_bytes(payload)
        reason = "verified_mpeg_ts" if ok else "invalid_ts_signature"
        if guard is not None:
            guard.record_outcome(host, status, ok, reason)
        return {"alive": ok, "keep": ok, "reason": reason, "status": status}

    if is_media_segment_bytes(payload):
        if guard is not None:
            guard.record_outcome(host, status, True, "verified_media_stream")
        return {"alive": True, "keep": True, "reason": "verified_media_stream", "status": status}

    if guard is not None:
        guard.record_outcome(host, status, False, "unverified_payload")
    return {"alive": False, "keep": False, "reason": "unverified_payload", "status": status}


# ------------------------ M3U Parsing & Formatting -----------------------

def _extract_attr(extinf_line: str, attr_name: str) -> str:
    m = re.search(rf'{re.escape(attr_name)}=(?:"([^"]*)"|\'([^\']*)\')', extinf_line, re.I)
    if m:
        return (m.group(1) if m.group(1) is not None else m.group(2) or "").strip()
    return ""


def _extract_tvg_name_from_extinf(extinf_line: str) -> str:
    tvg_name = _extract_attr(extinf_line, "tvg-name")
    if tvg_name:
        return tvg_name
    if "," in extinf_line:
        return extinf_line.split(",", 1)[1].strip()
    return ""


def parse_m3u_feed_channels(m3u_text: str, feed_url: str, default_group: str = "General") -> List[Dict[str, Any]]:
    channels: List[Dict[str, Any]] = []
    pending_extinf: str = ""
    pending_extra_tags: List[str] = []

    for raw_line in (m3u_text or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        if line.upper().startswith("#EXTM3U"):
            continue

        if line.upper().startswith("#EXTINF"):
            pending_extinf = line
            continue

        if line.startswith("#"):
            pending_extra_tags.append(line)
            continue

        stream_url = resolve_url(line, feed_url)
        if not stream_url:
            pending_extinf = ""
            pending_extra_tags.clear()
            continue

        group_title = _extract_attr(pending_extinf, "group-title") or default_group
        channel_name = _extract_tvg_name_from_extinf(pending_extinf) or f"Channel ({urllib.parse.urlparse(stream_url).netloc})"
        extinf_line = pending_extinf or f'#EXTINF:-1 group-title="{group_title}",{channel_name}'

        channels.append({
            "name": channel_name,
            "group": group_title,
            "url": stream_url,
            "source_feed": feed_url,
            "extinf": extinf_line,
            "extra_tags": list(pending_extra_tags),
            "alive": False,
            "keep": False,
            "verify_reason": "unverified",
        })
        pending_extinf = ""
        pending_extra_tags.clear()

    return channels


def render_m3u_playlist(channels: Iterable[Dict[str, Any]], title: str = "Auto-Updated IPTV Playlist") -> str:
    lines: List[str] = [f'#EXTM3U url-tvg="" x-tvg-url="" playlist-name="{title}"']
    seen_urls: Set[str] = set()

    for ch in (channels or []):
        if not isinstance(ch, dict):
            continue
        url = str(ch.get("url") or "").strip()
        if not url or url in seen_urls:
            continue
        seen_urls.add(url)

        extinf = str(ch.get("extinf") or "").strip()
        grp = str(ch.get("group") or "General").strip()
        name = str(ch.get("name") or "Live TV").strip()
        if not extinf:
            extinf = f'#EXTINF:-1 group-title="{grp}",{name}'
        elif "group-title=" not in extinf.lower() and grp:
            if "," in extinf:
                prefix, suffix = extinf.split(",", 1)
                extinf = f'{prefix} group-title="{grp}",{suffix}'

        for tag in (ch.get("extra_tags") or []):
            if str(tag).strip():
                lines.append(str(tag).strip())
        lines.append(extinf)
        lines.append(url)

    return "\n".join(lines) + "\n"


def count_m3u_streams(m3u_text: str) -> int:
    if not m3u_text:
        return 0
    return sum(1 for ln in m3u_text.splitlines() if ln.strip().startswith(("http://", "https://")))


def validate_playlist_text(
    text: str,
    baseline_count: Optional[int] = None,
    min_keep_ratio: float = MIN_KEEP_RATIO,
    min_entries: int = MIN_VALID_STREAMS,
) -> Tuple[bool, str]:
    if not text or not isinstance(text, str):
        return False, "empty_playlist"
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines or not lines[0].upper().startswith("#EXTM3U"):
        return False, "missing_extm3u_header"

    urls = [ln for ln in lines if ln.startswith(("http://", "https://"))]
    if len(urls) < max(1, int(min_entries)):
        return False, f"too_few_streams({len(urls)}<{min_entries})"

    if baseline_count is not None and baseline_count > 0 and min_keep_ratio > 0.0:
        ratio = len(urls) / float(baseline_count)
        if ratio < float(min_keep_ratio):
            return False, f"keep_ratio_too_low({ratio:.3f}<{min_keep_ratio:.3f})"

    return True, "ok"


# ----------------------- Snapshot & Backup Lifecycle ---------------------

def rotate_snapshots(snapshot_dir: Path, stem: str, max_keep: int = MAX_SNAPSHOTS) -> None:
    if not snapshot_dir.exists():
        return
    snaps = sorted(
        snapshot_dir.glob(f"{stem}.pre_update_*.m3u"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    for old_snap in snaps[max_keep:]:
        try:
            old_snap.unlink()
        except Exception:
            pass


def take_pre_update_snapshot(
    target_m3u: Path,
    snapshot_dir: Path,
    last_good_backup: Path,
) -> Tuple[Optional[Path], int]:
    """
    Captures an isolated snapshot of the existing playlist before writing any update.
    Initializes last_good_backup only if it does not yet exist.
    Returns (snapshot_path, existing_stream_count).
    """
    if not target_m3u.exists():
        if last_good_backup.exists():
            bk_text = last_good_backup.read_text(encoding="utf-8", errors="ignore")
            return None, count_m3u_streams(bk_text)
        return None, 0

    existing_text = target_m3u.read_text(encoding="utf-8", errors="ignore")
    existing_count = count_m3u_streams(existing_text)
    ok, _ = validate_playlist_text(existing_text, min_entries=1)
    if not ok:
        if last_good_backup.exists():
            bk_text = last_good_backup.read_text(encoding="utf-8", errors="ignore")
            return None, count_m3u_streams(bk_text)
        return None, 0

    if not last_good_backup.exists():
        atomic_write_text(last_good_backup, existing_text)

    snapshot_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    snap_path = snapshot_dir / f"{target_m3u.stem}.pre_update_{stamp}.m3u"
    atomic_write_text(snap_path, existing_text)
    rotate_snapshots(snapshot_dir, target_m3u.stem, MAX_SNAPSHOTS)
    return snap_path, existing_count


def commit_validated_playlist(
    new_text: str,
    target_m3u: Path,
    last_good_backup: Path,
    baseline_count: int,
    min_keep_ratio: float = MIN_KEEP_RATIO,
    min_entries: int = MIN_VALID_STREAMS,
) -> Tuple[bool, str]:
    """
    Validates new playlist text against baseline stream count (MIN_KEEP_RATIO),
    writes target_m3u atomically, re-verifies on disk, and promotes last_good_backup.
    """
    ok, reason = validate_playlist_text(
        text=new_text,
        baseline_count=baseline_count if baseline_count > 0 else None,
        min_keep_ratio=min_keep_ratio,
        min_entries=min_entries,
    )
    if not ok:
        if not target_m3u.exists() and last_good_backup.exists():
            atomic_copy_file(last_good_backup, target_m3u)
        return False, reason

    atomic_write_text(target_m3u, new_text)
    disk_ok, disk_reason = validate_playlist_text(
        text=target_m3u.read_text(encoding="utf-8", errors="ignore"),
        baseline_count=baseline_count if baseline_count > 0 else None,
        min_keep_ratio=min_keep_ratio,
        min_entries=min_entries,
    )
    if not disk_ok:
        if last_good_backup.exists():
            atomic_copy_file(last_good_backup, target_m3u)
        return False, f"disk_recheck_failed:{disk_reason}"

    atomic_copy_file(target_m3u, last_good_backup)
    return True, "ok"


# ------------- Source Health & Category Separation Metrics --------------

def is_channel_alive(
    channel: Dict[str, Any],
    custom_alive_fn: Optional[Callable[[Dict[str, Any]], bool]] = None,
) -> bool:
    if custom_alive_fn is not None:
        return bool(custom_alive_fn(channel))
    if "alive" in channel:
        return bool(channel.get("alive"))
    if "is_alive" in channel:
        return bool(channel.get("is_alive"))
    if "playable" in channel:
        return bool(channel.get("playable"))
    status_val = str(channel.get("status") or "").strip().lower()
    return status_val in ("alive", "active", "ok", "online", "playable")


def evaluate_feed_metrics(
    feed_url: str,
    channels: Iterable[Dict[str, Any]],
    feed_fetch_ok: bool,
    extracted_urls_count: Optional[int] = None,
    allowed_groups: Optional[Iterable[str]] = None,
    custom_alive_fn: Optional[Callable[[Dict[str, Any]], bool]] = None,
) -> Dict[str, Any]:
    """
    Computes four independent metrics for a feed:
      1. feed_ok: whether fetching/parsing the feed succeeded
      2. extracted_urls: count of stream URLs found
      3. playable_streams: count of verified playable streams
      4. allowed_category_matches: count of playable streams in allowed categories
    """
    channel_items = [ch for ch in (channels or []) if isinstance(ch, dict)]
    allowed_set = parse_allowed_groups(allowed_groups)

    playable_items = [ch for ch in channel_items if is_channel_alive(ch, custom_alive_fn)]
    playable_count = len(playable_items)

    if allowed_set:
        allowed_matches = sum(
            1
            for ch in playable_items
            if normalize_group_name(ch.get("group") or ch.get("category") or ch.get("group_title")) in allowed_set
        )
    else:
        allowed_matches = playable_count

    if extracted_urls_count is not None:
        extracted_count = max(0, int(extracted_urls_count))
    else:
        extracted_count = sum(
            1
            for ch in channel_items
            if str(ch.get("url") or ch.get("stream_url") or ch.get("link") or "").strip()
        )

    # Source health depends strictly on feed fetch success and stream availability,
    # never on whether playable streams match ALLOWED_GROUPS.
    source_healthy = bool(feed_fetch_ok) and (playable_count > 0 or extracted_count > 0)

    return {
        "feed_url": (feed_url or "").strip(),
        "feed_ok": bool(feed_fetch_ok),
        "extracted_urls": extracted_count,
        "playable_streams": playable_count,
        "allowed_category_matches": allowed_matches,
        "source_healthy": source_healthy,
    }


def update_source_health(
    health_store: Dict[str, Any],
    feed_url: str,
    channels: Iterable[Dict[str, Any]],
    feed_fetch_ok: bool,
    extracted_urls_count: Optional[int] = None,
    allowed_groups: Optional[Iterable[str]] = None,
    custom_alive_fn: Optional[Callable[[Dict[str, Any]], bool]] = None,
    max_fail_strikes: int = MAX_FAIL_STRIKES,
    sleep_seconds: int = DEFAULT_SLEEP_SECONDS,
    now_ts: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Updates per-source health state using feed response, extracted stream count,
    and playable stream count without penalizing sources for channel category filtering.
    """
    if not isinstance(health_store, dict):
        health_store = {}

    sources_map = health_store.setdefault("sources", {})
    if not isinstance(sources_map, dict):
        sources_map = {}
        health_store["sources"] = sources_map

    url = (feed_url or "").strip()
    now = int(now_ts if now_ts is not None else time.time())
    metrics = evaluate_feed_metrics(
        feed_url=url,
        channels=channels,
        feed_fetch_ok=feed_fetch_ok,
        extracted_urls_count=extracted_urls_count,
        allowed_groups=allowed_groups,
        custom_alive_fn=custom_alive_fn,
    )

    if not url:
        return {"metrics": metrics, "record": {}, "sleeping": False}

    record = sources_map.setdefault(
        url,
        {
            "url": url,
            "healthy": True,
            "status": "healthy",
            "consecutive_failures": 0,
            "total_checks": 0,
            "healthy_checks": 0,
            "failed_checks": 0,
            "sleep_until": 0,
            "last_checked": 0,
            "metrics": {
                "feed_ok": False,
                "extracted_urls": 0,
                "playable_streams": 0,
                "allowed_category_matches": 0,
            },
        },
    )

    record["total_checks"] = int(record.get("total_checks", 0)) + 1
    record["last_checked"] = now
    record["metrics"] = {
        "feed_ok": metrics["feed_ok"],
        "extracted_urls": metrics["extracted_urls"],
        "playable_streams": metrics["playable_streams"],
        "allowed_category_matches": metrics["allowed_category_matches"],
    }

    if metrics["source_healthy"]:
        record["healthy_checks"] = int(record.get("healthy_checks", 0)) + 1
        record["consecutive_failures"] = 0
        record["healthy"] = True
        record["sleep_until"] = 0
        record["status"] = "healthy"
    else:
        record["failed_checks"] = int(record.get("failed_checks", 0)) + 1
        strikes = int(record.get("consecutive_failures", 0)) + 1
        record["consecutive_failures"] = strikes
        record["healthy"] = False

        if strikes >= max(1, int(max_fail_strikes)):
            record["status"] = "sleeping"
            record["sleep_until"] = now + max(60, int(sleep_seconds))
        else:
            record["status"] = "degraded"

    health_store["updated_at"] = now
    return {
        "metrics": metrics,
        "record": record,
        "sleeping": record.get("status") == "sleeping",
    }


def is_source_sleeping(health_store: Dict[str, Any], feed_url: str, now_ts: Optional[int] = None) -> bool:
    url = (feed_url or "").strip()
    if not url or not isinstance(health_store, dict):
        return False
    sources_map = health_store.get("sources")
    if not isinstance(sources_map, dict):
        return False
    rec = sources_map.get(url)
    if not isinstance(rec, dict):
        return False

    now = int(now_ts if now_ts is not None else time.time())
    sleep_until = int(rec.get("sleep_until") or 0)
    if rec.get("status") == "sleeping" and sleep_until > now:
        return True

    if rec.get("status") == "sleeping" and sleep_until <= now:
        rec["status"] = "degraded"
        rec["sleep_until"] = 0
    return False


def build_sleeping_pool_snapshot(health_store: Dict[str, Any], now_ts: Optional[int] = None) -> Dict[str, Any]:
    now = int(now_ts if now_ts is not None else time.time())
    sources_map = health_store.get("sources") if isinstance(health_store, dict) else {}
    sleeping_items: List[Dict[str, Any]] = []

    if isinstance(sources_map, dict):
        for url, rec in sources_map.items():
            if not isinstance(rec, dict):
                continue
            sleep_until = int(rec.get("sleep_until") or 0)
            if rec.get("status") == "sleeping" and sleep_until > now:
                sleeping_items.append({
                    "url": url,
                    "sleep_until": sleep_until,
                    "remaining_seconds": sleep_until - now,
                    "consecutive_failures": int(rec.get("consecutive_failures") or 0),
                    "metrics": rec.get("metrics") or {},
                })

    return {
        "updated_at": now,
        "sleeping_count": len(sleeping_items),
        "sources": sleeping_items,
    }


def filter_channels_by_category_and_playability(
    channels: Iterable[Dict[str, Any]],
    allowed_groups: Optional[Iterable[str]] = None,
    require_alive: bool = True,
    custom_alive_fn: Optional[Callable[[Dict[str, Any]], bool]] = None,
) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    allowed_set = parse_allowed_groups(allowed_groups)
    kept: List[Dict[str, Any]] = []
    counts: Dict[str, int] = defaultdict(int)

    for ch in (channels or []):
        if not isinstance(ch, dict):
            continue
        counts["total_channels"] += 1
        alive = is_channel_alive(ch, custom_alive_fn) or bool(ch.get("keep"))
        if alive:
            counts["playable_channels"] += 1
        else:
            counts["unplayable_channels"] += 1
            if require_alive:
                continue

        grp = normalize_group_name(ch.get("group") or ch.get("category") or ch.get("group_title"))
        if allowed_set and grp not in allowed_set:
            counts["excluded_by_category"] += 1
            continue

        counts["selected_for_playlist"] += 1
        kept.append(ch)

    return kept, dict(counts)


# ------------------------- Feed Discovery & Execution ----------------------

def collect_candidate_feeds(discovered_data: Dict[str, Any], health_store: Dict[str, Any], now_ts: int) -> List[str]:
    candidates: List[str] = []
    seen: Set[str] = set()

    for key in ("all_bot_playlists", "all_upstream_sources", "playlists", "feeds", "sources"):
        raw_list = discovered_data.get(key)
        if isinstance(raw_list, list):
            for item in raw_list:
                u = item.get("url") if isinstance(item, dict) else item
                cleaned = str(u or "").strip()
                if cleaned.startswith(("http://", "https://")) and cleaned not in seen:
                    seen.add(cleaned)
                    candidates.append(cleaned)

    sources_map = health_store.get("sources")
    if isinstance(sources_map, dict):
        for u in sources_map.keys():
            cleaned = str(u or "").strip()
            if cleaned.startswith(("http://", "https://")) and cleaned not in seen:
                seen.add(cleaned)
                candidates.append(cleaned)

    active_candidates: List[str] = []
    for u in candidates:
        if not is_source_sleeping(health_store, u, now_ts=now_ts):
            active_candidates.append(u)

    return active_candidates[:MAX_FEEDS_PER_RUN]


def fetch_and_parse_single_feed(feed_url: str) -> Tuple[str, bool, List[Dict[str, Any]], int]:
    status, headers, raw_bytes, final_url = http_get_bytes(
        feed_url,
        max_bytes=2_000_000,
        timeout=HTTP_TIMEOUT,
    )
    if status not in (200, 206) or not raw_bytes:
        return feed_url, False, [], 0

    text = raw_bytes.decode("utf-8", errors="ignore")
    if looks_like_html_or_login(text, headers):
        return feed_url, False, [], 0

    channels = parse_m3u_feed_channels(text, final_url or feed_url)
    extracted_count = len(channels)
    feed_ok = extracted_count > 0 or ("#extm3u" in text.lower())
    return feed_url, feed_ok, channels, extracted_count


def run_auto_update() -> int:
    now = int(time.time())
    allowed_set = parse_allowed_groups()
    discovered_data = load_json_dict(DISCOVERED_SOURCES_JSON)
    health_store = load_json_dict(SOURCE_HEALTH_JSON)

    # Step 1: Capture pre-update snapshots before modifying any playlist
    out_snap, out_baseline_count = take_pre_update_snapshot(OUTPUT_M3U, SNAPSHOT_DIR, BACKUP_M3U)
    master_snap, master_baseline_count = take_pre_update_snapshot(MASTER_M3U, SNAPSHOT_DIR, MASTER_BACKUP_M3U)
    if out_snap:
        log(f"[AutoUpdate] Pre-update snapshot saved: {out_snap} (baseline={out_baseline_count})")
    if master_snap:
        log(f"[AutoUpdate] Pre-update master snapshot saved: {master_snap} (baseline={master_baseline_count})")

    feeds_to_check = collect_candidate_feeds(discovered_data, health_store, now_ts=now)
    log(f"[AutoUpdate V3.0] Evaluating {len(feeds_to_check)} active feeds...")

    fetched_feeds: List[Tuple[str, bool, List[Dict[str, Any]], int]] = []
    if feeds_to_check:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futs = [pool.submit(fetch_and_parse_single_feed, u) for u in feeds_to_check]
            for fut in as_completed(futs):
                try:
                    fetched_feeds.append(fut.result())
                except Exception as exc:
                    log(f"[AutoUpdate] Feed worker exception: {exc}")

    all_channels: List[Dict[str, Any]] = []
    feed_channel_slices: List[Tuple[str, bool, List[Dict[str, Any]], int]] = []
    probe_targets: List[str] = []
    seen_probe_urls: Set[str] = set()

    for feed_url, feed_ok, channels, extracted_count in fetched_feeds:
        feed_channel_slices.append((feed_url, feed_ok, channels, extracted_count))
        for ch in channels:
            all_channels.append(ch)
            u = ch["url"]
            if VERIFY_STREAMS and u not in seen_probe_urls and len(probe_targets) < MAX_STREAM_PROBES:
                seen_probe_urls.add(u)
                probe_targets.append(u)

    guard = RuntimeGuardState()
    probe_map: Dict[str, Dict[str, Any]] = {}

    if VERIFY_STREAMS and probe_targets:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            fut_to_url = {pool.submit(check_stream_playable, u, guard, HTTP_TIMEOUT): u for u in probe_targets}
            for fut in as_completed(fut_to_url):
                u = fut_to_url[fut]
                try:
                    probe_map[u] = fut.result()
                except Exception as exc:
                    probe_map[u] = {
                        "alive": False,
                        "keep": True,
                        "reason": f"error:{type(exc).__name__}",
                        "status": 0,
                    }

        net_fail_ratio = guard.network_failure_ratio()
        if net_fail_ratio >= NETWORK_FAIL_ABORT_RATIO:
            log(
                f"[AutoUpdate] ABORTED playlist overwrite by Network Failure Guard "
                f"(network error ratio {net_fail_ratio:.2%} >= {NETWORK_FAIL_ABORT_RATIO:.2%}). "
                f"Existing playlists & backups preserved."
            )
            return 0
    elif not VERIFY_STREAMS:
        for ch in all_channels:
            ch["alive"] = True
            ch["keep"] = True
            ch["verify_reason"] = "unverified_allowed"

    if VERIFY_STREAMS:
        for ch in all_channels:
            u = ch["url"]
            if u in probe_map:
                res = probe_map[u]
                ch["alive"] = bool(res.get("alive"))
                ch["keep"] = bool(res.get("keep"))
                ch["verify_reason"] = str(res.get("reason") or "checked")
            else:
                ch["alive"] = False
                ch["keep"] = False
                ch["verify_reason"] = "not_probed_in_cap"

    selected_for_filtered_playlist: List[Dict[str, Any]] = []
    all_playable_channels: List[Dict[str, Any]] = []

    for feed_url, feed_ok, channels, extracted_count in feed_channel_slices:
        outcome = update_source_health(
            health_store=health_store,
            feed_url=feed_url,
            channels=channels,
            feed_fetch_ok=feed_ok,
            extracted_urls_count=extracted_count,
            allowed_groups=allowed_set,
            now_ts=now,
        )
        m = outcome["metrics"]
        log(
            f"[FeedMetric] {feed_url} | feed_ok={m['feed_ok']} "
            f"| extracted={m['extracted_urls']} | playable={m['playable_streams']} "
            f"| allowed_matches={m['allowed_category_matches']} | sleeping={outcome['sleeping']}"
        )

        playable_in_feed = [ch for ch in channels if is_channel_alive(ch) or bool(ch.get("keep"))]
        all_playable_channels.extend(playable_in_feed)

        kept_cat, _ = filter_channels_by_category_and_playability(
            channels=channels,
            allowed_groups=allowed_set,
            require_alive=True,
        )
        selected_for_filtered_playlist.extend(kept_cat)

    sleeping_snapshot = build_sleeping_pool_snapshot(health_store, now_ts=now)
    atomic_write_json(SOURCE_HEALTH_JSON, health_store)
    atomic_write_json(SLEEPING_SOURCES_JSON, sleeping_snapshot)

    if selected_for_filtered_playlist:
        filtered_text = render_m3u_playlist(selected_for_filtered_playlist, title="Filtered Playable IPTV Playlist")
        ok_out, reason_out = commit_validated_playlist(
            new_text=filtered_text,
            target_m3u=OUTPUT_M3U,
            last_good_backup=BACKUP_M3U,
            baseline_count=out_baseline_count,
            min_keep_ratio=MIN_KEEP_RATIO,
            min_entries=MIN_VALID_STREAMS,
        )
        log(f"[AutoUpdate] {OUTPUT_M3U} commit status: ok={ok_out} ({reason_out})")

    if all_playable_channels:
        master_text = render_m3u_playlist(all_playable_channels, title="All Playable IPTV Channels")
        ok_mst, reason_mst = commit_validated_playlist(
            new_text=master_text,
            target_m3u=MASTER_M3U,
            last_good_backup=MASTER_BACKUP_M3U,
            baseline_count=master_baseline_count,
            min_keep_ratio=MIN_KEEP_RATIO,
            min_entries=MIN_VALID_STREAMS,
        )
        log(f"[AutoUpdate] {MASTER_M3U} commit status: ok={ok_mst} ({reason_mst})")

    log(
        f"[AutoUpdate V3.0] Done | Playable total: {len(all_playable_channels)} "
        f"| Category-matched selected: {len(selected_for_filtered_playlist)} "
        f"| Sleeping sources: {sleeping_snapshot['sleeping_count']}"
    )
    return 0


def main() -> int:
    return run_auto_update()


if __name__ == "__main__":
    raise SystemExit(main())
