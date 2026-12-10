"""
TestBot Unified Auto-Update & Playlist Builder Engine (V3.10)
--------------------------------------------------------------
Separates Discovery from Verification via an explicit 8-stage pipeline:
  1. DISCOVERED
  2. URL VALIDATION
  3. ACCESSIBILITY CHECK
  4. STREAM TYPE DETECTION
  5. PLAYABILITY CHECK
  6. CHANNEL IDENTIFICATION
  7. CATEGORY CLASSIFICATION
  8. APPROVED CHANNEL

Includes Discovery Failure Management & Source Recovery Tracking:
  - States: `temporary_failure`, `retry_pending`, `permanent_failure`, `healthy`
  - Exponential backoff retry schedule (`next_retry_at`) and periodic recovery probes
  - Tracks `recovery_count`, `last_recovered_at`, and `recovery_stats` in
    `source_failure_state.json` and `source_health.json`
"""
from __future__ import annotations

import json
import os
import re
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

DISCOVERED_SOURCES_JSON = Path(os.getenv("DISCOVERED_SOURCES_JSON", "discovered_sources.json"))
SYNTH_ENDPOINTS_JSON = Path(os.getenv("SYNTH_ENDPOINTS_JSON", "synthesized_endpoints.json"))
SOURCE_HEALTH_JSON = Path(os.getenv("SOURCE_HEALTH_JSON", "source_health.json"))
SOURCE_HISTORY_JSON = Path(os.getenv("SOURCE_HISTORY_JSON", "source_history.json"))
FAILURE_STATE_JSON = Path(os.getenv("SOURCE_FAILURE_STATE_JSON", "source_failure_state.json"))
DOMAIN_HEADERS_JSON = Path(os.getenv("DOMAIN_HEADERS_JSON", "domain_headers.json"))
MASTER_PLAYLIST_M3U = Path(os.getenv("MASTER_PLAYLIST_M3U", "playlist.m3u"))
LAST_GOOD_PLAYLIST_M3U = Path(os.getenv("LAST_GOOD_PLAYLIST_M3U", "playlist.last_good.m3u"))
CUSTOM_PLAYLIST_M3U = Path(os.getenv("CUSTOM_PLAYLIST_M3U", "custom_playlist.m3u"))
CUSTOM_CHANNELS_TXT = Path(os.getenv("CUSTOM_CHANNELS_TXT", "custom_channels.txt"))
CUSTOM_CHANNELS_JSON = Path(os.getenv("CUSTOM_CHANNELS_JSON", "custom_channels.json"))
SNAPSHOT_DIR = Path(os.getenv("SNAPSHOT_DIR", ".pruner_snapshots"))

MIN_KEEP_RATIO = float(os.getenv("MIN_KEEP_RATIO", "0.85"))
HTTP_TIMEOUT = max(3.0, min(25.0, float(os.getenv("HTTP_TIMEOUT", "8.0"))))
MAX_WORKERS = max(4, min(24, int(os.getenv("UPDATE_WORKERS", "12"))))
MAX_VERIFY_STREAMS = max(20, min(3000, int(os.getenv("MAX_VERIFY_STREAMS", "700"))))
HOST_FAILURE_THRESHOLD = max(2, int(os.getenv("HOST_FAILURE_THRESHOLD", "4")))
RATE_LIMIT_COOLDOWN_SEC = max(5.0, float(os.getenv("RATE_LIMIT_COOLDOWN_SEC", "15.0")))

# Failure & Retry Schedule config
STATE_TEMPORARY = "temporary_failure"
STATE_PERMANENT = "permanent_failure"
STATE_RETRY_PENDING = "retry_pending"
STATE_HEALTHY = "healthy"

TEMP_RETRY_BACKOFF_SEC: Tuple[int, ...] = (
    15 * 60,       # 15 mins
    60 * 60,       # 1 hour
    6 * 60 * 60,   # 6 hours
    24 * 60 * 60,  # 24 hours
    72 * 60 * 60,  # 72 hours
)
MAX_TEMP_FAILURES_BEFORE_PERMANENT = max(
    2, int(os.getenv("MAX_TEMP_FAILURES_BEFORE_PERMANENT", "5"))
)
PERMANENT_RECOVERY_PROBE_INTERVAL_SEC = max(
    3600, int(os.getenv("PERMANENT_RECOVERY_PROBE_INTERVAL_SEC", str(7 * 24 * 3600)))
)
MAX_RETRY_PENDING_PER_RUN = max(10, int(os.getenv("MAX_RETRY_PENDING_PER_RUN", "250")))
MAX_RECOVERY_PROBES_PER_RUN = max(1, int(os.getenv("MAX_RECOVERY_PROBES_PER_RUN", "25")))

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

DEFAULT_DOMAIN_HEADER_PROFILES: Dict[str, Dict[str, str]] = {
    "aynaott.com": {"Referer": "https://aynaott.com/", "Origin": "https://aynaott.com"},
    "jagobd.com": {"Referer": "https://www.jagobd.com/", "Origin": "https://www.jagobd.com"},
    "toffeelive.com": {"Referer": "https://toffeelive.com/", "Origin": "https://toffeelive.com"},
    "bioscopelive.com": {"Referer": "https://www.bioscopelive.com/", "Origin": "https://www.bioscopelive.com"},
    "bongobd.com": {"Referer": "https://bongobd.com/", "Origin": "https://bongobd.com"},
    "tsports.com": {"Referer": "https://www.tsports.com/", "Origin": "https://www.tsports.com"},
    "rabbitholebd.com": {"Referer": "https://www.rabbitholebd.com/", "Origin": "https://www.rabbitholebd.com"},
}

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

DEFAULT_ALLOWED_CATEGORIES: Set[str] = {
    "bangladesh / news",
    "bangladesh / entertainment",
    "bangladesh / movies",
    "bangladesh / music",
    "india / hindi movies",
    "india / hindi music",
    "india / entertainment",
    "india / news",
    "english / movies",
    "english / music",
    "english / news",
    "english / entertainment",
    "sports",
    "kids & cartoon",
    "informative",
}

DEFAULT_CUSTOM_TOP_CHANNELS: List[str] = [
    "Star Jalsha HD",
    "Zee Bangla HD",
    "Colors Bangla HD",
    "Jalsha Movies HD",
    "Jamuna TV",
    "Somoy TV",
    "Channel 24",
    "Ekattor TV",
    "NTV",
    "RTV",
    "ATN Bangla",
    "Deepto TV",
    "T Sports",
]

URL_RE = re.compile(r"https?://[^\s'\"<>()\]]+", re.I)
DRM_MARKERS = ("widevine", "playready", "sample-aes", "cenc:default_kid", "keyformat=\"urn:uuid:")
HTML_MARKERS = (
    "<!doctype html",
    "<html",
    "<head",
    "<body",
    "<form",
    "<input",
    "<title>404",
    "<title>403",
    "<title>error",
    "not found",
    "page not found",
    "404 not found",
    "403 forbidden",
    "502 bad gateway",
    "503 service unavailable",
)
EXPIRED_MARKERS = (
    "token expired",
    "stream expired",
    "link expired",
    "url expired",
    "session expired",
    "expired token",
    "invalid token",
    "access denied",
    "unauthorized",
    "forbidden",
    "geo blocked",
    "geoblocked",
    "region locked",
    "sign in",
    "log in",
    "login required",
)
BLOCKED_CONTENT_TYPES = (
    "text/html",
    "application/xhtml+xml",
    "application/json",
    "text/json",
    "text/xml",
    "application/xml",
)
NON_MEDIA_EXTENSIONS = (
    ".html", ".htm", ".php", ".asp", ".aspx", ".jsp",
    ".css", ".js", ".png", ".jpg", ".jpeg", ".gif", ".webp",
    ".svg", ".ico", ".woff", ".woff2", ".ttf", ".eot", ".pdf", ".zip",
)


def log(msg: str) -> None:
    print(f"[AutoUpdateV3.10] {msg}", flush=True)


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(content, encoding="utf-8")
    os.replace(tmp_path, path)


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    atomic_write_text(path, json.dumps(payload, ensure_ascii=False, indent=2))


def load_json_dict(path: Path) -> Dict[str, Any]:
    try:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception as exc:
        log(f"Failed reading {path}: {exc}")
    return {}


def load_domain_header_profiles() -> Dict[str, Dict[str, str]]:
    profiles: Dict[str, Dict[str, str]] = {k: dict(v) for k, v in DEFAULT_DOMAIN_HEADER_PROFILES.items()}
    custom = load_json_dict(DOMAIN_HEADERS_JSON)
    for dom, hdrs in custom.items():
        if isinstance(hdrs, dict):
            clean_dom = str(dom or "").strip().lower().lstrip(".")
            if clean_dom:
                base = profiles.get(clean_dom, {})
                base.update({str(hk): str(hv) for hk, hv in hdrs.items() if hk and hv})
                profiles[clean_dom] = base
    return profiles


DOMAIN_HEADERS = load_domain_header_profiles()


def _has_control_or_binary_chars(s: str) -> bool:
    return any(ord(ch) < 32 or ord(ch) == 127 for ch in s)


def safe_urlparse(url: str) -> Optional[urllib.parse.ParseResult]:
    raw = (url or "").strip()
    if not raw or _has_control_or_binary_chars(raw):
        return None
    if "[" in raw and "]" not in raw:
        return None
    try:
        parsed = urllib.parse.urlparse(raw)
        _ = parsed.hostname
        _ = parsed.port
        return parsed
    except Exception:
        return None


