"""
Synthesized Scraper Analyzer & Builder Engine (V2.1)
- Generates standalone scrapers with strict HLS / DASH / MPEG-TS verification.
- Rejects HTML/login/error pages, empty payloads, and DRM-protected streams.
- Separates raw candidates from verified streams in endpoint records.
- Updates endpoint scores exclusively from verified stream outcomes.
"""
import json
import os
import re
import time
import urllib.parse
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

ENDPOINT_DB_JSON = Path(os.getenv("SYNTH_ENDPOINT_DB_JSON", "synthesized_endpoints.json"))
GENERATED_SCRAPER_PY = Path(os.getenv("SYNTH_GENERATED_SCRAPER_PY", "generated_scraper.py"))


def log(msg: str) -> None:
    print(msg, flush=True)


def load_json_dict(path: Path) -> Dict[str, Any]:
    try:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception as exc:
        log(f"[ScriptBuilder] Failed to read {path}: {exc}")
    return {}


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(content, encoding="utf-8")
    os.replace(tmp_path, path)


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    atomic_write_text(path, json.dumps(payload, ensure_ascii=False, indent=2))


def compute_verified_endpoint_score(
    current_score: float,
    raw_count: int,
    verified_count: int,
    probed_count: int,
    healthy: bool,
) -> float:
    """
    Updates endpoint score strictly from verified stream outcomes.
    Raw URL discovery without verified playable streams never boosts score.
    """
    base = float(current_score if current_score is not None else 0.5)
    raw_n = max(0, int(raw_count))
    ver_n = max(0, int(verified_count))
    prb_n = max(0, int(probed_count))

    if ver_n <= 0 or not healthy:
        penalty = 0.15 if raw_n > 0 else 0.10
        return round(max(0.0, min(1.0, base - penalty)), 4)

    denom = max(1, prb_n if prb_n > 0 else max(ver_n, raw_n))
    hit_ratio = min(1.0, ver_n / float(denom))
    volume_bonus = min(0.15, ver_n * 0.02)
    delta = (hit_ratio * 0.25) + volume_bonus - 0.05
    return round(max(0.0, min(1.0, base + delta)), 4)


