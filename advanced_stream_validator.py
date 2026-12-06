import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

DEFAULT_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

EXPIRED_PARAM_RE = re.compile(r"(?:exp|expires)=(\d{10})", re.I)
KEY_URI_RE = re.compile(r'#EXT-X-KEY:[^\n]*URI="([^"]+)"', re.I)
DRM_MARKERS = (
    "sample-aes",
    "widevine",
    "playready",
    "skd://",
    "edef8ba9-79d6-4ace-a3c8-27dcd51d21ed",
    "com.microsoft.playready",
)
AUTH_HTML_MARKERS = (
    "<html",
    "<body",
    "<!doctype html",
    "401 unauthorized",
    "403 forbidden",
    "authentication failed",
    "access denied",
    "login",
)


def parse_url_and_headers(raw_url, base_headers=None):
    headers = dict(base_headers or {"User-Agent": DEFAULT_UA, "Accept": "*/*"})
    if "|" not in raw_url:
        return raw_url.strip(), headers
    url_part, extra_part = raw_url.split("|", 1)
    for kv in extra_part.split("&"):
        if "=" in kv:
            k, v = kv.split("=", 1)
            headers[k.strip()] = v.strip()
    return url_part.strip(), headers


def has_expired_timestamp(url):
    m = EXPIRED_PARAM_RE.search(url or "")
    if not m:
        return False
    try:
        exp_ts = int(m.group(1))
        return exp_ts < int(time.time()) + 3600
    except Exception:
        return False