def get_headers_for_url(url: str, referer: Optional[str] = None) -> Dict[str, str]:
    headers: Dict[str, str] = {
        "User-Agent": USER_AGENT,
        "Accept": "*/*",
        "Connection": "close",
    }
    parsed = safe_urlparse(url)
    host = (parsed.hostname or "").lower() if parsed else ""
    if host:
        for dom_suffix, prof in DOMAIN_HEADERS.items():
            if host == dom_suffix or host.endswith("." + dom_suffix):
                headers.update(prof)
                break
    if referer and "Referer" not in headers:
        headers["Referer"] = referer
    return headers


def clean_url(raw_u: str, base_url: str = "") -> str:
    if not raw_u or not isinstance(raw_u, str) or _has_control_or_binary_chars(raw_u):
        return ""
    u = (
        raw_u.replace("\\/", "/")
        .replace("\\u002f", "/")
        .replace("\\u002F", "/")
        .strip()
        .strip("\"'")
        .rstrip(".,;)]}>")
    )
    if not u or u.startswith(("#", "javascript:", "data:", "mailto:")):
        return ""
    if u.startswith(("http://", "https://")):
        resolved = u
    elif base_url and safe_urlparse(base_url):
        resolved = urllib.parse.urljoin(base_url, u)
    else:
        return ""
    parsed = safe_urlparse(resolved)
    if not parsed or parsed.scheme not in ("http", "https") or not parsed.netloc:
        return ""
    return resolved


# =====================================================================
# DISCOVERY FAILURE MANAGEMENT & SOURCE RECOVERY TRACKING
# =====================================================================
def load_failure_state(path: Path = FAILURE_STATE_JSON) -> Dict[str, Any]:
    data = load_json_dict(path)
    if isinstance(data.get("sources"), dict):
        data.setdefault(
            "recovery_stats",
            {
                "total_recoveries": 0,
                "recovered_from_temporary": 0,
                "recovered_from_permanent": 0,
                "last_recovery_at": 0,
                "last_recovered_source": "",
            },
        )
        return data
    return {
        "updated_at": 0,
        "recovery_stats": {
            "total_recoveries": 0,
            "recovered_from_temporary": 0,
            "recovered_from_permanent": 0,
            "last_recovery_at": 0,
            "last_recovered_source": "",
        },
        "sources": {},
    }


def _compute_retry_delay_sec(consecutive_failures: int, reason: str) -> int:
    low_r = (reason or "").lower()
    if "429" in low_r or "rate" in low_r:
        return 30 * 60
    idx = min(max(0, consecutive_failures - 1), len(TEMP_RETRY_BACKOFF_SEC) - 1)
    return TEMP_RETRY_BACKOFF_SEC[idx]


def _classify_failure_state(consecutive_failures: int, reason: str) -> str:
    low_r = (reason or "").lower()
    if consecutive_failures >= MAX_TEMP_FAILURES_BEFORE_PERMANENT:
        return STATE_PERMANENT
    if any(tok in low_r for tok in ("404", "410", "invalid_url", "malformed", "non_media_extension")):
        if consecutive_failures >= 2:
            return STATE_PERMANENT
    return STATE_TEMPORARY


def record_source_failure_outcome(
    state_data: Dict[str, Any],
    source_url: str,
    succeeded: bool,
    reason: str = "",
    now_ts: Optional[int] = None,
) -> Dict[str, Any]:
    src = (source_url or "").strip()
    if not src:
        return {}

    ts = int(now_ts if now_ts is not None else time.time())
    sources_map: Dict[str, Dict[str, Any]] = state_data.setdefault("sources", {})
    rec_stats: Dict[str, Any] = state_data.setdefault(
        "recovery_stats",
        {
            "total_recoveries": 0,
            "recovered_from_temporary": 0,
            "recovered_from_permanent": 0,
            "last_recovery_at": 0,
            "last_recovered_source": "",
        },
    )

    prev = sources_map.get(src) if isinstance(sources_map.get(src), dict) else {}
    prev_state = str(prev.get("state") or STATE_HEALTHY)
    prev_consec = int(prev.get("consecutive_failures", 0))
    prev_total_fails = int(prev.get("total_failures", 0))
    prev_rec_count = int(prev.get("recovery_count", 0))

    if succeeded:
        was_failed = prev_state in (STATE_TEMPORARY, STATE_PERMANENT, STATE_RETRY_PENDING) and prev_consec > 0
        if was_failed:
            prev_rec_count += 1
            rec_stats["total_recoveries"] = int(rec_stats.get("total_recoveries", 0)) + 1
            if prev_state == STATE_PERMANENT:
                rec_stats["recovered_from_permanent"] = int(rec_stats.get("recovered_from_permanent", 0)) + 1
            else:
                rec_stats["recovered_from_temporary"] = int(rec_stats.get("recovered_from_temporary", 0)) + 1
            rec_stats["last_recovery_at"] = ts
            rec_stats["last_recovered_source"] = src

        updated = {
            "state": STATE_HEALTHY,
            "recovered_from": prev_state if was_failed else prev.get("recovered_from", ""),
            "consecutive_failures": 0,
            "total_failures": prev_total_fails,
            "last_reason": reason or "ok",
            "next_retry_at": 0,
            "retry_delay_sec": 0,
            "last_checked_at": ts,
            "last_success_at": ts,
            "recovery_count": prev_rec_count,
            "last_recovered_at": ts if was_failed else int(prev.get("last_recovered_at", 0)),
        }
        sources_map[src] = updated
        return updated

    consec = prev_consec + 1
    total_fails = prev_total_fails + 1
    clean_rsn = (reason or "source_failed").strip()
    f_state = _classify_failure_state(consec, clean_rsn)
    delay_sec = (
        PERMANENT_RECOVERY_PROBE_INTERVAL_SEC
        if f_state == STATE_PERMANENT
        else _compute_retry_delay_sec(consec, clean_rsn)
    )

    updated = {
        "state": f_state,
        "recovered_from": prev.get("recovered_from", ""),
        "consecutive_failures": consec,
        "total_failures": total_fails,
        "last_reason": clean_rsn,
        "next_retry_at": ts + delay_sec,
        "retry_delay_sec": delay_sec,
        "last_checked_at": ts,
        "last_success_at": int(prev.get("last_success_at", 0)),
        "recovery_count": prev_rec_count,
        "last_recovered_at": int(prev.get("last_recovered_at", 0)),
    }
    sources_map[src] = updated
    return updated


def partition_sources_by_schedule(
    candidate_sources: Iterable[str],
    state_data: Dict[str, Any],
    now_ts: Optional[int] = None,
) -> Dict[str, Any]:
    ts = int(now_ts if now_ts is not None else time.time())
    sources_map: Dict[str, Dict[str, Any]] = state_data.get("sources") or {}

    fresh_or_healthy: List[str] = []
    due_retries: List[Tuple[int, str]] = []
    deferred_temp: List[str] = []
    due_probes: List[Tuple[int, str]] = []
    skipped_perm: List[str] = []

    seen: Set[str] = set()
    for raw_u in candidate_sources:
        u = (raw_u or "").strip()
        if not u or u in seen:
            continue
        seen.add(u)

        rec = sources_map.get(u)
        if not isinstance(rec, dict):
            fresh_or_healthy.append(u)
            continue

        st = str(rec.get("state") or STATE_HEALTHY)
        next_retry = int(rec.get("next_retry_at", 0))

        if st == STATE_HEALTHY:
            fresh_or_healthy.append(u)
        elif st == STATE_PERMANENT:
            if next_retry <= ts:
                due_probes.append((next_retry, u))
            else:
                skipped_perm.append(u)
        else:
            if next_retry <= ts:
                due_retries.append((next_retry, u))
            else:
                deferred_temp.append(u)

    due_retries.sort(key=lambda pair: pair[0])
    due_probes.sort(key=lambda pair: pair[0])

    retry_pending_batch = [u for _, u in due_retries[:MAX_RETRY_PENDING_PER_RUN]]
    overflow_retries = [u for _, u in due_retries[MAX_RETRY_PENDING_PER_RUN:]]

    recovery_probe_batch = [u for _, u in due_probes[:MAX_RECOVERY_PROBES_PER_RUN]]
    overflow_probes = [u for _, u in due_probes[MAX_RECOVERY_PROBES_PER_RUN:]]

    active_sources: List[str] = []
    seen_active: Set[str] = set()
    for u in fresh_or_healthy + retry_pending_batch + recovery_probe_batch:
        if u not in seen_active:
            seen_active.add(u)
            active_sources.append(u)

    return {
        "active_sources": active_sources,
        "retry_pending": retry_pending_batch,
        "recovery_probes": recovery_probe_batch,
        "deferred_temporary": deferred_temp + overflow_retries,
        "skipped_permanent": skipped_perm + overflow_probes,
    }


def summarize_failure_state(state_data: Dict[str, Any], now_ts: Optional[int] = None) -> Dict[str, Any]:
    ts = int(now_ts if now_ts is not None else time.time())
    sources_map: Dict[str, Dict[str, Any]] = state_data.get("sources") or {}

    counts = {
        STATE_HEALTHY: 0,
        STATE_TEMPORARY: 0,
        STATE_RETRY_PENDING: 0,
        STATE_PERMANENT: 0,
        "total_failed": 0,
    }
    reason_counts: Dict[str, int] = {}

    for _, rec in sources_map.items():
        if not isinstance(rec, dict):
            continue
        st = str(rec.get("state") or STATE_HEALTHY)
        next_retry = int(rec.get("next_retry_at", 0))
        rsn = str(rec.get("last_reason") or "unknown")

        if st == STATE_HEALTHY:
            counts[STATE_HEALTHY] += 1
        elif st == STATE_PERMANENT:
            counts[STATE_PERMANENT] += 1
            counts["total_failed"] += 1
            reason_counts[rsn] = reason_counts.get(rsn, 0) + 1
        else:
            counts["total_failed"] += 1
            reason_counts[rsn] = reason_counts.get(rsn, 0) + 1
            if next_retry <= ts:
                counts[STATE_RETRY_PENDING] += 1
            else:
                counts[STATE_TEMPORARY] += 1

    return {
        "updated_at": ts,
        "counts": counts,
        "recovery_stats": dict(state_data.get("recovery_stats") or {}),
        "top_failure_reasons": dict(sorted(reason_counts.items(), key=lambda x: x[1], reverse=True)[:15]),
    }


