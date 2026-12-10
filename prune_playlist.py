import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Optional, Tuple

PRUNER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

PRUNER_SSL_CTX = ssl.create_default_context()
PRUNER_SSL_CTX.check_hostname = False
PRUNER_SSL_CTX.verify_mode = ssl.CERT_NONE

_HTML_LOGIN_SIGNATURES = (
    "<!doctype html",
    "<html",
    "<head",
    "<body",
    "<form",
    "<input",
    "name=\"password\"",
    "name='password'",
    "type=\"password\"",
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


def _pruner_resolve_url(raw_url: str, base_url: str = "") -> str:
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


def _pruner_http_get_bytes(
    url: str,
    max_bytes: int = 131072,
    timeout: float = 7.0,
    referer: Optional[str] = None,
) -> Tuple[int, Dict[str, str], bytes, str]:
    """Performs a GET request and returns (status_code, headers_lower, body_bytes, final_url)."""
    headers = {
        "User-Agent": PRUNER_UA,
        "Accept": "*/*",
        "Connection": "close",
    }
    if referer:
        headers["Referer"] = referer

    try:
        req = urllib.request.Request(url, headers=headers, method="GET")
        with urllib.request.urlopen(req, timeout=timeout, context=PRUNER_SSL_CTX) as resp:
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


def _is_mpeg_ts_bytes(data: bytes) -> bool:
    """Checks for MPEG-TS sync byte (0x47) aligned across packets when possible."""
    if not data:
        return False
    if len(data) >= 188 * 2:
        for offset in range(min(len(data) - 188, 512)):
            if data[offset] == 0x47 and data[offset + 188] == 0x47:
                return True
    if data[0] == 0x47 and len(data) >= 16:
        return True
    return False


def _is_media_segment_bytes(data: bytes) -> bool:
    """Validates binary audio/video segment headers and rejects text/HTML/error payloads."""
    if not data or len(data) < 16:
        return False

    if _is_mpeg_ts_bytes(data):
        return True

    # fMP4 / ISOBMFF boxes
    if len(data) >= 8 and data[4:8] in (b"ftyp", b"styp", b"sidx", b"moof", b"moov", b"mdat", b"emsg"):
        return True

    # AAC ADTS frame sync (0xFFF)
    if len(data) >= 2 and data[0] == 0xFF and (data[1] & 0xF0) == 0xF0:
        return True

    # ID3 tag (often wraps AAC/MP3 HLS segments)
    if data[:3] == b"ID3":
        return True

    # Ogg / WebM / Matroska
    if data[:4] in (b"OggS", b"\x1a\x45\xdf\xa3"):
        return True

    head_txt = data[:512].lstrip().decode("utf-8", errors="ignore").lower()
    if any(sig in head_txt for sig in _HTML_LOGIN_SIGNATURES):
        return False
    if head_txt.startswith(("<?xml", "{", "error", "not found", "404", "403", "expired")):
        return False

    # Reject mostly printable ASCII text pretending to be a binary segment
    non_ascii = sum(1 for b in data[:512] if b >= 0x80 or b < 0x09)
    return non_ascii >= 8


def _looks_like_html_or_login(text: str, headers: Optional[Dict[str, str]] = None) -> bool:
    ctype = (headers or {}).get("content-type", "").lower()
    low = (text or "").lstrip().lower()

    if "text/html" in ctype or "application/xhtml+xml" in ctype:
        return True

    if low.startswith(("<!doctype html", "<html", "<head", "<body", "<script")):
        return True

    # Check for login/error markers in HTML-like or short error responses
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


def _parse_hls_manifest(manifest_text: str, manifest_url: str) -> Tuple[List[str], List[str]]:
    """Extracts (variant_playlist_urls, media_segment_urls) from an M3U8 manifest."""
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
                    resolved = _pruner_resolve_url(uri_raw, manifest_url)
                    if resolved and resolved not in segments:
                        segments.append(resolved)
            continue

        resolved = _pruner_resolve_url(line, manifest_url)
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


def _verify_hls_segment_url(seg_url: str, referer: str, timeout: float = 5.0) -> bool:
    status, headers, payload, _ = _pruner_http_get_bytes(
        seg_url,
        max_bytes=16384,
        timeout=timeout,
        referer=referer,
    )
    if status not in (200, 206) or not payload:
        return False
    if _looks_like_html_or_login(payload.decode("utf-8", errors="ignore"), headers):
        return False
    return _is_media_segment_bytes(payload)


def _verify_hls_manifest(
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

    variants, segments = _parse_hls_manifest(manifest_text, manifest_url)
    if not variants and not segments:
        return False, "hls_empty_manifest"

    # 1. Verify direct media segments if present
    for seg_url in segments[:3]:
        if _verify_hls_segment_url(seg_url, referer=manifest_url, timeout=min(timeout, 5.0)):
            return True, "verified_hls_segment"

    # 2. If master playlist (or media segments unavailable), follow variant playlists
    if depth < 2:
        for var_url in variants[:3]:
            v_status, v_headers, v_bytes, v_final = _pruner_http_get_bytes(
                var_url,
                max_bytes=131072,
                timeout=timeout,
                referer=manifest_url,
            )
            if v_status not in (200, 206) or not v_bytes:
                continue
            v_text = v_bytes.decode("utf-8", errors="ignore")
            if _looks_like_html_or_login(v_text, v_headers):
                continue
            if "#extm3u" not in v_text.lower():
                # Sometimes a variant URL resolves directly to a media segment
                if _is_media_segment_bytes(v_bytes):
                    return True, "verified_hls_variant_media"
                continue
            ok, reason = _verify_hls_manifest(v_text, v_final or var_url, timeout=timeout, depth=depth + 1)
            if ok:
                return True, f"verified_hls_variant:{reason}"

    return False, "hls_no_playable_segment"


def _extract_dash_sample_segments(mpd_text: str, mpd_url: str) -> List[str]:
    urls: List[str] = []
    try:
        sanitized = re.sub(r'\sxmlns(?:[:\w-]+)?="[^"]+"', "", mpd_text, count=12)
        root = ET.fromstring(sanitized)
    except Exception:
        return urls

    root_base = mpd_url
    root_base_el = root.find("BaseURL")
    if root_base_el is not None and (root_base_el.text or "").strip():
        root_base = _pruner_resolve_url(root_base_el.text.strip(), root_base) or root_base

    for period in root.findall(".//Period"):
        p_base = root_base
        p_base_el = period.find("BaseURL")
        if p_base_el is not None and (p_base_el.text or "").strip():
            p_base = _pruner_resolve_url(p_base_el.text.strip(), p_base) or p_base

        for aset in period.findall(".//AdaptationSet"):
            a_base = p_base
            a_base_el = aset.find("BaseURL")
            if a_base_el is not None and (a_base_el.text or "").strip():
                a_base = _pruner_resolve_url(a_base_el.text.strip(), a_base) or a_base

            aset_tmpl = aset.find("SegmentTemplate")
            for rep in aset.findall(".//Representation"):
                r_base = a_base
                r_base_el = rep.find("BaseURL")
                if r_base_el is not None and (r_base_el.text or "").strip():
                    r_base = _pruner_resolve_url(r_base_el.text.strip(), r_base) or r_base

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
                            resolved = _pruner_resolve_url(expanded, r_base)
                            if resolved and resolved not in urls:
                                urls.append(resolved)

                seg_list = rep.find("SegmentList") or aset.find("SegmentList")
                if seg_list is not None:
                    init_el = seg_list.find("Initialization")
                    if init_el is not None and init_el.attrib.get("sourceURL"):
                        resolved = _pruner_resolve_url(init_el.attrib["sourceURL"], r_base)
                        if resolved and resolved not in urls:
                            urls.append(resolved)
                    for seg_el in seg_list.findall("SegmentURL")[:2]:
                        resolved = _pruner_resolve_url(seg_el.attrib.get("media", ""), r_base)
                        if resolved and resolved not in urls:
                            urls.append(resolved)

                if len(urls) >= 4:
                    return urls[:4]

    return urls[:4]


def _verify_dash_manifest(mpd_text: str, mpd_url: str, timeout: float = 6.0) -> Tuple[bool, str]:
    low = (mpd_text or "").lower()
    if "<mpd" not in low:
        return False, "invalid_dash_manifest"
    if any(drm in low for drm in _DRM_SIGNATURES):
        return False, "drm_protected"
    if 'type="static"' in low or "type='static'" in low:
        return False, "dash_static_vod"

    segments = _extract_dash_sample_segments(mpd_text, mpd_url)
    for seg_url in segments[:3]:
        if _verify_hls_segment_url(seg_url, referer=mpd_url, timeout=min(timeout, 5.0)):
            return True, "verified_dash_segment"

    return False, "dash_no_playable_segment"


def check_single_stream(
    url: str,
    timeout: float = 7.0,
    max_sample_bytes: int = 131072,
) -> Dict[str, Any]:
    """
    Validates a single stream using GET requests and protocol-specific verification:
    - Rejects empty responses, HTML/login/error pages, and DRM streams.
    - Verifies HLS manifests and at least one media segment.
    - Verifies DASH manifests and at least one playable segment.
    - Verifies direct MPEG-TS streams using MPEG-TS sync signatures.
    """
    cleaned_url = (url or "").strip()
    if not cleaned_url.startswith(("http://", "https://")):
        return {"alive": False, "reason": "invalid_url", "status": 0}

    status, headers, payload, final_url = _pruner_http_get_bytes(
        cleaned_url,
        max_bytes=max_sample_bytes,
        timeout=timeout,
    )

    if status not in (200, 206):
        return {
            "alive": False,
            "reason": f"http_{status}" if status else "network_error",
            "status": status,
        }

    if not payload:
        return {"alive": False, "reason": "empty_response", "status": status}

    text_sample = payload.decode("utf-8", errors="ignore")
    low_sample = text_sample.lower()

    if _looks_like_html_or_login(text_sample, headers):
        return {"alive": False, "reason": "html_or_login_page", "status": status}

    if any(drm in low_sample for drm in _DRM_SIGNATURES):
        return {"alive": False, "reason": "drm_protected", "status": status}

    path_lower = urllib.parse.urlparse(final_url or cleaned_url).path.lower()
    ctype_lower = headers.get("content-type", "").lower()

    # 1. HLS check (manifest + segment)
    if "#extm3u" in low_sample or path_lower.endswith(".m3u8") or "mpegurl" in ctype_lower:
        ok, reason = _verify_hls_manifest(
            text_sample,
            final_url or cleaned_url,
            timeout=timeout,
            depth=0,
        )
        return {"alive": ok, "reason": reason, "status": status}

    # 2. DASH check (MPD + segment)
    if "<mpd" in low_sample or path_lower.endswith(".mpd") or "dash+xml" in ctype_lower:
        ok, reason = _verify_dash_manifest(
            text_sample,
            final_url or cleaned_url,
            timeout=timeout,
        )
        return {"alive": ok, "reason": reason, "status": status}

    # 3. Direct MPEG-TS signature check
    if _is_mpeg_ts_bytes(payload) or path_lower.endswith(".ts"):
        if _is_mpeg_ts_bytes(payload):
            return {"alive": True, "reason": "verified_mpeg_ts", "status": status}
        return {"alive": False, "reason": "invalid_ts_signature", "status": status}

    # 4. Generic direct media stream fallback (rejects HTML/JSON/text)
    if _is_media_segment_bytes(payload):
        return {"alive": True, "reason": "verified_media_stream", "status": status}

    return {"alive": False, "reason": "unverified_payload", "status": status}