def verify_hls_key_if_present(m3u8_text, base_url, headers, timeout=2.5):
    low = (m3u8_text or "").lower()
    if "#ext-x-key" not in low or "method=none" in low:
        return True
    if any(drm in low for drm in DRM_MARKERS):
        return False
    m = KEY_URI_RE.search(m3u8_text)
    if not m:
        return False
    key_url = urllib.parse.urljoin(base_url, m.group(1).strip())
    try:
        req = urllib.request.Request(key_url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            status = getattr(resp, "status", resp.getcode())
            key_bytes = resp.read(64)
            return status in (200, 206) and len(key_bytes) == 16
    except Exception:
        return False


def validate_hls_manifest_and_segment(
    m3u8_text,
    base_url,
    headers,
    min_chunk_kbps=20.0,
    timeout=3.0,
):
    if not verify_hls_key_if_present(m3u8_text, base_url, headers, timeout=2.0):
        return False, 0.0, "drm_or_bad_hls_key"

    candidates = [
        ln.strip()
        for ln in (m3u8_text or "").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    if not candidates:
        return False, 0.0, "empty_manifest"

    for cand in candidates[:2]:
        target = urllib.parse.urljoin(base_url, cand)
        try:
            t0 = time.time()
            req = urllib.request.Request(target, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                status = getattr(resp, "status", resp.getcode())
                if status not in (200, 206):
                    continue
                chunk = resp.read(24576)
                dt = max(time.time() - t0, 0.01)
                low_txt = chunk.decode("utf-8", errors="ignore").lower()

                if "#ext-x-endlist" in low_txt:
                    return False, 0.0, "vod_endlist"
                if any(drm in low_txt for drm in DRM_MARKERS):
                    continue

                # Sub-playlist (variant m3u8)
                if "#extm3u" in low_txt:
                    sub_text = chunk.decode("utf-8", errors="ignore")
                    if not verify_hls_key_if_present(sub_text, target, headers, timeout=2.0):
                        continue
                    sub_lines = [
                        ln.strip()
                        for ln in sub_text.splitlines()
                        if ln.strip() and not ln.strip().startswith("#")
                    ]
                    if not sub_lines:
                        continue
                    seg_url = urllib.parse.urljoin(target, sub_lines[0])
                    t_seg = time.time()
                    req2 = urllib.request.Request(seg_url, headers=headers)
                    with urllib.request.urlopen(req2, timeout=timeout, context=SSL_CTX) as r2:
                        st2 = getattr(r2, "status", r2.getcode())
                        seg_bytes = r2.read(32768)
                        dt2 = max(time.time() - t_seg, 0.01)
                        kbps = (len(seg_bytes) / 1024.0) / dt2
                        if (
                            st2 in (200, 206)
                            and len(seg_bytes) >= 4096
                            and not seg_bytes[:24].lstrip().startswith(b"<")
                            and kbps >= min_chunk_kbps
                        ):
                            return True, round(kbps, 2), "ok"
                else:
                    kbps = (len(chunk) / 1024.0) / dt
                    if (
                        len(chunk) >= 4096
                        and not chunk[:24].lstrip().startswith(b"<")
                        and kbps >= min_chunk_kbps
                    ):
                        return True, round(kbps, 2), "ok"
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                return False, 0.0, f"HTTP_{e.code}"
            continue
        except Exception:
            continue

    return False, 0.0, "segment_check_failed"


def validate_stream_strict(
    raw_url,
    timeout=3.0,
    max_manifest_latency=2.8,
    min_chunk_kbps=20.0,
):
    """
    Returns dict:
    {
        "valid": bool,
        "latency": float,
        "kbps": float,
        "reason": str,
        "final_url": str,
    }
    """
    url, headers = parse_url_and_headers(raw_url)
    if not url.startswith(("http://", "https://")):
        return {"valid": False, "latency": 0.0, "kbps": 0.0, "reason": "invalid_scheme", "final_url": url}

    if has_expired_timestamp(url):
        return {"valid": False, "latency": 0.0, "kbps": 0.0, "reason": "expired_token", "final_url": url}

    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            status = getattr(resp, "status", resp.getcode())
            final_url = resp.geturl() or url
            latency = round(time.time() - t0, 3)

            if status in (401, 403, 404, 410, 451):
                return {"valid": False, "latency": latency, "kbps": 0.0, "reason": f"HTTP_{status}", "final_url": final_url}
            if status not in (200, 206):
                return {"valid": False, "latency": latency, "kbps": 0.0, "reason": f"HTTP_{status}", "final_url": final_url}
            if latency > max_manifest_latency:
                return {"valid": False, "latency": latency, "kbps": 0.0, "reason": "slow_manifest", "final_url": final_url}

            sample = resp.read(8192)
            text = sample.decode("utf-8", errors="ignore")
            low = text.strip().lower()

            if any(m in low for m in AUTH_HTML_MARKERS) and "#extm3u" not in low:
                return {"valid": False, "latency": latency, "kbps": 0.0, "reason": "html_auth_or_block", "final_url": final_url}

            if any(drm in low for drm in DRM_MARKERS):
                return {"valid": False, "latency": latency, "kbps": 0.0, "reason": "drm_protected", "final_url": final_url}

            if "#ext-x-endlist" in low:
                return {"valid": False, "latency": latency, "kbps": 0.0, "reason": "vod_endlist", "final_url": final_url}

            if "#extm3u" in low:
                ok_seg, kbps, seg_reason = validate_hls_manifest_and_segment(
                    text,
                    final_url,
                    headers,
                    min_chunk_kbps=min_chunk_kbps,
                    timeout=timeout,
                )
                return {
                    "valid": ok_seg,
                    "latency": latency,
                    "kbps": kbps,
                    "reason": seg_reason,
                    "final_url": final_url,
                }

            # Raw MPEG-TS live stream check
            dt = max(time.time() - t0, 0.01)
            kbps = round((len(sample) / 1024.0) / dt, 2)
            if sample and sample[:1] == b"\x47" and len(sample) >= 4096 and kbps >= min_chunk_kbps:
                return {"valid": True, "latency": latency, "kbps": kbps, "reason": "ok_ts", "final_url": final_url}

            return {"valid": False, "latency": latency, "kbps": 0.0, "reason": "not_live_hls_or_ts", "final_url": final_url}

    except urllib.error.HTTPError as e:
        return {"valid": False, "latency": 0.0, "kbps": 0.0, "reason": f"HTTP_{e.code}", "final_url": url}
    except urllib.error.URLError as e:
        reason_txt = str(getattr(e, "reason", ""))
        if "timed out" in reason_txt.lower():
            return {"valid": False, "latency": 0.0, "kbps": 0.0, "reason": "timeout", "final_url": url}
        return {"valid": False, "latency": 0.0, "kbps": 0.0, "reason": "network_error", "final_url": url}
    except TimeoutError:
        return {"valid": False, "latency": 0.0, "kbps": 0.0, "reason": "timeout", "final_url": url}
    except Exception as e:
        return {"valid": False, "latency": 0.0, "kbps": 0.0, "reason": f"err_{type(e).__name__}", "final_url": url}