def save_failure_state(state_data: Dict[str, Any], path: Path = FAILURE_STATE_JSON, now_ts: Optional[int] = None) -> Dict[str, Any]:
    ts = int(now_ts if now_ts is not None else time.time())
    state_data["updated_at"] = ts
    state_data["summary"] = summarize_failure_state(state_data, now_ts=ts)
    atomic_write_json(path, state_data)
    return state_data


@dataclass
class RuntimeGuardState:
    lock: threading.Lock = field(default_factory=threading.Lock)
    network_failures: int = 0
    rate_limit_hits: int = 0
    rate_limit_until: float = 0.0
    host_failures: Dict[str, int] = field(default_factory=dict)
    blocked_hosts: Set[str] = field(default_factory=set)

    def _host_of(self, url: str) -> str:
        parsed = safe_urlparse(url)
        return (parsed.hostname or "").lower() if parsed else ""

    def is_host_blocked(self, url: str) -> bool:
        host = self._host_of(url)
        if not host:
            return False
        with self.lock:
            return host in self.blocked_hosts

    def wait_if_rate_limited(self) -> None:
        sleep_for = 0.0
        with self.lock:
            now = time.monotonic()
            if self.rate_limit_until > now:
                sleep_for = min(10.0, self.rate_limit_until - now)
        if sleep_for > 0:
            time.sleep(sleep_for)

    def record_http_429(self, url: str, retry_after_header: str = "") -> None:
        cooldown = RATE_LIMIT_COOLDOWN_SEC
        if retry_after_header:
            try:
                cooldown = max(2.0, min(60.0, float(retry_after_header.strip())))
            except ValueError:
                pass
        host = self._host_of(url)
        with self.lock:
            self.rate_limit_hits += 1
            self.rate_limit_until = max(self.rate_limit_until, time.monotonic() + cooldown)
            if host:
                self.host_failures[host] = self.host_failures.get(host, 0) + 1
                if self.host_failures[host] >= HOST_FAILURE_THRESHOLD:
                    self.blocked_hosts.add(host)

    def record_network_failure(self, url: str) -> None:
        host = self._host_of(url)
        with self.lock:
            self.network_failures += 1
            if host:
                self.host_failures[host] = self.host_failures.get(host, 0) + 1
                if self.host_failures[host] >= HOST_FAILURE_THRESHOLD:
                    self.blocked_hosts.add(host)

    def record_success(self, url: str) -> None:
        host = self._host_of(url)
        with self.lock:
            if host:
                self.host_failures[host] = 0
                self.blocked_hosts.discard(host)


GUARD = RuntimeGuardState()


def http_get(
    url: str,
    max_bytes: int = 262144,
    timeout: float = HTTP_TIMEOUT,
    referer: Optional[str] = None,
) -> Tuple[int, Dict[str, str], bytes, str]:
    if not safe_urlparse(url):
        return 0, {}, b"", url
    if GUARD.is_host_blocked(url):
        return 0, {}, b"", url

    GUARD.wait_if_rate_limited()
    headers = get_headers_for_url(url, referer=referer)

    try:
        req = urllib.request.Request(url, headers=headers, method="GET")
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            status = int(getattr(resp, "status", 200) or 200)
            final_url = resp.geturl() or url
            hdrs = {
                str(k).lower(): str(v)
                for k, v in (resp.headers.items() if resp.headers else [])
            }
            data = resp.read(max_bytes) if max_bytes > 0 else resp.read()
            if status == 429:
                GUARD.record_http_429(final_url or url, hdrs.get("retry-after", ""))
            elif 200 <= status < 400:
                GUARD.record_success(final_url or url)
            return status, hdrs, data or b"", final_url
    except urllib.error.HTTPError as exc:
        hdrs = {
            str(k).lower(): str(v)
            for k, v in (exc.headers.items() if exc.headers else [])
        }
        code = int(exc.code)
        if code == 429:
            GUARD.record_http_429(url, hdrs.get("retry-after", ""))
        elif code >= 500:
            GUARD.record_network_failure(url)
        body = b""
        try:
            body = exc.read(4096) or b""
        except Exception:
            pass
        return code, hdrs, body, exc.geturl() or url
    except Exception:
        GUARD.record_network_failure(url)
        return 0, {}, b"", url


# =====================================================================
# STAGE 2: URL VALIDATION
# =====================================================================
def stage_url_validation(raw_url: str) -> Tuple[bool, str, str]:
    cleaned = clean_url(raw_url)
    if not cleaned:
        return False, "", "invalid_or_empty_url"
    parsed = safe_urlparse(cleaned)
    if not parsed or parsed.scheme not in ("http", "https") or not parsed.hostname:
        return False, "", "malformed_url_structure"
    host = parsed.hostname.lower()
    if host in ("localhost", "127.0.0.1", "0.0.0.0", "example.com"):
        return False, "", "local_or_placeholder_host"
    path_low = parsed.path.lower()
    if path_low.endswith(NON_MEDIA_EXTENSIONS):
        return False, "", "non_media_extension"
    return True, cleaned, "url_valid"


# =====================================================================
# STAGE 3: ACCESSIBILITY CHECK
# =====================================================================
def is_empty_or_tiny_response(data: bytes, min_bytes: int = 16) -> bool:
    return not data or len(data) < min_bytes or len(data.strip()) == 0


def stage_accessibility_check(url: str) -> Tuple[bool, Dict[str, str], bytes, str, int, str]:
    t0 = time.monotonic()
    st, hdrs, data, final_url = http_get(url, max_bytes=262144, timeout=HTTP_TIMEOUT)
    latency_ms = int((time.monotonic() - t0) * 1000)

    if st not in (200, 206):
        return False, hdrs, b"", final_url or url, latency_ms, f"http_{st}" if st else "network_unreachable"
    if is_empty_or_tiny_response(data, min_bytes=16):
        return False, hdrs, b"", final_url or url, latency_ms, "empty_response"

    ctype = (hdrs.get("content-type") or "").split(";", 1)[0].strip().lower()
    head_txt = data[:2048].lstrip().decode("utf-8", errors="ignore").lower()
    if ctype in BLOCKED_CONTENT_TYPES and "#extm3u" not in head_txt and "<mpd" not in head_txt:
        return False, hdrs, b"", final_url or url, latency_ms, f"blocked_content_type:{ctype}"
    if ctype.startswith("text/") and "#extm3u" not in head_txt and "<mpd" not in head_txt:
        return False, hdrs, b"", final_url or url, latency_ms, f"text_content_type:{ctype}"

    return True, hdrs, data, final_url or url, latency_ms, "accessible"


# =====================================================================
# STAGE 4: STREAM TYPE DETECTION
# =====================================================================
def is_valid_mpeg_ts_segment(data: bytes) -> bool:
    if not data or len(data) < 188:
        return False
    for start_off in range(min(len(data) - 188, 564)):
        if data[start_off] == 0x47:
            matched_packets = 1
            pos = start_off + 188
            while pos < len(data) and matched_packets < 5:
                if data[pos] == 0x47:
                    matched_packets += 1
                    pos += 188
                else:
                    break
            if matched_packets >= 2 or (len(data) < 376 and matched_packets == 1):
                return True
    return False


def stage_stream_type_detection(final_url: str, headers: Dict[str, str], data: bytes) -> Tuple[str, str]:
    txt = data.decode("utf-8", errors="ignore")
    low = txt.lstrip().lower()
    parsed = safe_urlparse(final_url)
    path_low = parsed.path.lower() if parsed else ""
    ctype_low = (headers.get("content-type") or "").lower()

    if "#extm3u" in low or path_low.endswith(".m3u8") or "mpegurl" in ctype_low:
        return "hls", txt
    if "<mpd" in low or path_low.endswith(".mpd") or "dash+xml" in ctype_low:
        return "dash", txt
    if path_low.endswith(".ts") or is_valid_mpeg_ts_segment(data):
        return "ts", ""
    return "media", ""


# =====================================================================
# STAGE 5: PLAYABILITY CHECK
# =====================================================================
def has_drm(text: str) -> bool:
    low = (text or "").lower()
    return any(tok in low for tok in DRM_MARKERS)


def detect_expired_stream(url: str, body_text: str, headers: Optional[Dict[str, str]] = None) -> Tuple[bool, str]:
    low_body = (body_text or "").lower()
    low_url = (url or "").lower()
    hdr_status = ((headers or {}).get("x-stream-status") or "").lower()

    if len(low_body) <= 16384 and "#extm3u" not in low_body and "<mpd" not in low_body:
        for marker in EXPIRED_MARKERS:
            if marker in low_body:
                return True, f"expired_marker:{marker.replace(' ', '_')}"

    if any(tok in hdr_status for tok in ("expired", "invalid", "revoked", "unauthorized")):
        return True, "expired_header_status"

    parsed = safe_urlparse(low_url)
    if parsed:
        qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=False)
        now_epoch = int(time.time())
        for key in ("exp", "expires", "expire", "e", "st", "endtime", "valid_until"):
            for v in (qs.get(key) or []):
                v_clean = v.strip()
                if v_clean.isdigit() and len(v_clean) in (10, 13):
                    ts_val = int(v_clean) // (1000 if len(v_clean) == 13 else 1)
                    if 1_500_000_000 <= ts_val < (now_epoch - 60):
                        return True, f"expired_query_param:{key}"

    return False, "not_expired"