def record_endpoint_verification(
    db_store: Dict[str, Any],
    endpoint_url: str,
    raw_candidates: Iterable[str],
    verified_streams: Iterable[Dict[str, Any]],
    probed_count: Optional[int] = None,
    now_ts: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Stores raw candidates and verified streams separately in the endpoint database.
    Marks an endpoint healthy/active ONLY when verified_count > 0.
    """
    if not isinstance(db_store, dict):
        db_store = {}
    endpoints_map = db_store.setdefault("endpoints", {})
    if not isinstance(endpoints_map, dict):
        endpoints_map = {}
        db_store["endpoints"] = endpoints_map

    url = (endpoint_url or "").strip()
    now = int(now_ts if now_ts is not None else time.time())

    clean_raw: List[str] = []
    seen_raw: Set[str] = set()
    for r in (raw_candidates or []):
        u = str(r or "").strip()
        if u.startswith(("http://", "https://")) and u not in seen_raw:
            seen_raw.add(u)
            clean_raw.append(u)

    clean_verified: List[Dict[str, Any]] = []
    seen_ver: Set[str] = set()
    for item in (verified_streams or []):
        if not isinstance(item, dict):
            continue
        u = str(item.get("url") or "").strip()
        if not u.startswith(("http://", "https://")) or u in seen_ver:
            continue
        if item.get("verified") is False or item.get("alive") is False:
            continue
        seen_ver.add(u)
        clean_verified.append({
            "url": u,
            "kind": str(item.get("kind") or "stream"),
            "name": str(item.get("name") or ""),
            "group": str(item.get("group") or "General"),
            "reason": str(item.get("reason") or "verified"),
        })

    raw_count = len(clean_raw)
    verified_count = len(clean_verified)
    effective_probed = max(verified_count, int(probed_count) if probed_count is not None else raw_count)

    is_healthy = verified_count > 0
    status = "active" if is_healthy else ("unverified_raw_only" if raw_count > 0 else "inactive")

    existing = endpoints_map.get(url) if isinstance(endpoints_map.get(url), dict) else {}
    prev_score = float(existing.get("score", 0.5))
    new_score = compute_verified_endpoint_score(
        current_score=prev_score,
        raw_count=raw_count,
        verified_count=verified_count,
        probed_count=effective_probed,
        healthy=is_healthy,
    )

    record = {
        "url": url,
        "healthy": is_healthy,
        "active": is_healthy,
        "status": status,
        "score": new_score,
        "last_checked": now,
        "raw_count": raw_count,
        "verified_count": verified_count,
        "probed_count": effective_probed,
        "raw_candidates": clean_raw[:500],
        "verified_streams": clean_verified[:500],
        "consecutive_unverified_runs": 0 if is_healthy else int(existing.get("consecutive_unverified_runs", 0)) + 1,
    }
    endpoints_map[url] = record
    db_store["updated_at"] = now
    return record


def analyze_source_targets(
    source_urls: Iterable[str],
    default_group: str = "General",
) -> List[Dict[str, Any]]:
    """
    Analyzes target URLs and produces structured scraper configuration specs.
    """
    specs: List[Dict[str, Any]] = []
    seen: Set[str] = set()
    for raw in (source_urls or []):
        url = str(raw or "").strip()
        if not url.startswith(("http://", "https://")) or url in seen:
            continue
        seen.add(url)
        parsed = urllib.parse.urlparse(url)
        path_low = parsed.path.lower()
        if path_low.endswith(".m3u8"):
            expected_type = "hls"
        elif path_low.endswith(".mpd"):
            expected_type = "dash"
        elif path_low.endswith(".ts"):
            expected_type = "ts"
        elif path_low.endswith((".json", ".api")):
            expected_type = "json_api"
        else:
            expected_type = "playlist_or_mixed"

        specs.append({
            "url": url,
            "host": parsed.netloc.lower(),
            "expected_type": expected_type,
            "default_group": default_group,
        })
    return specs


def render_synthesized_scraper_code(
    targets: Iterable[Dict[str, Any]],
    output_json_path: str = "synthesized_output.json",
) -> str:
    """
    Generates a complete, self-contained scraper script with strict HLS, DASH,
    MPEG-TS, and JSON API verification that rejects HTML/login/error/DRM responses.
    """
    serialized_targets = json.dumps(list(targets or []), ensure_ascii=False, indent=2)
    template = '''"""
Auto-Generated Strict Stream Scraper (V2.1)
- Performs real GET requests and validates HLS manifests + media segments,
  DASH MPD manifests + segments, MPEG-TS 0x47 sync signatures, or JSON stream URLs.
- Rejects HTML/login/error pages, empty responses, and DRM streams.
- Keeps raw_candidates and verified_streams strictly separate.
"""
import json
import os
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

TARGETS: List[Dict[str, Any]] = __TARGETS_JSON__
OUTPUT_PATH = Path(os.getenv("SYNTH_OUTPUT_JSON", "__OUTPUT_JSON_PATH__"))
TIMEOUT_SECONDS = max(3.0, min(20.0, float(os.getenv("SYNTH_TIMEOUT", "7.0"))))
MAX_WORKERS = max(4, min(20, int(os.getenv("SYNTH_WORKERS", "10"))))

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

_HTML_ERROR_TOKENS = (
    "<!doctype html",
    "<html",
    "<head",
    "<body",
    "<form",
    "<input",
    "sign in",
    "log in",
    "login",
    "password",
    "unauthorized",
    "access denied",
    "forbidden",
    "token expired",
    "stream expired",
    "not found",
    "error 404",
    "error 403",
)

_DRM_TOKENS = (
    "sample-aes",
    "widevine",
    "playready",
    "cenc:default_kid",
)

URL_RE = re.compile(r"https?://[^\\s\'"<>()]+")


def resolve_url(raw_u: str, base_url: str = "") -> str:
    if not raw_u or not isinstance(raw_u, str):
        return ""
    cleaned = raw_u.replace("\\\\/", "/").strip().strip("\'"\\"")
    if not cleaned or cleaned.startswith(("#", "javascript:", "data:")):
        return ""
    if cleaned.startswith(("http://", "https://")):
        return cleaned
    if base_url:
        return urllib.parse.urljoin(base_url, cleaned)
    return ""


def http_get(
    url: str,
    max_bytes: int = 131072,
    timeout: float = TIMEOUT_SECONDS,
    referer: Optional[str] = None,
) -> Tuple[int, Dict[str, str], bytes, str]:
    headers = {
        "User-Agent": UA,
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
            hdrs = {str(k).lower(): str(v) for k, v in (resp.headers.items() if resp.headers else [])}
            data = resp.read(max_bytes) if max_bytes > 0 else resp.read()
            return status, hdrs, data or b"", final_url
    except urllib.error.HTTPError as exc:
        hdrs = {str(k).lower(): str(v) for k, v in (exc.headers.items() if exc.headers else [])}
        try:
            body = exc.read(4096) or b""
        except Exception:
            body = b""
        return int(exc.code), hdrs, body, exc.geturl() or url
    except Exception:
        return 0, {}, b"", url


def is_html_or_error_page(text: str, headers: Dict[str, str]) -> bool:
    ctype = (headers or {}).get("content-type", "").lower()
    low = (text or "").lstrip().lower()
    if "text/html" in ctype or "application/xhtml+xml" in ctype:
        return True
    if low.startswith(("<!doctype html", "<html", "<head", "<body", "<script")):
        return True
    if "<form" in low and ("login" in low or "password" in low):
        return True
    return any(tok in low[:2048] for tok in (
        "<title>login",
        "<title>sign in",
        "please log in",
        "please login",
        "token expired",
        "stream expired",
    ))


def is_mpeg_ts(data: bytes) -> bool:
    if not data or len(data) < 16:
        return False
    if len(data) >= 188 * 2:
        for off in range(min(len(data) - 188, 512)):
            if data[off] == 0x47 and data[off + 188] == 0x47:
                return True
    return data[0] == 0x47


def is_valid_segment_bytes(data: bytes) -> bool:
    if not data or len(data) < 16:
        return False
    if is_mpeg_ts(data):
        return True
    if len(data) >= 8 and data[4:8] in (b"ftyp", b"styp", b"sidx", b"moof", b"moov", b"mdat", b"emsg"):
        return True
    if len(data) >= 2 and data[0] == 0xFF and (data[1] & 0xF0) == 0xF0:
        return True
    if data[:3] == b"ID3" or data[:4] in (b"OggS", b"\\x1a\\x45\\xdf\\xa3"):
        return True
    txt = data[:512].lstrip().decode("utf-8", errors="ignore").lower()
    if any(tok in txt for tok in _HTML_ERROR_TOKENS):
        return False
    return sum(1 for b in data[:512] if b >= 0x80 or b < 0x09) >= 8


def verify_hls_stream(manifest_text: str, manifest_url: str, depth: int = 0) -> Tuple[bool, str]:
    low = (manifest_text or "").lower()
    if "#extm3u" not in low:
        return False, "not_hls_m3u8"
    if any(d in low for d in _DRM_TOKENS):
        return False, "drm_protected"
    if "#ext-x-endlist" in low and "#ext-x-media-sequence" not in low:
        return False, "hls_vod_endlist"

    variants: List[str] = []
    segments: List[str] = []
    next_var = False
    for raw_line in manifest_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            if line.upper().startswith("#EXT-X-STREAM-INF"):
                next_var = True
            elif line.upper().startswith("#EXT-X-MAP:"):
                m = re.search(r\'URI="([^"]+)"\', line, re.I)
                if m:
                    u = resolve_url(m.group(1), manifest_url)
                    if u and u not in segments:
                        segments.append(u)
            continue
        u = resolve_url(line, manifest_url)
        if not u:
            next_var = False
            continue
        if next_var or urllib.parse.urlparse(u).path.lower().endswith(".m3u8"):
            if u not in variants:
                variants.append(u)
        else:
            if u not in segments:
                segments.append(u)
        next_var = False

    for seg in segments[:3]:
        s_status, s_hdrs, s_bytes, _ = http_get(seg, max_bytes=16384, timeout=5.0, referer=manifest_url)
        if s_status in (200, 206) and s_bytes:
            if not is_html_or_error_page(s_bytes.decode("utf-8", errors="ignore"), s_hdrs):
                if is_valid_segment_bytes(s_bytes):
                    return True, "verified_hls_segment"

    if depth < 2:
        for var in variants[:3]:
            v_status, v_hdrs, v_bytes, v_final = http_get(var, max_bytes=131072, timeout=TIMEOUT_SECONDS, referer=manifest_url)
            if v_status in (200, 206) and v_bytes:
                v_txt = v_bytes.decode("utf-8", errors="ignore")
                if not is_html_or_error_page(v_txt, v_hdrs):
                    if "#extm3u" in v_txt.lower():
                        ok, rsn = verify_hls_stream(v_txt, v_final or var, depth=depth + 1)
                        if ok:
                            return True, f"verified_hls_variant:{rsn}"
                    elif is_valid_segment_bytes(v_bytes):
                        return True, "verified_hls_variant_media"

    return False, "hls_segment_unverified"


def verify_dash_stream(mpd_text: str, mpd_url: str) -> Tuple[bool, str]:
    low = (mpd_text or "").lower()
    if "<mpd" not in low:
        return False, "not_dash_mpd"
    if any(d in low for d in _DRM_TOKENS):
        return False, "drm_protected"
    if \'type="static"\' in low or "type=\'static\'" in low:
        return False, "dash_static_vod"

    try:
        clean_xml = re.sub(r\'\\sxmlns(?:[:\\w-]+)?="[^"]+"\', "", mpd_text, count=12)
        root = ET.fromstring(clean_xml)
    except Exception:
        return False, "dash_xml_parse_error"

    seg_urls: List[str] = []
    for elem in root.findall(".//Representation"):
        tmpl = elem.find("SegmentTemplate")
        if tmpl is not None:
            media = tmpl.attrib.get("media", "")
            init = tmpl.attrib.get("initialization", "")
            start_num = int(tmpl.attrib.get("startNumber") or 1)
            rep_id = elem.attrib.get("id", "1")
            bw = elem.attrib.get("bandwidth", "1000000")
            for pat in (init, media):
                if pat:
                    exp = pat.replace("$RepresentationID$", rep_id).replace("$Bandwidth$", bw)
                    exp = re.sub(r"\\$Number(?:%0(\\d+)d)?\\$", lambda m: f"{start_num:0{int(m.group(1) or 1)}d}", exp)
                    u = resolve_url(exp.replace("$$", "$"), mpd_url)
                    if u and u not in seg_urls:
                        seg_urls.append(u)
        if len(seg_urls) >= 3:
            break

    for seg in seg_urls[:3]:
        s_status, s_hdrs, s_bytes, _ = http_get(seg, max_bytes=16384, timeout=5.0, referer=mpd_url)
        if s_status in (200, 206) and s_bytes:
            if not is_html_or_error_page(s_bytes.decode("utf-8", errors="ignore"), s_hdrs):
                if is_valid_segment_bytes(s_bytes):
                    return True, "verified_dash_segment"

    return False, "dash_segment_unverified"


def verify_stream_url(url: str) -> Tuple[bool, str, str]:
    """Returns (is_verified, stream_kind, reason)."""
    status, hdrs, data, final_url = http_get(url, max_bytes=131072, timeout=TIMEOUT_SECONDS)
    if status not in (200, 206) or not data:
        return False, "unknown", f"http_{status}" if status else "network_error"

    txt = data.decode("utf-8", errors="ignore")
    low = txt.lower()
    if is_html_or_error_page(txt, hdrs):
        return False, "unknown", "html_or_error_page"
    if any(d in low for d in _DRM_TOKENS):
        return False, "unknown", "drm_protected"

    path_low = urllib.parse.urlparse(final_url or url).path.lower()
    ctype_low = hdrs.get("content-type", "").lower()

    if "#extm3u" in low or path_low.endswith(".m3u8") or "mpegurl" in ctype_low:
        ok, rsn = verify_hls_stream(txt, final_url or url)
        return ok, "hls", rsn

    if "<mpd" in low or path_low.endswith(".mpd") or "dash+xml" in ctype_low:
        ok, rsn = verify_dash_stream(txt, final_url or url)
        return ok, "dash", rsn

    if is_mpeg_ts(data) or path_low.endswith(".ts"):
        ok = is_mpeg_ts(data)
        return ok, "ts", "verified_mpeg_ts" if ok else "invalid_ts_sync"

    if is_valid_segment_bytes(data):
        return True, "media", "verified_media_bytes"

    return False, "unknown", "unverified_payload"


def process_target(spec: Dict[str, Any]) -> Dict[str, Any]:
    ep_url = str(spec.get("url") or "").strip()
    default_group = str(spec.get("default_group") or "General")
    status, hdrs, data, final_url = http_get(ep_url, max_bytes=524288, timeout=TIMEOUT_SECONDS)

    raw_candidates: List[str] = []
    seen_raw: Set[str] = set()

    def add_raw(candidate: str) -> None:
        resolved = resolve_url(candidate, final_url or ep_url)
        if resolved and resolved not in seen_raw:
            seen_raw.add(resolved)
            raw_candidates.append(resolved)

    txt = data.decode("utf-8", errors="ignore") if data else ""
    if status in (200, 206) and data and not is_html_or_error_page(txt, hdrs):
        add_raw(final_url or ep_url)
        for line in txt.splitlines():
            s = line.strip()
            if s and not s.startswith("#"):
                add_raw(s)
        for match in URL_RE.findall(txt):
            low_m = match.lower()
            if any(ext in low_m for ext in (".m3u8", ".mpd", ".ts", "/live/", "/hls/")):
                add_raw(match)

    verified_streams: List[Dict[str, Any]] = []
    probe_slice = raw_candidates[:25]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        fmap = {pool.submit(verify_stream_url, u): u for u in probe_slice}
        for fut in as_completed(fmap):
            u = fmap[fut]
            try:
                ok, kind, reason = fut.result()
            except Exception as exc:
                ok, kind, reason = False, "unknown", f"err:{type(exc).__name__}"
            if ok:
                verified_streams.append({
                    "url": u,
                    "kind": kind,
                    "group": default_group,
                    "reason": reason,
                })

    return {
        "endpoint": ep_url,
        "raw_candidates": raw_candidates,
        "verified_streams": verified_streams,
        "probed_count": len(probe_slice),
    }


def main() -> int:
    results = [process_target(t) for t in TARGETS]
    payload = {
        "updated_at": int(time.time()),
        "results": results,
    }
    tmp = OUTPUT_PATH.with_name(f".{OUTPUT_PATH.name}.tmp.{os.getpid()}")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, OUTPUT_PATH)
    print(f"[GeneratedScraper] Completed {len(results)} targets -> {OUTPUT_PATH}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''
    return template.replace("__TARGETS_JSON__", serialized_targets).replace("__OUTPUT_JSON_PATH__", output_json_path)


def build_and_record_synthesized_scraper(
    source_urls: Iterable[str],
    default_group: str = "General",
    db_path: Path = ENDPOINT_DB_JSON,
    scraper_path: Path = GENERATED_SCRAPER_PY,
    verified_samples_by_endpoint: Optional[Dict[str, List[Dict[str, Any]]]] = None,
    raw_samples_by_endpoint: Optional[Dict[str, List[str]]] = None,
) -> Dict[str, Any]:
    """
    Builds a verified scraper script and updates the endpoint database so that
    only verified streams mark an endpoint healthy or raise its score.
    """
    now = int(time.time())
    specs = analyze_source_targets(source_urls, default_group=default_group)
    code = render_synthesized_scraper_code(specs)
    atomic_write_text(scraper_path, code)

    db_store = load_json_dict(db_path)
    raw_map = raw_samples_by_endpoint or {}
    ver_map = verified_samples_by_endpoint or {}

    updated_records: List[Dict[str, Any]] = []
    for spec in specs:
        ep = spec["url"]
        rec = record_endpoint_verification(
            db_store=db_store,
            endpoint_url=ep,
            raw_candidates=raw_map.get(ep, []),
            verified_streams=ver_map.get(ep, []),
            now_ts=now,
        )
        updated_records.append(rec)

    atomic_write_json(db_path, db_store)
    healthy_cnt = sum(1 for r in updated_records if r.get("healthy"))
    log(
        f"[ScriptBuilder] Wrote {scraper_path} | Endpoints: {len(updated_records)} "
        f"| Healthy (verified>0): {healthy_cnt}"
    )
    return {
        "scraper_path": str(scraper_path),
        "db_path": str(db_path),
        "endpoints": updated_records,
    }


def main() -> int:
    sample_sources = [
        u.strip()
        for u in os.getenv("SYNTH_SOURCE_URLS", "").split(",")
        if u.strip()
    ]
    build_and_record_synthesized_scraper(sample_sources)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