def is_valid_media_segment(data: bytes, headers: Optional[Dict[str, str]] = None) -> Tuple[bool, str]:
    if is_empty_or_tiny_response(data, min_bytes=16):
        return False, "empty_or_tiny_segment"

    head_txt = data[:1024].lstrip().decode("utf-8", errors="ignore").lower()
    is_exp, exp_rsn = detect_expired_stream("", head_txt, headers)
    if is_exp:
        return False, exp_rsn

    if any(tok in head_txt for tok in HTML_MARKERS) or head_txt.startswith(("<!doctype html", "<html", "<head", "<body", "{", "<?xml")):
        return False, "segment_is_html_or_text"
    if has_drm(head_txt):
        return False, "drm_protected"

    if is_valid_mpeg_ts_segment(data):
        return True, "valid_mpeg_ts_segment"
    if len(data) >= 8 and data[4:8] in (b"ftyp", b"styp", b"sidx", b"moof", b"moov", b"mdat", b"emsg"):
        return True, "valid_fmp4_segment"
    if len(data) >= 2 and data[0] == 0xFF and (data[1] & 0xF0) == 0xF0:
        return True, "valid_aac_adts_segment"
    if data[:3] == b"ID3" or data[:4] in (b"OggS", b"\x1a\x45\xdf\xa3"):
        return True, "valid_media_container"

    non_ascii = sum(1 for b in data[:512] if b >= 0x80)
    if non_ascii >= max(16, len(data[:512]) // 8):
        return True, "valid_binary_media_chunk"

    return False, "invalid_media_segment"


def validate_hls_manifest(manifest_text: str) -> Tuple[bool, str]:
    if not manifest_text or not manifest_text.strip():
        return False, "empty_hls_manifest"
    low = manifest_text.lower()
    if "#extm3u" not in low:
        return False, "missing_extm3u"
    if has_drm(low):
        return False, "drm_protected"
    if "#ext-x-endlist" in low and "#ext-x-media-sequence" not in low:
        return False, "hls_vod_not_live"
    if not any(tag in low for tag in ("#extinf:", "#ext-x-stream-inf:", "#ext-x-targetduration:", "#ext-x-media:")):
        return False, "malformed_hls_manifest"
    return True, "valid_hls_manifest"


def verify_hls(manifest_text: str, manifest_url: str, depth: int = 0) -> Tuple[bool, str]:
    valid_manifest, m_reason = validate_hls_manifest(manifest_text)
    if not valid_manifest:
        return False, m_reason

    variants: List[str] = []
    segments: List[str] = []
    next_is_variant = False

    for raw_line in (manifest_text or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            if line.upper().startswith("#EXT-X-STREAM-INF"):
                next_is_variant = True
            elif line.upper().startswith("#EXT-X-MAP:"):
                m = re.search(r'URI=(?:"([^"]+)"|\'([^\']+)\'|([^\s,]+))', line, re.I)
                if m:
                    u = clean_url(m.group(1) or m.group(2) or m.group(3) or "", manifest_url)
                    if u and u not in segments:
                        segments.append(u)
            continue

        u = clean_url(line, manifest_url)
        if not u:
            next_is_variant = False
            continue
        parsed_u = safe_urlparse(u)
        if next_is_variant or (parsed_u and parsed_u.path.lower().endswith(".m3u8")):
            if u not in variants:
                variants.append(u)
        else:
            if u not in segments:
                segments.append(u)
        next_is_variant = False

    for seg in segments[:3]:
        st, hdrs, seg_bytes, _ = http_get(seg, max_bytes=65536, timeout=min(HTTP_TIMEOUT, 6.0), referer=manifest_url)
        if st in (200, 206) and not is_empty_or_tiny_response(seg_bytes, min_bytes=16):
            ok_seg, seg_rsn = is_valid_media_segment(seg_bytes, hdrs)
            if ok_seg:
                return True, f"verified_hls_segment:{seg_rsn}"

    if depth < 2:
        for var in variants[:3]:
            st, hdrs, var_bytes, final_var = http_get(var, max_bytes=262144, timeout=HTTP_TIMEOUT, referer=manifest_url)
            if st in (200, 206) and not is_empty_or_tiny_response(var_bytes, min_bytes=16):
                var_txt = var_bytes.decode("utf-8", errors="ignore")
                is_exp, _ = detect_expired_stream(final_var or var, var_txt, hdrs)
                if is_exp or has_drm(var_txt):
                    continue
                if "#extm3u" in var_txt.lower():
                    ok, rsn = verify_hls(var_txt, final_var or var, depth=depth + 1)
                    if ok:
                        return True, f"verified_hls_variant:{rsn}"
                else:
                    ok_seg, seg_rsn = is_valid_media_segment(var_bytes, hdrs)
                    if ok_seg:
                        return True, f"verified_hls_variant_media:{seg_rsn}"

    return False, "hls_no_playable_segment"


def verify_dash(mpd_text: str, mpd_url: str) -> Tuple[bool, str]:
    low = (mpd_text or "").lower()
    if "<mpd" not in low:
        return False, "invalid_dash_manifest"
    if has_drm(low):
        return False, "drm_protected"
    if 'type="static"' in low or "type='static'" in low:
        return False, "dash_static_vod"

    try:
        clean_xml = re.sub(r'\sxmlns(?:[:\w-]+)?="[^"]+"', "", mpd_text, count=12)
        root = ET.fromstring(clean_xml)
    except Exception:
        return False, "dash_xml_error"

    seg_urls: List[str] = []
    for rep in root.findall(".//Representation"):
        tmpl = rep.find("SegmentTemplate")
        if tmpl is not None:
            start_num = int(tmpl.attrib.get("startNumber") or 1)
            rep_id = rep.attrib.get("id", "1")
            bw = rep.attrib.get("bandwidth", "1000000")
            for attr in ("initialization", "media"):
                pat = tmpl.attrib.get(attr, "")
                if pat:
                    exp = pat.replace("$RepresentationID$", rep_id).replace("$Bandwidth$", bw)
                    exp = re.sub(
                        r"\$Number(?:%0(\d+)d)?\$",
                        lambda m: f"{start_num:0{int(m.group(1) or 1)}d}",
                        exp,
                    )
                    u = clean_url(exp.replace("$$", "$"), mpd_url)
                    if u and u not in seg_urls:
                        seg_urls.append(u)
        if len(seg_urls) >= 3:
            break

    for seg in seg_urls[:3]:
        st, hdrs, seg_bytes, _ = http_get(seg, max_bytes=65536, timeout=min(HTTP_TIMEOUT, 6.0), referer=mpd_url)
        if st in (200, 206) and not is_empty_or_tiny_response(seg_bytes, min_bytes=16):
            ok_seg, _ = is_valid_media_segment(seg_bytes, hdrs)
            if ok_seg:
                return True, "verified_dash_segment"

    return False, "dash_segment_failed"


def stage_playability_check(
    final_url: str,
    headers: Dict[str, str],
    data: bytes,
    stream_kind: str,
    manifest_text: str,
) -> Tuple[bool, str]:
    txt = manifest_text or data.decode("utf-8", errors="ignore")
    low = txt.lstrip().lower()

    if any(tok in low[:2048] for tok in HTML_MARKERS) or low.startswith(("<!doctype html", "<html", "<head", "<body", "<script", "<form")):
        return False, "html_error_or_login_page"

    is_exp, exp_rsn = detect_expired_stream(final_url, txt, headers)
    if is_exp:
        return False, exp_rsn

    if has_drm(txt):
        return False, "drm_protected"

    if stream_kind == "hls":
        return verify_hls(txt, final_url)
    if stream_kind == "dash":
        return verify_dash(txt, final_url)
    if stream_kind == "ts":
        ok = is_valid_mpeg_ts_segment(data)
        return ok, "verified_mpeg_ts" if ok else "invalid_ts_segment"

    return is_valid_media_segment(data, headers)


# =====================================================================
# STAGE 6: CHANNEL IDENTIFICATION
# =====================================================================
def _infer_name(url: str, fallback: str = "Channel") -> str:
    parsed = safe_urlparse(url)
    stem = Path(parsed.path).stem if parsed else ""
    cleaned = re.sub(r"[_-]+", " ", stem).strip()
    if cleaned and cleaned.lower() not in ("index", "playlist", "master", "live", "stream", "chunklist"):
        return cleaned.title()
    host = ((parsed.hostname or fallback) if parsed else fallback).split(".")[0]
    return f"{fallback} ({host})"


def stage_channel_identification(raw_name: str, final_url: str) -> str:
    name = re.sub(r"\s+", " ", str(raw_name or "")).strip()
    if not name or name.lower() in ("unknown", "unnamed", "channel", "live", "stream", "playlist", "index"):
        name = _infer_name(final_url, "Channel")
    return name


# =====================================================================
# STAGE 7: CATEGORY CLASSIFICATION
# =====================================================================
def classify_hierarchical_category(
    channel_name: str,
    raw_group: str = "",
    stream_url: str = "",
) -> str:
    name_l = (channel_name or "").lower()
    grp_l = (raw_group or "").lower()
    url_l = (stream_url or "").lower()
    blob = f" {name_l} {grp_l} "

    def has_any(patterns: Tuple[str, ...]) -> bool:
        return any(re.search(p, blob) for p in patterns)

    kids_pats = (
        r"\bkids?\b", r"\bcartoon\b", r"\banime\b", r"\btoon\b", r"\bnick\b",
        r"\bdisney\b", r"\bpogo\b", r"\bcbeebies\b", r"\bboomerang\b",
        r"\bchild", r"\bjunior\b", r"\bbaby\b",
    )
    if has_any(kids_pats):
        return "Kids & Cartoon"

    sports_pats = (
        r"\bsports?\b", r"\bcricket\b", r"\bfootball\b", r"\bsoccer\b",
        r"\bt\s*sports\b", r"\bespn\b", r"\bstar\s*sports\b", r"\bsony\s*ten\b",
        r"\bsony\s*six\b", r"\bfight\b", r"\bwwe\b", r"\bufc\b", r"\bgolf\b",
        r"\btennis\b", r"\bracing\b", r"\bmotorsport\b", r"\barena\b",
    )
    if has_any(sports_pats):
        return "Sports"

    informative_pats = (
        r"\bdocumentary\b", r"\bdocu\b", r"\bhistory\b", r"\bscience\b",
        r"\bnature\b", r"\bdiscovery\b", r"\bnat\s*geo\b", r"\bnational\s*geographic\b",
        r"\banimal\s*planet\b", r"\btravel\b", r"\beducation\b", r"\blearn\b",
        r"\bcooking\b", r"\bfood\b", r"\bhealth\b", r"\bbbc\s*earth\b",
    )
    if has_any(informative_pats):
        return "Informative"

    movie_pats = (
        r"\bmovies?\b", r"\bcinema\b", r"\bfilm[s]?\b", r"\bbollywood\b",
        r"\bhollywood\b", r"\btollywood\b", r"\bflix\b", r"\btheatre\b", r"\btheater\b",
    )
    music_pats = (
        r"\bmusic\b", r"\bsongs?\b", r"\bmasti\b", r"\b9xm\b", r"\bmtv\b",
        r"\bvh1\b", r"\bhits\b", r"\bradio\b", r"\bgaana\b", r"\bbeats\b",
    )
    news_pats = (
        r"\bnews\b", r"\bsomoy\b", r"\bjamuna\b", r"\bekattor\b", r"\bdbc\b",
        r"\bindependent\b", r"\b71\b", r"\bbbc\b", r"\bcnn\b", r"\bal\s*jazeera\b",
        r"\bwion\b", r"\baaj\s*tak\b", r"\bindia\s*tv\b", r"\brepublic\b", r"\babp\b",
        r"\bndtv\b", r"\bcnbc\b", r"\bsky\s*news\b", r"\bfrench\s*24\b", r"\bdw\b",
    )

    is_movie = has_any(movie_pats)
    is_music = has_any(music_pats)
    is_news = has_any(news_pats)

    bd_pats = (
        r"\bbangladesh\b", r"\bbd\b", r"\bbtv\b", r"\bntv\b", r"\brtv\b",
        r"\batn\b", r"\bchannel\s*i\b", r"\bchannel\s*24\b", r"\bnews\s*24\b",
        r"\bmaasranga\b", r"\bdeepto\b", r"\bboishakhi\b", r"\bdesh\s*tv\b",
        r"\bnagorik\b", r"\bmy\s*tv\b", r"\bbijoy\b", r"\bgaaan\b", r"\bgaan\b",
        r"\bduronto\b", r"\bbanglavision\b", r"\bsomoy\b", r"\bjamuna\b",
        r"\bekattor\b", r"\bdbc\b", r"\bindependent\b", r"\bbgd\b",
    )
    india_pats = (
        r"\bindia\b", r"\bindian\b", r"\bhindi\b", r"\bkolkata\b", r"\bbengali\b",
        r"\bstar\s*jalsha\b", r"\bzee\s*bangla\b", r"\bcolors\s*bangla\b",
        r"\bsun\s*bangla\b", r"\bsony\s*aath\b", r"\bjalsha\s*movies\b",
        r"\bzee\s*cinema\b", r"\bstar\s*gold\b", r"\bcolors\b", r"\bzee\s*tv\b",
        r"\bsony\s*sab\b", r"\bstar\s*plus\b", r"\b&tv\b", r"\b9xm\b", r"\bmasti\b",
        r"\baaj\s*tak\b", r"\babp\b", r"\bndtv\b", r"\brepublic\b", r"\btamil\b",
        r"\btelugu\b", r"\bmarathi\b", r"\bpunjabi\b", r"\bmalayalam\b", r"\bkannada\b",
    )
    hindi_pats = (
        r"\bhindi\b", r"\bbollywood\b", r"\bzee\s*cinema\b", r"\bstar\s*gold\b",
        r"\b&pictures\b", r"\bb4u\s*movies\b", r"\bmovies\s*now\b", r"\b9xm\b",
        r"\bmasti\b", r"\bzinc\b", r"\bmtv\s*beats\b",
    )

    is_bd = has_any(bd_pats) or "/bd" in url_l or "/bgd" in url_l
    is_india = has_any(india_pats) or "/in" in url_l or "/ind" in url_l
    is_hindi = has_any(hindi_pats)

    if is_bd:
        if is_news:
            return "Bangladesh / News"
        if is_movie:
            return "Bangladesh / Movies"
        if is_music:
            return "Bangladesh / Music"
        return "Bangladesh / Entertainment"

    if is_india or is_hindi:
        if is_hindi and is_movie:
            return "India / Hindi Movies"
        if is_hindi and is_music:
            return "India / Hindi Music"
        if is_movie and ("hindi" in blob or "bollywood" in blob):
            return "India / Hindi Movies"
        if is_music and ("hindi" in blob or "masti" in blob or "9xm" in blob):
            return "India / Hindi Music"
        if is_news:
            return "India / News"
        if is_movie:
            return "India / Hindi Movies"
        if is_music:
            return "India / Hindi Music"
        return "India / Entertainment"

    if is_movie:
        return "English / Movies"
    if is_music:
        return "English / Music"
    if is_news:
        return "English / News"
    return "English / Entertainment"


# =====================================================================
# UNIFIED 8-STAGE VERIFICATION & APPROVAL RUNNER PER CANDIDATE
# =====================================================================
def evaluate_candidate_pipeline(item: Dict[str, str]) -> Tuple[bool, Optional[Dict[str, Any]], str]:
    raw_url = item.get("url", "")
    url_ok, valid_url, url_rsn = stage_url_validation(raw_url)
    if not url_ok:
        return False, None, f"stage_url_validation:{url_rsn}"

    acc_ok, hdrs, data, final_url, latency_ms, acc_rsn = stage_accessibility_check(valid_url)
    if not acc_ok:
        return False, None, f"stage_accessibility:{acc_rsn}"

    stream_kind, manifest_txt = stage_stream_type_detection(final_url, hdrs, data)

    play_ok, play_rsn = stage_playability_check(final_url, hdrs, data, stream_kind, manifest_txt)
    if not play_ok:
        return False, None, f"stage_playability:{play_rsn}"

    channel_name = stage_channel_identification(item.get("name", ""), final_url)
    channel_group = classify_hierarchical_category(channel_name, item.get("group", ""), final_url)

    approved_channel = {
        "name": channel_name,
        "group": channel_group,
        "url": valid_url,
        "final_url": final_url,
        "kind": stream_kind,
        "reason": play_rsn,
        "latency_ms": latency_ms,
        "source_url": item.get("source_url", ""),
        "status": "APPROVED_CHANNEL",
    }
    return True, approved_channel, f"approved:{play_rsn}"


def _parse_m3u_feed_items(feed_url: str, default_group: str = "Bangla") -> Tuple[bool, List[Dict[str, str]], str]:
    st, hdrs, data, final_url = http_get(feed_url, max_bytes=2_000_000, timeout=HTTP_TIMEOUT)
    if st not in (200, 206):
        return False, [], f"http_{st}" if st else "network_error"
    if is_empty_or_tiny_response(data, min_bytes=7):
        return False, [], "empty_feed"
    txt = data.decode("utf-8", errors="ignore")
    if "#extm3u" not in txt.lower():
        return False, [], "not_m3u_playlist"
    is_exp, exp_rsn = detect_expired_stream(final_url or feed_url, txt, hdrs)
    if is_exp:
        return False, [], exp_rsn
    if has_drm(txt):
        return False, [], "drm_protected"

    items: List[Dict[str, str]] = []
    pending_name = ""
    pending_group = default_group
    for raw_line in txt.splitlines():
        line = raw_line.strip()
        if not line or line.upper().startswith("#EXTM3U"):
            continue
        if line.upper().startswith("#EXTINF"):
            if "," in line:
                pending_name = line.split(",", 1)[1].strip()
            m_grp = re.search(r'group-title=(?:"([^"]*)"|\'([^\']*)\')', line, re.I)
            if m_grp:
                pending_group = (m_grp.group(1) if m_grp.group(1) is not None else m_grp.group(2) or default_group).strip()
            continue
        if line.startswith("#"):
            continue
        u = clean_url(line, final_url or feed_url)
        if u:
            items.append({
                "name": pending_name,
                "group": pending_group or default_group,
                "url": u,
                "source_url": feed_url,
                "source_type": "playlist",
            })
            pending_name = ""
            pending_group = default_group
    return True, items, "feed_ok"


def _extract_json_stream_items(obj: Any, base_url: str, out: List[Tuple[str, str, str]]) -> None:
    if isinstance(obj, list):
        for item in obj:
            _extract_json_stream_items(item, base_url, out)
    elif isinstance(obj, dict):
        name = str(obj.get("name") or obj.get("title") or obj.get("tvg_name") or obj.get("channel_name") or "").strip()
        group = str(obj.get("group") or obj.get("category") or obj.get("group_title") or "JSON API").strip()
        for key in ("url", "stream_url", "m3u8", "hls", "mpd", "ts", "link", "play_url"):
            val = obj.get(key)
            if isinstance(val, str):
                u = clean_url(val, base_url)
                if u:
                    out.append((name, group, u))
        for val in obj.values():
            if isinstance(val, (dict, list)):
                _extract_json_stream_items(val, base_url, out)


def _parse_json_api_items(api_url: str, default_group: str = "JSON API") -> Tuple[bool, List[Dict[str, str]], str]:
    st, hdrs, data, final_url = http_get(api_url, max_bytes=2_000_000, timeout=HTTP_TIMEOUT)
    if st not in (200, 206):
        return False, [], f"http_{st}" if st else "network_error"
    if is_empty_or_tiny_response(data, min_bytes=2):
        return False, [], "empty_json_api"
    txt = data.decode("utf-8", errors="ignore")
    is_exp, exp_rsn = detect_expired_stream(final_url or api_url, txt, hdrs)
    if is_exp:
        return False, [], exp_rsn

    raw_hits: List[Tuple[str, str, str]] = []
    try:
        parsed = json.loads(txt)
        _extract_json_stream_items(parsed, final_url or api_url, raw_hits)
    except Exception:
        for m in URL_RE.findall(txt):
            u = clean_url(m, final_url or api_url)
            if u and any(ext in u.lower() for ext in (".m3u8", ".mpd", ".ts")):
                raw_hits.append(("", default_group, u))

    items: List[Dict[str, str]] = []
    seen: Set[str] = set()
    for name, grp, u in raw_hits:
        if u not in seen:
            seen.add(u)
            items.append({
                "name": name,
                "group": grp or default_group,
                "url": u,
                "source_url": api_url,
                "source_type": "json_api_stream",
            })
    return True, items, "json_api_ok"


def update_long_term_source_history(
    current_metrics: Dict[str, Dict[str, Any]],
    failure_state: Dict[str, Any],
    now_ts: int,
) -> Dict[str, Any]:
    prev_hist = load_json_dict(SOURCE_HISTORY_JSON)
    hist_sources: Dict[str, Dict[str, Any]] = {}
    if isinstance(prev_hist.get("sources"), dict):
        for k, v in prev_hist["sources"].items():
            if isinstance(v, dict):
                hist_sources[k] = dict(v)

    f_sources = failure_state.get("sources") if isinstance(failure_state.get("sources"), dict) else {}

    for src_u, m in current_metrics.items():
        old = hist_sources.get(src_u, {})
        runs = int(old.get("runs", 0)) + 1
        total_playable = int(old.get("total_playable", 0)) + int(m.get("playable_streams", 0))
        total_extracted = int(old.get("total_extracted", 0)) + int(m.get("extracted_urls", 0))
        prev_trust = float(old.get("trust_score", 50.0))

        playable_now = int(m.get("playable_streams", 0))
        feed_ok_now = bool(m.get("feed_ok", False))
        f_rec = f_sources.get(src_u) if isinstance(f_sources.get(src_u), dict) else {}
        rec_count = int(f_rec.get("recovery_count", old.get("recovery_count", 0)))

        if playable_now > 0:
            delta = min(22.0, 5.0 + playable_now * 0.5)
        elif feed_ok_now:
            delta = -1.0
        else:
            delta = -5.0

        new_trust = round(max(5.0, min(100.0, prev_trust * 0.85 + (prev_trust + delta) * 0.15)), 2)
        hist_sources[src_u] = {
            "source_type": m.get("source_type", old.get("source_type", "unknown")),
            "runs": runs,
            "total_extracted": total_extracted,
            "total_playable": total_playable,
            "last_playable": playable_now,
            "last_feed_ok": feed_ok_now,
            "failure_state": str(f_rec.get("state") or STATE_HEALTHY),
            "recovery_count": rec_count,
            "trust_score": new_trust,
            "last_seen": now_ts,
        }

    out = {
        "updated_at": now_ts,
        "total_tracked_sources": len(hist_sources),
        "sources": hist_sources,
    }
    atomic_write_json(SOURCE_HISTORY_JSON, out)
    return out


# =====================================================================
# STAGE 1: DISCOVERED INGESTION (WITH RETRY SCHEDULE FILTERING)
# =====================================================================
def ingest_discovered_candidates(
    discovery_data: Dict[str, Any],
    synth_data: Dict[str, Any],
    history_data: Dict[str, Any],
    failure_state: Dict[str, Any],
    now_ts: int,
) -> Tuple[List[Dict[str, str]], Dict[str, Dict[str, Any]], Dict[str, Any]]:
    hist_sources = history_data.get("sources") if isinstance(history_data, dict) else {}
    if not isinstance(hist_sources, dict):
        hist_sources = {}

    def src_trust(u: str) -> float:
        rec = hist_sources.get(u)
        return float(rec.get("trust_score", 50.0)) if isinstance(rec, dict) else 50.0

    raw_playlists = sorted(
        {clean_url(str(u)) for u in (discovery_data.get("playlists") or []) if clean_url(str(u))},
        key=src_trust,
        reverse=True,
    )
    raw_direct = sorted(
        {clean_url(str(u)) for u in (discovery_data.get("direct_streams") or []) if clean_url(str(u))},
        key=src_trust,
        reverse=True,
    )
    raw_json_apis = sorted(
        {clean_url(str(u)) for u in (discovery_data.get("json_api_streams") or []) if clean_url(str(u))},
        key=src_trust,
        reverse=True,
    )

    sched_pl = partition_sources_by_schedule(raw_playlists, failure_state, now_ts=now_ts)
    sched_dir = partition_sources_by_schedule(raw_direct, failure_state, now_ts=now_ts)
    sched_api = partition_sources_by_schedule(raw_json_apis, failure_state, now_ts=now_ts)

    schedule_summary = {
        "retry_pending_due": len(sched_pl["retry_pending"]) + len(sched_dir["retry_pending"]) + len(sched_api["retry_pending"]),
        "permanent_recovery_probes": len(sched_pl["recovery_probes"]) + len(sched_dir["recovery_probes"]) + len(sched_api["recovery_probes"]),
        "deferred_temporary": len(sched_pl["deferred_temporary"]) + len(sched_dir["deferred_temporary"]) + len(sched_api["deferred_temporary"]),
        "skipped_permanent": len(sched_pl["skipped_permanent"]) + len(sched_dir["skipped_permanent"]) + len(sched_api["skipped_permanent"]),
    }

    source_metrics: Dict[str, Dict[str, Any]] = {}
    discovered_candidates: List[Dict[str, str]] = []
    seen_urls: Set[str] = set()

    def add_discovered(item: Dict[str, str]) -> None:
        u = item.get("url", "")
        if u and u not in seen_urls:
            seen_urls.add(u)
            discovered_candidates.append(item)

    for p_url in sched_pl["active_sources"][:70]:
        ok, p_items, feed_rsn = _parse_m3u_feed_items(p_url, default_group="Bangla")
        source_metrics[p_url] = {
            "source_type": "playlist",
            "feed_ok": ok,
            "feed_reason": feed_rsn,
            "extracted_urls": len(p_items),
            "playable_streams": 0,
            "allowed_category_matches": 0,
        }
        for it in p_items:
            add_discovered(it)

    for d_url in sched_dir["active_sources"]:
        source_metrics[d_url] = {
            "source_type": "direct_stream",
            "feed_ok": True,
            "feed_reason": "direct_stream_seed",
            "extracted_urls": 1,
            "playable_streams": 0,
            "allowed_category_matches": 0,
        }
        add_discovered({
            "name": "",
            "group": "Direct TS",
            "url": d_url,
            "source_url": d_url,
            "source_type": "direct_stream",
        })

    for j_url in sched_api["active_sources"][:70]:
        ok, j_items, api_rsn = _parse_json_api_items(j_url, default_group="JSON API")
        source_metrics[j_url] = {
            "source_type": "json_api_stream",
            "feed_ok": ok,
            "feed_reason": api_rsn,
            "extracted_urls": len(j_items),
            "playable_streams": 0,
            "allowed_category_matches": 0,
        }
        for it in j_items:
            add_discovered(it)

    endpoints_map = synth_data.get("endpoints") if isinstance(synth_data, dict) else {}
    if isinstance(endpoints_map, dict):
        for ep_url, rec in endpoints_map.items():
            if not isinstance(rec, dict):
                continue
            v_streams = rec.get("verified_streams") or []
            if not isinstance(v_streams, list) or not v_streams:
                continue
            source_metrics.setdefault(
                ep_url,
                {
                    "source_type": "synthesized_ott",
                    "feed_ok": True,
                    "feed_reason": "synthesized_ott_ok",
                    "extracted_urls": len(v_streams),
                    "playable_streams": 0,
                    "allowed_category_matches": 0,
                },
            )
            for vs in v_streams:
                su = clean_url(str(vs.get("url") if isinstance(vs, dict) else vs))
                if su:
                    add_discovered({
                        "name": "",
                        "group": "OTT",
                        "url": su,
                        "source_url": ep_url,
                        "source_type": "synthesized_ott",
                    })

    if LAST_GOOD_PLAYLIST_M3U.exists():
        _, prev_entries = parse_m3u_to_channel_dicts(LAST_GOOD_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore"))
        for pe in prev_entries:
            add_discovered({
                "name": pe.get("name") or "",
                "group": pe.get("group") or "General",
                "url": pe["url"],
                "source_url": str(LAST_GOOD_PLAYLIST_M3U),
                "source_type": "last_good_carryover",
            })

    discovered_candidates.sort(key=lambda it: src_trust(it.get("source_url", "")), reverse=True)
    return discovered_candidates, source_metrics, schedule_summary


def is_allowed_category(group_name: str, allowed_categories: Set[str]) -> bool:
    g_low = (group_name or "").strip().lower()
    if not g_low:
        return True
    if g_low in allowed_categories:
        return True
    return any(cat in g_low for cat in allowed_categories)


def create_pre_update_snapshot(target_m3u: Path, snapshot_dir: Path = SNAPSHOT_DIR) -> Optional[Path]:
    try:
        if not target_m3u.exists():
            return None
        snapshot_dir.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d_%H%M%S", time.gmtime())
        snap_path = snapshot_dir / f"{target_m3u.stem}_{stamp}_{os.getpid()}{target_m3u.suffix}"
        snap_path.write_text(target_m3u.read_text(encoding="utf-8", errors="ignore"), encoding="utf-8")
        snaps = sorted(snapshot_dir.glob(f"{target_m3u.stem}_*{target_m3u.suffix}"))
        for old_snap in snaps[:-15]:
            try:
                old_snap.unlink()
            except Exception:
                pass
        return snap_path
    except Exception as exc:
        log(f"Snapshot creation failed: {exc}")
        return None


def _count_m3u_entries(m3u_text: str) -> int:
    return sum(1 for line in (m3u_text or "").splitlines() if line.strip().startswith("#EXTINF"))


def render_master_m3u(channels: Iterable[Dict[str, Any]]) -> str:
    lines: List[str] = ['#EXTM3U url-tvg="" x-tvg-url="" playlist-name="TestBot Master Playlist"']
    seen: Set[str] = set()
    ordered = sorted(
        list(channels or []),
        key=lambda c: int(c.get("latency_ms", 999999)),
    )
    for ch in ordered:
        if ch.get("status") != "APPROVED_CHANNEL":
            continue
        u = str(ch.get("url") or "").strip()
        if not u or u in seen:
            continue
        seen.add(u)
        name = stage_channel_identification(str(ch.get("name") or ""), u)
        group = classify_hierarchical_category(name, str(ch.get("group") or ""), u)
        kind = str(ch.get("kind") or "stream").strip()
        lat = int(ch.get("latency_ms", 999999))
        lines.append(f'#EXTINF:-1 group-title="{group}" tvg-type="{kind}" tvg-latency="{lat}",{name}')
        lines.append(u)
    return "\n".join(lines) + "\n"


def normalize_channel_key(name: str) -> str:
    s = str(name or "").strip().lower()
    s = s.replace("&", " and ")
    s = re.sub(r"\[[^\]]*\]|\([^\)]*\)", " ", s)
    s = re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def normalize_core_channel_key(name: str) -> str:
    s = normalize_channel_key(name)
    s = re.sub(r"\b(hd|fhd|uhd|4k|sd|hevc|h264|h265|live|bd|in|bengali|tv|channel)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("ekushy", "ekushey")
    s = s.replace("bangla vision", "banglavision")
    if s == "i":
        s = "1"
    return s


def normalize_url_key(url: str) -> str:
    u = str(url or "").strip()
    if not u:
        return ""
    parsed = safe_urlparse(u)
    if not parsed:
        return u.lower()
    path = re.sub(r"/+", "/", parsed.path)
    return urllib.parse.urlunparse((parsed.scheme.lower(), parsed.netloc.lower(), path, "", parsed.query, ""))


def parse_m3u_to_channel_dicts(
    m3u_text: str,
    latency_lookup: Optional[Dict[str, int]] = None,
) -> Tuple[str, List[Dict[str, Any]]]:
    header = '#EXTM3U url-tvg="" x-tvg-url=""'
    items: List[Dict[str, Any]] = []
    pending_extinf = ""
    lat_map = latency_lookup or {}

    for raw_line in (m3u_text or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.upper().startswith("#EXTM3U"):
            header = line
            continue
        if line.upper().startswith("#EXTINF"):
            pending_extinf = line
            continue
        if line.startswith("#"):
            continue

        url = line
        if not url.startswith(("http://", "https://", "rtmp://", "rtsp://")):
            pending_extinf = ""
            continue

        m_tvg = re.search(r'tvg-name=(?:"([^"]*)"|\'([^\']*)\')', pending_extinf, re.I)
        tvg_name = (m_tvg.group(1) if m_tvg and m_tvg.group(1) is not None else (m_tvg.group(2) if m_tvg else "")).strip()
        after_comma = pending_extinf.split(",", 1)[1].strip() if "," in pending_extinf else ""
        name = stage_channel_identification(tvg_name or after_comma, url)

        m_grp = re.search(r'group-title=(?:"([^"]*)"|\'([^\']*)\')', pending_extinf, re.I)
        raw_group = ((m_grp.group(1) if m_grp and m_grp.group(1) is not None else (m_grp.group(2) if m_grp else "")) or "").strip()
        group = classify_hierarchical_category(name, raw_group, url)

        norm_u = normalize_url_key(url)
        lat_ms = int(lat_map.get(url, lat_map.get(norm_u, -1)))
        if lat_ms < 0:
            m_lat = re.search(r'tvg-latency=(?:"(\d+)"|\'(\d+)\'|(\d+))', pending_extinf, re.I)
            if m_lat:
                raw_lat = m_lat.group(1) or m_lat.group(2) or m_lat.group(3) or "999999"
                try:
                    lat_ms = int(raw_lat)
                except ValueError:
                    lat_ms = 999999
            else:
                lat_ms = 999999

        if pending_extinf:
            if re.search(r'group-title=(?:"[^"]*"|\'[^\']*\')', pending_extinf, re.I):
                extinf = re.sub(
                    r'(group-title=)(?:"[^"]*"|\'[^\']*\')',
                    rf'\1"{group}"',
                    pending_extinf,
                    count=1,
                    flags=re.I,
                )
            else:
                extinf = pending_extinf.replace("#EXTINF:-1", f'#EXTINF:-1 group-title="{group}"', 1)
        else:
            extinf = f'#EXTINF:-1 group-title="{group}",{name}'

        items.append({
            "name": name,
            "norm_name": normalize_channel_key(name),
            "core_name": normalize_core_channel_key(name),
            "group": group,
            "url": url,
            "norm_url": norm_u,
            "extinf": extinf,
            "latency_ms": lat_ms,
        })
        pending_extinf = ""

    return header, items


def load_custom_top_channels(
    explicit_names: Optional[Iterable[str]] = None,
    txt_path: Path = CUSTOM_CHANNELS_TXT,
    json_path: Path = CUSTOM_CHANNELS_JSON,
) -> List[str]:
    raw_names: List[str] = []
    if explicit_names is not None:
        raw_names.extend([str(n or "").strip() for n in explicit_names if str(n or "").strip()])
    else:
        env_top = os.getenv("CUSTOM_TOP_CHANNELS", "").strip()
        if env_top:
            for part in re.split(r"[,\n;]+", env_top):
                cleaned = part.strip()
                if cleaned and not cleaned.startswith("#"):
                    raw_names.append(cleaned)
        elif txt_path.exists():
            try:
                content = txt_path.read_text(encoding="utf-8-sig", errors="ignore")
                for line in content.splitlines():
                    cleaned = line.strip()
                    if cleaned and not cleaned.startswith("#"):
                        raw_names.append(cleaned)
            except Exception as exc:
                log(f"Failed loading {txt_path}: {exc}")
        elif json_path.exists():
            try:
                data = json.loads(json_path.read_text(encoding="utf-8-sig"))
                if isinstance(data, list):
                    for row in data:
                        nm = row.get("name") if isinstance(row, dict) else row
                        if str(nm or "").strip():
                            raw_names.append(str(nm).strip())
                elif isinstance(data, dict):
                    for k in ("custom_channels", "top_channels", "channels"):
                        arr = data.get(k)
                        if isinstance(arr, list):
                            for row in arr:
                                nm = row.get("name") if isinstance(row, dict) else row
                                if str(nm or "").strip():
                                    raw_names.append(str(nm).strip())
            except Exception as exc:
                log(f"Failed loading {json_path}: {exc}")

    if not raw_names:
        raw_names = list(DEFAULT_CUSTOM_TOP_CHANNELS)

    ordered: List[str] = []
    seen_exact: Set[str] = set()
    for nm in raw_names:
        k = normalize_channel_key(nm)
        if k and k not in seen_exact:
            seen_exact.add(k)
            ordered.append(nm)
    return ordered


def _matches_priority_name(entry: Dict[str, Any], raw_target: str) -> bool:
    target_norm = normalize_channel_key(raw_target)
    target_core = normalize_core_channel_key(raw_target)
    entry_norm = entry.get("norm_name") or normalize_channel_key(entry.get("name", ""))
    entry_core = entry.get("core_name") or normalize_core_channel_key(entry.get("name", ""))

    if not entry_norm and not entry_core:
        return False
    if target_norm and (
        entry_norm == target_norm
        or re.search(rf"(?:^|\s){re.escape(target_norm)}(?:\s|$)", entry_norm)
    ):
        return True
    if target_core and (
        entry_core == target_core
        or re.search(rf"(?:^|\s){re.escape(target_core)}(?:\s|$)", entry_core)
    ):
        return True
    return False


def build_custom_priority_playlist(
    base_m3u_text: str,
    custom_top_names: Optional[Iterable[str]] = None,
    output_path: Path = CUSTOM_PLAYLIST_M3U,
    dedup_by_name: bool = True,
    latency_lookup: Optional[Dict[str, int]] = None,
) -> Dict[str, int]:
    header, entries = parse_m3u_to_channel_dicts(base_m3u_text, latency_lookup=latency_lookup)
    entries_sorted = sorted(entries, key=lambda c: int(c.get("latency_ms", 999999)))
    priority_names = load_custom_top_channels(custom_top_names)

    seen_urls: Set[str] = set()
    seen_names: Set[str] = set()
    final_channels: List[Dict[str, Any]] = []

    top_added = 0
    rest_added = 0
    skipped_dups = 0

    def _register_keys(ch: Dict[str, Any]) -> None:
        u_key = ch.get("norm_url") or normalize_url_key(ch.get("url", ""))
        n_key = ch.get("norm_name") or normalize_channel_key(ch.get("name", ""))
        c_key = ch.get("core_name") or normalize_core_channel_key(ch.get("name", ""))
        if u_key:
            seen_urls.add(u_key)
        for k in (n_key, c_key):
            if k:
                seen_names.add(k)

    def _is_already_used(ch: Dict[str, Any]) -> bool:
        u_key = ch.get("norm_url") or normalize_url_key(ch.get("url", ""))
        n_key = ch.get("norm_name") or normalize_channel_key(ch.get("name", ""))
        c_key = ch.get("core_name") or normalize_core_channel_key(ch.get("name", ""))
        if not u_key or u_key in seen_urls:
            return True
        if dedup_by_name and ((n_key and n_key in seen_names) or (c_key and c_key in seen_names)):
            return True
        return False

    for raw_target in priority_names:
        matched_candidates = [
            ch for ch in entries_sorted
            if _matches_priority_name(ch, raw_target) and not _is_already_used(ch)
        ]
        if matched_candidates:
            best_ch = min(matched_candidates, key=lambda c: int(c.get("latency_ms", 999999)))
            _register_keys(best_ch)
            final_channels.append(best_ch)
            top_added += 1
            for extra in matched_candidates:
                if extra is not best_ch:
                    skipped_dups += 1

    for ch in entries_sorted:
        if _is_already_used(ch):
            skipped_dups += 1
            continue
        _register_keys(ch)
        final_channels.append(ch)
        rest_added += 1

    if final_channels:
        out_lines: List[str] = [header]
        for ch in final_channels:
            out_lines.append(
                str(ch.get("extinf") or f'#EXTINF:-1 group-title="{ch.get("group", "General")}",{ch.get("name", "Channel")}')
            )
            out_lines.append(str(ch["url"]))
        atomic_write_text(output_path, "\n".join(out_lines) + "\n")

    stats = {
        "total": len(final_channels),
        "top_custom": top_added,
        "main_rest": rest_added,
        "duplicates_skipped": skipped_dups,
    }
    log(
        f"Clean Custom playlist -> {output_path}: total={stats['total']} "
        f"(top_custom={top_added}/{len(priority_names)}, main_rest={rest_added}, dups_or_backups_skipped={skipped_dups})"
    )
    return stats


def run_auto_update(custom_top_names: Optional[Iterable[str]] = None) -> int:
    now_ts = int(time.time())
    discovery_data = load_json_dict(DISCOVERED_SOURCES_JSON)
    synth_data = load_json_dict(SYNTH_ENDPOINTS_JSON)
    history_data = load_json_dict(SOURCE_HISTORY_JSON)
    failure_state = load_failure_state(FAILURE_STATE_JSON)
    prev_total_recoveries = int((failure_state.get("recovery_stats") or {}).get("total_recoveries", 0))

    # Stage 1: DISCOVERED (filtered by Retry Schedule)
    discovered_candidates, source_health, schedule_summary = ingest_discovered_candidates(
        discovery_data, synth_data, history_data, failure_state, now_ts
    )
    probe_slice = discovered_candidates[:MAX_VERIFY_STREAMS]

    # Stages 2 -> 8: URL VALIDATION -> ACCESSIBILITY -> STREAM TYPE -> PLAYABILITY -> ID -> CATEGORY -> APPROVED
    pipeline_results: Dict[str, Tuple[bool, Optional[Dict[str, Any]], str]] = {}
    stage_reject_counts: Dict[str, int] = {}

    if probe_slice:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            fmap = {pool.submit(evaluate_candidate_pipeline, item): item["url"] for item in probe_slice}
            for fut in as_completed(fmap):
                u = fmap[fut]
                try:
                    pipeline_results[u] = fut.result()
                except Exception as exc:
                    pipeline_results[u] = (False, None, f"pipeline_error:{type(exc).__name__}")

    approved_channels: List[Dict[str, Any]] = []
    allowed_channels: List[Dict[str, Any]] = []
    seen_approved: Set[str] = set()
    latency_lookup: Dict[str, int] = {}

    for item in probe_slice:
        u = item["url"]
        src_u = item.get("source_url", "")
        is_approved, ch_obj, outcome_rsn = pipeline_results.get(u, (False, None, "not_evaluated"))
        if not is_approved or not ch_obj:
            stage_reject_counts[outcome_rsn] = stage_reject_counts.get(outcome_rsn, 0) + 1
            continue

        approved_url = ch_obj["url"]
        if approved_url in seen_approved:
            continue
        seen_approved.add(approved_url)

        lat_ms = int(ch_obj["latency_ms"])
        latency_lookup[approved_url] = lat_ms
        latency_lookup[normalize_url_key(approved_url)] = lat_ms
        approved_channels.append(ch_obj)

        if src_u in source_health:
            source_health[src_u]["playable_streams"] += 1

        if is_allowed_category(ch_obj["group"], DEFAULT_ALLOWED_CATEGORIES):
            allowed_channels.append(ch_obj)
            if src_u in source_health:
                source_health[src_u]["allowed_category_matches"] += 1

    # Update Failure States & Source Recovery Tracking
    for src_u, m in source_health.items():
        if src_u == str(LAST_GOOD_PLAYLIST_M3U):
            continue
        src_ok = bool(m.get("feed_ok", False)) or int(m.get("playable_streams", 0)) > 0
        src_rsn = str(m.get("feed_reason") or ("playable_streams_found" if src_ok else "no_playable_streams"))
        f_rec = record_source_failure_outcome(failure_state, src_u, succeeded=src_ok, reason=src_rsn, now_ts=now_ts)
        m["failure_state"] = f_rec.get("state", STATE_HEALTHY)
        m["recovery_count"] = int(f_rec.get("recovery_count", 0))

    saved_failure_state = save_failure_state(failure_state, FAILURE_STATE_JSON, now_ts=now_ts)
    f_counts = (saved_failure_state.get("summary") or {}).get("counts") or {}
    rec_stats = saved_failure_state.get("recovery_stats") or {}
    recovered_this_run = max(0, int(rec_stats.get("total_recoveries", 0)) - prev_total_recoveries)

    log(
        f"Pipeline Funnel -> discovered={len(discovered_candidates)}, evaluated={len(probe_slice)}, "
        f"approved={len(approved_channels)}, rejected={len(probe_slice) - len(approved_channels)}"
    )
    log(
        f"Failure Mgmt -> retry_pending={f_counts.get(STATE_RETRY_PENDING, 0)}, "
        f"temporary={f_counts.get(STATE_TEMPORARY, 0)}, permanent={f_counts.get(STATE_PERMANENT, 0)}, "
        f"deferred={schedule_summary['deferred_temporary']}, skipped_perm={schedule_summary['skipped_permanent']}, "
        f"recovered_this_run={recovered_this_run} (total_recoveries={rec_stats.get('total_recoveries', 0)})"
    )

    update_long_term_source_history(source_health, saved_failure_state, now_ts)

    health_report = {
        "updated_at": now_ts,
        "guard_stats": {
            "network_failures": GUARD.network_failures,
            "rate_limit_hits": GUARD.rate_limit_hits,
            "blocked_hosts": sorted(GUARD.blocked_hosts),
        },
        "failure_management": saved_failure_state.get("summary") or {},
        "summary": {
            "discovered_candidates": len(discovered_candidates),
            "candidates_evaluated": len(probe_slice),
            "approved_channels": len(approved_channels),
            "allowed_category_matches": len(allowed_channels),
            "rejection_breakdown": dict(sorted(stage_reject_counts.items(), key=lambda x: x[1], reverse=True)),
        },
        "sources": source_health,
    }
    atomic_write_json(SOURCE_HEALTH_JSON, health_report)

    create_pre_update_snapshot(MASTER_PLAYLIST_M3U, SNAPSHOT_DIR)

    final_approved = allowed_channels if allowed_channels else approved_channels
    new_m3u_text = render_master_m3u(final_approved)
    new_count = _count_m3u_entries(new_m3u_text)

    prev_count = (
        _count_m3u_entries(MASTER_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore"))
        if MASTER_PLAYLIST_M3U.exists()
        else 0
    )
    keep_ratio = (new_count / float(prev_count)) if prev_count > 0 else 1.0

    if new_count > 0 and (prev_count == 0 or keep_ratio >= MIN_KEEP_RATIO):
        atomic_write_text(MASTER_PLAYLIST_M3U, new_m3u_text)
        atomic_write_text(LAST_GOOD_PLAYLIST_M3U, new_m3u_text)
        log(
            f"Updated {MASTER_PLAYLIST_M3U} ({new_count} APPROVED channels, keep_ratio={keep_ratio:.2f}) "
            f"and promoted {LAST_GOOD_PLAYLIST_M3U}."
        )
        effective_m3u_text = new_m3u_text
    else:
        log(
            f"Pruner guard triggered: new_count={new_count}, prev_count={prev_count}, "
            f"keep_ratio={keep_ratio:.2f} < {MIN_KEEP_RATIO}. Falling back to last-good playlist."
        )
        if LAST_GOOD_PLAYLIST_M3U.exists():
            effective_m3u_text = LAST_GOOD_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore")
            atomic_write_text(MASTER_PLAYLIST_M3U, effective_m3u_text)
        elif MASTER_PLAYLIST_M3U.exists():
            effective_m3u_text = MASTER_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore")
        else:
            effective_m3u_text = new_m3u_text

    build_custom_priority_playlist(
        base_m3u_text=effective_m3u_text,
        custom_top_names=custom_top_names,
        output_path=CUSTOM_PLAYLIST_M3U,
        dedup_by_name=True,
        latency_lookup=latency_lookup,
    )
    return 0


def main() -> int:
    return run_auto_update()


if __name__ == "__main__":
    raise SystemExit(main())
