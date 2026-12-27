"""
TestBot Unified Auto-Update & Intelligent IPTV Engine (V4.5 - Smart Channel Intelligence)
"""
from __future__ import annotations

import argparse
import difflib
import ipaddress
import json
import os
import re
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import deque
from concurrent.futures import Future, ThreadPoolExecutor, TimeoutError as FuturesTimeoutError, as_completed
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

FAST_PREMIUM_VERIFIED_COUNT = int(os.getenv("FAST_PREMIUM_VERIFIED_COUNT", "349"))
GENERATE_ONLY = os.getenv("GENERATE_ONLY", "").lower() in ("true", "1", "yes")

ARG_PARSER = argparse.ArgumentParser(
    description="TestBot Unified Auto-Update & Intelligent IPTV Engine"
)
ARG_PARSER.add_argument(
    "--batch-size",
    type=int,
    default=int(os.getenv("BATCH_SIZE", "250")),
    help="Number of candidates to verify per run (default: 250, env: BATCH_SIZE)",
)
ARG_PARSER.add_argument(
    "--force",
    action="store_true",
    default=False,
    help="Skip URL cooldown checks and force re-verification of all candidates",
)
ARG_PARSER.add_argument(
    "--generate-only",
    action="store_true",
    default=GENERATE_ONLY,
    help="Skip verification and generate playlists from verified cache only",
)
ARGS, _UNKNOWN_ARGS = ARG_PARSER.parse_known_args()

# Core State & Output Paths
DISCOVERED_SOURCES_JSON = Path(os.getenv("DISCOVERED_SOURCES_JSON", "discovered_sources.json"))
SYNTH_ENDPOINTS_JSON = Path(os.getenv("SYNTH_ENDPOINTS_JSON", "synthesized_endpoints.json"))
SYNTH_VERIFIED_STREAMS_JSON = Path(os.getenv("SYNTH_VERIFIED_STREAMS_JSON", "synthesized_verified_streams.json"))
SOURCE_HEALTH_JSON = Path(os.getenv("SOURCE_HEALTH_JSON", "source_health.json"))
SOURCE_HISTORY_JSON = Path(os.getenv("SOURCE_HISTORY_JSON", "source_history.json"))
SOURCE_INTELLIGENCE_JSON = Path(os.getenv("SOURCE_INTELLIGENCE_JSON", "source_intelligence.json"))
CHANNEL_INTELLIGENCE_JSON = Path(os.getenv("CHANNEL_INTELLIGENCE_JSON", "channel_intelligence.json"))
FAILURE_STATE_JSON = Path(os.getenv("SOURCE_FAILURE_STATE_JSON", "source_failure_state.json"))
RECOVERY_QUEUE_JSON = Path(os.getenv("CHANNEL_RECOVERY_QUEUE_JSON", "channel_recovery_queue.json"))
DISCOVERED_IMPORTED_M3U = Path(os.getenv("DISCOVERED_IMPORTED_M3U", "discovered_imported.m3u"))
PERFORMANCE_HISTORY_JSON = Path(os.getenv("PERFORMANCE_HISTORY_JSON", "performance_history.json"))
PERFORMANCE_DASHBOARD_JSON = Path(os.getenv("PERFORMANCE_DASHBOARD_JSON", "performance_dashboard.json"))
PERFORMANCE_DASHBOARD_MD = Path(os.getenv("PERFORMANCE_DASHBOARD_MD", "dashboard.md"))
DOMAIN_HEADERS_JSON = Path(os.getenv("DOMAIN_HEADERS_JSON", "domain_headers.json"))
ROTATION_STATE_JSON = Path(os.getenv("SOURCE_ROTATION_STATE_JSON", "source_rotation_state.json"))
REGRESSION_REPORT_JSON = Path(os.getenv("REGRESSION_REPORT_JSON", "regression_report.json"))

EXIT_OK = 0
EXIT_REGRESSION_FAILED = 2

REGRESSION_SOFT_CHECKS: Set[str] = {
    c.strip() for c in os.getenv("REGRESSION_SOFT_CHECKS", "").split(",") if c.strip()
}

MASTER_PLAYLIST_M3U = Path(os.getenv("MASTER_PLAYLIST_M3U", "playlist.m3u"))
LAST_GOOD_PLAYLIST_M3U = Path(os.getenv("LAST_GOOD_PLAYLIST_M3U", "playlist.last_good.m3u"))
CUSTOM_PLAYLIST_M3U = Path(os.getenv("CUSTOM_PLAYLIST_M3U", "custom_playlist.m3u"))
ALL_BD_OTT_PLAYLIST_M3U = Path(os.getenv("ALL_BD_OTT_PLAYLIST_M3U", "bd_all_ott_playlist.m3u")).resolve()
CUSTOM_CHANNELS_TXT = Path(os.getenv("CUSTOM_CHANNELS_TXT", "custom_channels.txt"))
CUSTOM_CHANNELS_JSON = Path(os.getenv("CUSTOM_CHANNELS_JSON", "custom_channels.json"))
UNMATCHED_SUGGESTIONS_TXT = Path(os.getenv("UNMATCHED_SUGGESTIONS_TXT", "custom_unmatched_suggestions.txt"))
SNAPSHOT_DIR = Path(os.getenv("SNAPSHOT_DIR", ".pruner_snapshots"))
VERIFY_STATE_JSON = Path(os.getenv("VERIFY_STATE_JSON", "verify_state.json"))
VERIFIED_POOL_JSON = Path(os.getenv("VERIFIED_POOL_JSON", "verified_pool.json"))

# Guardrails & Tuning
MIN_KEEP_RATIO = float(os.getenv("MIN_KEEP_RATIO", "0.75"))
MIN_IDENTITY_KEEP_RATIO = float(os.getenv("MIN_IDENTITY_KEEP_RATIO", "0.70"))
MIN_CATEGORY_KEEP_RATIO = float(os.getenv("MIN_CATEGORY_KEEP_RATIO", "0.65"))
HTTP_TIMEOUT = max(2.0, min(15.0, float(os.getenv("HTTP_TIMEOUT", "3.0"))))
MAX_WORKERS = max(4, min(32, int(os.getenv("UPDATE_WORKERS", "16"))))
MAX_VERIFY_STREAMS = max(20, min(5000, int(os.getenv("MAX_VERIFY_STREAMS", "2000"))))
HOST_FAILURE_THRESHOLD = max(2, int(os.getenv("HOST_FAILURE_THRESHOLD", "4")))
RATE_LIMIT_COOLDOWN_SEC = max(3.0, float(os.getenv("RATE_LIMIT_COOLDOWN_SEC", "10.0")))
MAX_BACKUPS_PER_CHANNEL = max(1, min(9, int(os.getenv("MAX_BACKUPS_PER_CHANNEL", "5"))))
CHANNEL_FAIL_THRESHOLD = max(1, min(10, int(os.getenv("CHANNEL_FAIL_THRESHOLD", "3"))))
MAX_HISTORY_EVENTS_PER_CHANNEL = max(5, int(os.getenv("MAX_HISTORY_EVENTS_PER_CHANNEL", "25")))
MAX_UPTIME_HISTORY_LEN = max(10, min(200, int(os.getenv("MAX_UPTIME_HISTORY_LEN", "50"))))

VERIFIED_POOL_TTL_SEC = max(3600, int(os.getenv("VERIFIED_POOL_TTL_SEC", str(72 * 3600))))
ROTATION_BATCH_SIZE = max(10, int(os.getenv("ROTATION_BATCH_SIZE", "35")))
BATCH_SIZE = max(50, min(500, int(os.getenv("BATCH_SIZE", "250"))))
FAILED_RETEST_QUOTA = max(5, int(os.getenv("FAILED_RETEST_QUOTA", "15")))

NEW_DOMAIN_QUOTA = max(0, int(os.getenv("NEW_DOMAIN_QUOTA", "8")))
STALE_RECHECK_QUOTA = max(0, int(os.getenv("STALE_RECHECK_QUOTA", "10")))
STALE_SOURCE_AGE_SEC = max(3600, int(os.getenv("STALE_SOURCE_AGE_SEC", str(7 * 24 * 3600))))
ROTATION_RESERVED_RATIO = min(0.9, max(0.1, float(os.getenv("ROTATION_RESERVED_RATIO", "0.6"))))
FAIR_PROBE_NEW_RESERVE_RATIO = min(0.8, max(0.0, float(os.getenv("FAIR_PROBE_NEW_RESERVE_RATIO", "0.20"))))
FAIR_PROBE_CARRYOVER_RATIO = min(0.8, max(0.0, float(os.getenv("FAIR_PROBE_CARRYOVER_RATIO", "0.35"))))
FAIR_PROBE_MAX_WEIGHT = max(1, min(8, int(os.getenv("FAIR_PROBE_MAX_WEIGHT", "4"))))

RECENT_VERIFIED_WINDOW_SEC = max(60, int(os.getenv("RECENT_VERIFIED_WINDOW_SEC", str(24 * 3600))))

CONNECT_TIMEOUT = max(1.0, min(6.0, float(os.getenv("CONNECT_TIMEOUT", "1.8"))))
READ_TIMEOUT = max(1.0, min(8.0, float(os.getenv("READ_TIMEOUT", "2.5"))))
TOTAL_TIMEOUT = max(2.0, min(12.0, float(os.getenv("TOTAL_TIMEOUT", "4.0"))))
MAX_PIPELINE_RUNTIME_SEC = max(120, min(1680, int(os.getenv("MAX_PIPELINE_RUNTIME_SEC", "1200"))))
MAX_RETRIES = max(0, min(3, int(os.getenv("MAX_RETRIES", "1"))))
RETRY_CODES = {int(c) for c in os.getenv("RETRY_CODES", "429,502,503,504").split(",") if c.strip()}
DEFAULT_MAX_WORKERS = max(4, min(50, int(os.getenv("UPDATE_WORKERS", "16"))))

FAST_PREMIUM_BRANDS: Set[str] = {
    "pluto tv", "tubi", "roku channel", "samsung tv plus", "viacom", "cbs news",
    "nbc news now", "abc news live", "fox soul", "stirr", "xumo", "peacock",
    "crackle", "pbs", "pbs kids", "weather channel", "newsmax", "newsy",
    "bloomberg", "cnbc", "msnbc", "cnn", "fox news", "abc news",
    "sky news", "euronews", "france 24", "dw", "rt", "al jazeera", "bbc",
    "rakuten tv", "viki", "crunchyroll", "funimation", "hidive", "retrocrush",
    "asiancrush", "midnight pulp", "con tv", "comet tv", "charge tv", "grit",
    "court tv", "true crime network", "quest", "this tv", "light tv", "buzzr",
    "get tv", "heroes & icons", "start tv", "movies!", "decaled", "bounce",
    "laff", "court tv mystery", "ion", "ion mystery", "ion plus", "defy tv",
    "scripps news", "true real", "discovery", "hgtv",
    "food network", "travel channel", "animal planet", "tlc", "investigation discovery",
    "motor trend", "science channel", "destination america", "american heroes channel",
    "cooking channel", "diy network", "great american country", "magnolia network",
    "own", "oxygen", "syfy", "usa", "e!", "bravo", "golf channel",
    "olympic channel", "nfl network", "nbc sports", "pac-12 network", "big ten network",
    "sec network", "acc network", "espn", "espn2", "espn3", "espnu", "espnews",
    "espn deportes", "longhorn network",
}

FAST_PREMIUM_CRITERIA = os.getenv(
    "FAST_PREMIUM_CRITERIA",
    "Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list",
)

STATE_TEMPORARY = "temporary_failure"
STATE_PERMANENT = "permanent_failure"
STATE_RETRY_PENDING = "retry_pending"
STATE_HEALTHY = "healthy"

TEMP_RETRY_BACKOFF_SEC: Tuple[int, ...] = (
    15 * 60,
    60 * 60,
    6 * 60 * 60,
    24 * 60 * 60,
    72 * 60 * 60,
)
MAX_TEMP_FAILURES_BEFORE_PERMANENT = max(2, int(os.getenv("MAX_TEMP_FAILURES_BEFORE_PERMANENT", "5")))
PERMANENT_RECOVERY_PROBE_INTERVAL_SEC = max(3600, int(os.getenv("PERMANENT_RECOVERY_PROBE_INTERVAL_SEC", str(7 * 24 * 3600))))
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

MULTI_SOURCE_SEEDS: Dict[str, List[str]] = {
    "public_playlist_indexes": [
        "https://iptv-org.github.io/iptv/index.m3u",
        "https://iptv-org.github.io/iptv/countries/bd.m3u",
        "https://iptv-org.github.io/iptv/countries/in.m3u",
        "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    ],
    "public_json_apis": [
        "https://iptv-org.github.io/api/streams.json",
        "https://iptv-org.github.io/api/channels.json",
    ],
    "public_ott_endpoints": [
        "https://www.jagobd.com/",
        "https://toffeelive.com/",
        "https://www.tsports.com/",
    ],
}

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

CATEGORY_PRIORITY_ORDER: List[str] = [
    "Bangladesh / News",
    "Bangladesh / Entertainment",
    "Bangladesh / Movies",
    "Bangladesh / Music",
    "India / Hindi Movies",
    "India / Hindi Music",
    "India / Entertainment",
    "India / News",
    "English / Movies",
    "English / Music",
    "Kids & Cartoon",
    "Sports",
    "Informative",
    "English / News",
    "English / Entertainment",
]

LEGACY_CATEGORY_MAP: Dict[str, str] = {
    "india": "India / Entertainment",
    "bangladesh": "Bangladesh / Entertainment",
    "english": "English / Entertainment",
    "english entertainment": "English / Entertainment",
    "english movies": "English / Movies",
    "english music": "English / Music",
    "english news": "English / News",
    "bangladesh news": "Bangladesh / News",
    "bangladesh entertainment": "Bangladesh / Entertainment",
    "bangladesh movies": "Bangladesh / Movies",
    "bangladesh music": "Bangladesh / Music",
    "india entertainment": "India / Entertainment",
    "india news": "India / News",
    "india hindi movies": "India / Hindi Movies",
    "india hindi music": "India / Hindi Music",
    "hindi movies": "India / Hindi Movies",
    "hindi music": "India / Hindi Music",
    "kids": "Kids & Cartoon",
    "cartoon": "Kids & Cartoon",
    "kids & cartoon": "Kids & Cartoon",
    "sports": "Sports",
    "informative": "Informative",
}


def normalize_category_label(raw_group: str) -> str:
    g = re.sub(r"\s+", " ", str(raw_group or "").strip())
    if not g:
        return "English / Entertainment"
    low = g.lower()
    if low in LEGACY_CATEGORY_MAP:
        return LEGACY_CATEGORY_MAP[low]
    for cat in CATEGORY_PRIORITY_ORDER:
        if low == cat.lower():
            return cat
    return g


CHANNEL_BRAND_OVERRIDES: Dict[str, Tuple[str, str]] = {
    "zee bangla": ("India / Entertainment", "India"),
    "zee bangla cinema": ("India / Hindi Movies", "India"),
    "colors bangla": ("India / Entertainment", "India"),
    "sun bangla": ("India / Entertainment", "India"),
    "sony aath": ("India / Entertainment", "India"),
    "jalsha movies": ("India / Hindi Movies", "India"),
    "zee cinema": ("India / Hindi Movies", "India"),
    "star gold": ("India / Hindi Movies", "India"),
    "sony max": ("India / Hindi Movies", "India"),
    "9xm": ("India / Hindi Music", "India"),
    "masti": ("India / Hindi Music", "India"),
    "mastiii": ("India / Hindi Music", "India"),
    "mtv beats": ("India / Hindi Music", "India"),
    "zing": ("India / Hindi Music", "India"),
    "hbo": ("English / Movies", "Global"),
    "star movies": ("English / Movies", "Global"),
    "sony pix": ("English / Movies", "Global"),
}

DEFAULT_ALLOWED_CATEGORIES: Set[str] = {c.lower() for c in CATEGORY_PRIORITY_ORDER}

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

CHANNEL_CANONICAL_REGISTRY: Dict[str, Tuple[str, str, str]] = {
    "jamuna": ("jamuna", "Jamuna TV", "Bangladesh / News"),
    "jamuna tv": ("jamuna", "Jamuna TV", "Bangladesh / News"),
    "jamuna television": ("jamuna", "Jamuna TV", "Bangladesh / News"),
    "somoy": ("somoy", "Somoy TV", "Bangladesh / News"),
    "somoy tv": ("somoy", "Somoy TV", "Bangladesh / News"),
    "somoy television": ("somoy", "Somoy TV", "Bangladesh / News"),
    "ekattor": ("ekattor", "Ekattor TV", "Bangladesh / News"),
    "ekattor tv": ("ekattor", "Ekattor TV", "Bangladesh / News"),
    "71 tv": ("ekattor", "Ekattor TV", "Bangladesh / News"),
    "channel 24": ("channel 24", "Channel 24", "Bangladesh / News"),
    "channel24": ("channel 24", "Channel 24", "Bangladesh / News"),
    "news 24": ("news 24", "News 24", "Bangladesh / News"),
    "dbc": ("dbc news", "DBC News", "Bangladesh / News"),
    "dbc news": ("dbc news", "DBC News", "Bangladesh / News"),
    "independent": ("independent tv", "Independent TV", "Bangladesh / News"),
    "independent tv": ("independent tv", "Independent TV", "Bangladesh / News"),
    "atn news": ("atn news", "ATN News", "Bangladesh / News"),
    "ntv": ("ntv", "NTV", "Bangladesh / Entertainment"),
    "rtv": ("rtv", "RTV", "Bangladesh / Entertainment"),
    "atn bangla": ("atn bangla", "ATN Bangla", "Bangladesh / Entertainment"),
    "channel i": ("channel i", "Channel i", "Bangladesh / Entertainment"),
    "banglavision": ("banglavision", "Banglavision", "Bangladesh / Entertainment"),
    "bangla vision": ("banglavision", "Banglavision", "Bangladesh / Entertainment"),
    "maasranga": ("maasranga", "Maasranga TV", "Bangladesh / Entertainment"),
    "deepto": ("deepto", "Deepto TV", "Bangladesh / Entertainment"),
    "boishakhi": ("boishakhi", "Boishakhi TV", "Bangladesh / Entertainment"),
    "ekushey": ("ekushey", "Ekushey TV", "Bangladesh / Entertainment"),
    "ekushy": ("ekushey", "Ekushey TV", "Bangladesh / Entertainment"),
    "desh": ("desh tv", "Desh TV", "Bangladesh / Entertainment"),
    "nagorik": ("nagorik tv", "Nagorik TV", "Bangladesh / Entertainment"),
    "gaan bangla": ("gaan bangla", "Gaan Bangla", "Bangladesh / Music"),
    "duronto": ("duronto tv", "Duronto TV", "Kids & Cartoon"),
    "t sports": ("t sports", "T Sports", "Sports"),
    "tsports": ("t sports", "T Sports", "Sports"),
    "gtv": ("gtv", "GTV", "Sports"),
    "star jalsha": ("star jalsha", "Star Jalsha", "India / Entertainment"),
    "jalsha": ("star jalsha", "Star Jalsha", "India / Entertainment"),
    "zee bangla": ("zee bangla", "Zee Bangla", "India / Entertainment"),
    "colors bangla": ("colors bangla", "Colors Bangla", "India / Entertainment"),
    "sun bangla": ("sun bangla", "Sun Bangla", "India / Entertainment"),
    "sony aath": ("sony aath", "Sony Aath", "India / Entertainment"),
    "jalsha movies": ("jalsha movies", "Jalsha Movies", "India / Hindi Movies"),
    "zee bangla cinema": ("zee bangla cinema", "Zee Bangla Cinema", "India / Hindi Movies"),
    "zee cinema": ("zee cinema", "Zee Cinema", "India / Hindi Movies"),
    "star gold": ("star gold", "Star Gold", "India / Hindi Movies"),
    "sony max": ("sony max", "Sony Max", "India / Hindi Movies"),
    "sony sab": ("sony sab", "Sony SAB", "India / Entertainment"),
    "zee anmol": ("zee anmol", "Zee Anmol", "India / Entertainment"),
    "9xm": ("9xm", "9XM", "India / Hindi Music"),
    "masti": ("mastiii", "Mastiii", "India / Hindi Music"),
    "mastiii": ("mastiii", "Mastiii", "India / Hindi Music"),
    "mtv beats": ("mtv beats", "MTV Beats", "India / Hindi Music"),
    "zing": ("zing", "Zing", "India / Hindi Music"),
    "hbo": ("hbo", "HBO", "English / Movies"),
    "star movies": ("star movies", "Star Movies", "English / Movies"),
    "sony pix": ("sony pix", "Sony PIX", "English / Movies"),
    "mtv": ("mtv", "MTV", "English / Music"),
    "vh1": ("vh1", "VH1", "English / Music"),
    "cartoon network": ("cartoon network", "Cartoon Network", "Kids & Cartoon"),
    "nick": ("nickelodeon", "Nickelodeon", "Kids & Cartoon"),
    "nickelodeon": ("nickelodeon", "Nickelodeon", "Kids & Cartoon"),
    "pogo": ("pogo", "Pogo", "Kids & Cartoon"),
    "disney": ("disney channel", "Disney Channel", "Kids & Cartoon"),
    "discovery": ("discovery", "Discovery Channel", "Informative"),
    "nat geo": ("nat geo", "National Geographic", "Informative"),
    "national geographic": ("nat geo", "National Geographic", "Informative"),
    "animal planet": ("animal planet", "Animal Planet", "Informative"),
    "cna": ("cna", "CNA", "English / News"),
    "euronews": ("euronews", "Euronews", "English / News"),
    "espn": ("espn", "ESPN", "Sports"),
    "espnu": ("espnu", "ESPNU", "Sports"),
    "sportsnet": ("sportsnet", "Sportsnet", "Sports"),
    "sky cinema": ("sky cinema", "Sky Cinema", "English / Movies"),
}

URL_RE = re.compile(r"https?://[^\s'\"<>()\]]+", re.I)
DRM_MARKERS = ("widevine", "playready", "sample-aes", "cenc:default_kid", 'keyformat="urn:uuid:')
HTML_MARKERS = (
    "<!doctype html", "<html", "<head", "<body", "<form", "<input",
    "<title>404", "<title>403", "<title>error", "not found", "page not found",
    "404 not found", "403 forbidden", "502 bad gateway", "503 service unavailable",
)
EXPIRED_MARKERS = (
    "token expired", "stream expired", "link expired", "url expired",
    "session expired", "expired token", "invalid token", "access denied",
    "unauthorized", "forbidden", "geo blocked", "geoblocked",
    "region locked", "sign in", "log in", "login required",
)
BLOCKED_CONTENT_TYPES = (
    "text/html", "application/xhtml+xml", "application/json",
    "text/json", "text/xml", "application/xml",
)
NON_MEDIA_EXTENSIONS = (
    ".html", ".htm", ".php", ".asp", ".aspx", ".jsp",
    ".css", ".js", ".png", ".jpg", ".jpeg", ".gif", ".webp",
    ".svg", ".ico", ".woff", ".woff2", ".ttf", ".eot", ".pdf", ".zip",
)


def log(msg: str) -> None:
    print(f"[AutoUpdateV4.5] {msg}", flush=True)


def load_json_dict(path: Path) -> Dict[str, Any]:
    try:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception as exc:
        log(f"Failed reading {path}: {exc}")
    return {}


def _json_changed(path: Path, new_payload: Dict[str, Any], compact: bool = False) -> bool:
    if not path.exists():
        return True
    existing = load_json_dict(path)
    if not isinstance(existing, dict):
        return True
    return existing != new_payload


def normalize_url(url: str) -> str:
    if not url or not isinstance(url, str):
        return ""
    u = url.strip()
    if not u.lower().startswith(("http://", "https://")):
        return u
    parsed = urllib.parse.urlparse(u)
    scheme = parsed.scheme.lower()
    hostname = parsed.hostname.lower() if parsed.hostname else ""
    path = parsed.path
    if path and path != "/" and path.endswith("/"):
        path = path.rstrip("/")
    result = urllib.parse.urlunparse((scheme, hostname, path or "", parsed.params, parsed.query, parsed.fragment))
    if "#" in result:
        result = result.split("#")[0]
    return result


def format_utc_timestamp(ts: int) -> str:
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


# Ranking details that are used internally but left out of saved playlists
_BACKUP_LABEL_RE = re.compile(r"[ \t]*[\(\[][ \t]*backup[ \t#_-]*\d*[ \t]*[\)\]]", re.IGNORECASE)
_HIDDEN_M3U_ATTRS_RE = re.compile(r'[ \t]+tvg-(?:quality|role|type|score|latency)="[^"\n]*"')


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() == ".m3u":
        # Other playlists keep these: the next run reads score/latency back for ranking
        if path.name == "custom_playlist.m3u":
            content = _HIDDEN_M3U_ATTRS_RE.sub("", content)
        content = "\n".join(
            _BACKUP_LABEL_RE.sub("", ln) if ln.startswith("#EXTINF") else ln
            for ln in content.split("\n")
        )
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}.{threading.get_ident()}")
    try:
        tmp_path.write_text(content, encoding="utf-8")
        os.replace(tmp_path, path)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except Exception as _exc:
                log(f"Ignored error: {type(_exc).__name__}: {_exc}")


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}.{threading.get_ident()}")
    try:
        tmp_path.write_bytes(data)
        os.replace(tmp_path, path)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except Exception as _exc:
                log(f"Ignored error: {type(_exc).__name__}: {_exc}")


def atomic_write_json(path: Path, payload: Dict[str, Any], compact: bool = False) -> None:
    indent = None if compact else 2
    separators = (",", ":") if compact else None
    atomic_write_text(path, json.dumps(payload, ensure_ascii=False, indent=indent, separators=separators))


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


def extract_domain(url: str) -> str:
    parsed = safe_urlparse(url)
    host = (parsed.hostname or "").lower() if parsed else ""
    return host[4:] if host.startswith("www.") else host


def get_headers_for_url(
    url: str, referer: Optional[str] = None, user_agent: Optional[str] = None,
) -> Dict[str, str]:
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
    if referer:
        headers["Referer"] = referer
    if user_agent:
        headers["User-Agent"] = user_agent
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
# I. MULTI-SOURCE DISCOVERY EXPANSION & K. DISCOVERY ROTATION ENGINE
# =====================================================================
def expand_multi_source_discovery(existing_discovery: Dict[str, Any]) -> Dict[str, Any]:
    merged = dict(existing_discovery or {})
    playlists = {clean_url(str(u)) for u in (merged.get("playlists") or []) if clean_url(str(u))}
    json_apis = {clean_url(str(u)) for u in (merged.get("json_api_streams") or []) if clean_url(str(u))}
    ott_roots = {clean_url(str(u)) for u in (merged.get("public_ott_endpoints") or []) if clean_url(str(u))}

    for u in MULTI_SOURCE_SEEDS["public_playlist_indexes"]:
        cu = clean_url(u)
        if cu:
            playlists.add(cu)
    for u in MULTI_SOURCE_SEEDS["public_json_apis"]:
        cu = clean_url(u)
        if cu:
            json_apis.add(cu)
    for u in MULTI_SOURCE_SEEDS["public_ott_endpoints"]:
        cu = clean_url(u)
        if cu:
            ott_roots.add(cu)

    merged["playlists"] = sorted(playlists)
    merged["json_api_streams"] = sorted(json_apis)
    merged["public_ott_endpoints"] = sorted(ott_roots)
    return merged


_SHARED_HOSTING_DOMAINS: Set[str] = {
    "raw.githubusercontent.com",
    "gist.githubusercontent.com",
    "github.com",
    "gitlab.com",
    "bitbucket.org",
}

_CARRYOVER_SOURCE_TYPES: Set[str] = {"last_good_carryover", "recovery_backup_pool"}


def _rot_num(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def source_domain(url: str) -> str:
    raw = str(url or "").strip()
    if not raw.lower().startswith(("http://", "https://")):
        return ""
    try:
        parts = urllib.parse.urlsplit(raw)
        host = (parts.hostname or "").lower()
    except ValueError:
        return ""
    if host.startswith("www."):
        host = host[4:]
    if host in _SHARED_HOSTING_DOMAINS:
        owner = next((seg for seg in parts.path.split("/") if seg), "")
        if owner:
            return f"{host}/{owner.lower()}"
    return host


def compute_source_priority(
    hist_rec: Optional[Dict[str, Any]],
    intel_rec: Optional[Dict[str, Any]],
    last_checked_ts: int,
    now_ts: int,
) -> float:
    hist_rec = hist_rec if isinstance(hist_rec, dict) else {}
    intel_rec = intel_rec if isinstance(intel_rec, dict) else {}

    score = _rot_num(hist_rec.get("trust_score"), 50.0) * 0.30
    runs = int(_rot_num(intel_rec.get("total_runs")))
    if runs > 0:
        success_rate = min(1.0, _rot_num(intel_rec.get("success_runs")) / runs)
        active = int(_rot_num(intel_rec.get("active_channels")))
        score += success_rate * 20.0
        score += min(20.0, active * 0.4)
        score += min(15.0, _rot_num(intel_rec.get("total_new_channels_found")) * 0.5)
        if runs >= 3 and (active == 0 or success_rate < 0.2):
            score -= 15.0
    else:
        score += 10.0

    if last_checked_ts <= 0:
        score += 25.0
    else:
        age_days = max(0.0, (now_ts - last_checked_ts) / 86400.0)
        score += min(25.0, age_days * 3.0)
    return round(max(0.0, score), 2)


def select_rotated_sources(
    all_sources: List[str],
    failure_state: Dict[str, Any],
    now_ts: int,
    batch_size: int = ROTATION_BATCH_SIZE,
    failed_quota: int = FAILED_RETEST_QUOTA,
    novel_domain_quota: int = NEW_DOMAIN_QUOTA,
    stale_quota: int = STALE_RECHECK_QUOTA,
) -> Dict[str, Any]:
    rot_state = load_json_dict(ROTATION_STATE_JSON)
    raw_lcm = rot_state.get("last_checked_by_source")
    last_checked_map: Dict[str, int] = {k: int(_rot_num(v)) for k, v in raw_lcm.items()} if isinstance(raw_lcm, dict) else {}
    raw_cd = rot_state.get("checked_domains")
    checked_domains: Dict[str, int] = {k: int(_rot_num(v)) for k, v in raw_cd.items()} if isinstance(raw_cd, dict) else {}
    for u, ts in last_checked_map.items():
        d = source_domain(u)
        if d and ts > 0:
            checked_domains.setdefault(d, ts)

    hist_all = load_json_dict(SOURCE_HISTORY_JSON).get("sources")
    hist_sources: Dict[str, Any] = hist_all if isinstance(hist_all, dict) else {}
    intel_all = load_json_dict(SOURCE_INTELLIGENCE_JSON).get("sources")
    intel_sources: Dict[str, Any] = intel_all if isinstance(intel_all, dict) else {}
    f_sources = failure_state.get("sources") if isinstance(failure_state.get("sources"), dict) else {}

    scores: Dict[str, float] = {}
    unseen: List[str] = []
    failed_due: List[Tuple[int, str]] = []
    stale_pool: List[Tuple[int, str]] = []
    known_pool: List[str] = []

    for u in dict.fromkeys(all_sources):
        if not u:
            continue
        f_rec = f_sources.get(u) if isinstance(f_sources.get(u), dict) else {}
        st = str(f_rec.get("state") or STATE_HEALTHY)
        last_chk = last_checked_map.get(u, 0)
        scores[u] = compute_source_priority(hist_sources.get(u), intel_sources.get(u), last_chk, now_ts)

        if last_chk == 0:
            unseen.append(u)
        elif st in (STATE_TEMPORARY, STATE_RETRY_PENDING, STATE_PERMANENT):
            if int(f_rec.get("next_retry_at", 0)) <= now_ts:
                failed_due.append((last_chk, u))
        else:
            known_pool.append(u)
            if now_ts - last_chk >= STALE_SOURCE_AGE_SEC:
                stale_pool.append((last_chk, u))

    chosen: List[str] = []
    tiers: Dict[str, str] = {}
    reserved_cap = max(1, int(batch_size * ROTATION_RESERVED_RATIO))
    reserved_used = 0

    def take(u: str, tier: str, reserved: bool) -> bool:
        nonlocal reserved_used
        if u in tiers or len(chosen) >= batch_size:
            return False
        if reserved:
            if reserved_used >= reserved_cap:
                return False
            reserved_used += 1
        chosen.append(u)
        tiers[u] = tier
        return True

    best_per_domain: Dict[str, str] = {}
    for u in sorted(unseen, key=lambda x: scores[x], reverse=True):
        dom = source_domain(u)
        if dom and dom not in checked_domains:
            best_per_domain.setdefault(dom, u)
    for u in sorted(best_per_domain.values(), key=lambda x: scores[x], reverse=True)[:novel_domain_quota]:
        take(u, "novel_domain", True)

    for _, u in sorted(failed_due)[:failed_quota]:
        take(u, "failed_retest", True)

    for _, u in sorted(stale_pool)[:stale_quota]:
        take(u, "stale_recheck", True)

    new_q = deque(u for u in sorted(unseen, key=lambda x: scores[x], reverse=True) if u not in tiers)
    old_q = deque(u for u in sorted(known_pool, key=lambda x: scores[x], reverse=True) if u not in tiers)
    new_turn = True
    while len(chosen) < batch_size and (new_q or old_q):
        if (new_turn and new_q) or not old_q:
            take(new_q.popleft(), "new", False)
        else:
            take(old_q.popleft(), "rotated", False)
        new_turn = not new_turn

    for u in chosen:
        last_checked_map[u] = now_ts
        dom = source_domain(u)
        if dom:
            checked_domains.setdefault(dom, now_ts)

    tier_counts: Dict[str, int] = {}
    for tname in tiers.values():
        tier_counts[tname] = tier_counts.get(tname, 0) + 1

    rot_state["updated_at"] = now_ts
    rot_state["last_checked_by_source"] = last_checked_map
    rot_state["checked_domains"] = checked_domains
    rot_state["last_selection_tiers"] = tier_counts
    atomic_write_json(ROTATION_STATE_JSON, rot_state)

    return {
        "selected_sources": chosen,
        "new_sources_count": tier_counts.get("new", 0) + tier_counts.get("novel_domain", 0),
        "novel_domain_count": tier_counts.get("novel_domain", 0),
        "failed_retested_count": tier_counts.get("failed_retest", 0),
        "stale_rechecked_count": tier_counts.get("stale_recheck", 0),
        "rotated_existing_count": tier_counts.get("rotated", 0),
        "priority_scores": scores,
        "tiers": tiers,
    }


def fair_order_candidates(
    candidates: List[Dict[str, str]],
    priority_scores: Dict[str, float],
    tiers: Dict[str, str],
    hist_sources: Dict[str, Any],
    intel_sources: Dict[str, Any],
    stream_stats: Dict[str, Any],
    now_ts: int,
    limit: int = BATCH_SIZE,
) -> Tuple[List[Dict[str, str]], Dict[str, int]]:
    def trust_of(src: str) -> float:
        rec = hist_sources.get(src)
        return _rot_num(rec.get("trust_score"), 50.0) if isinstance(rec, dict) else 50.0

    summary = {
        "fair_probe_limit": limit,
        "fair_probe_cut_candidates": 0,
        "fair_probe_sources_covered": 0,
        "fair_probe_new_source_items": 0,
        "fair_probe_carryover_items": 0,
    }

    if len(candidates) <= limit:
        ordered = sorted(candidates, key=lambda it: trust_of(it.get("source_url", "")), reverse=True)
        summary["fair_probe_sources_covered"] = len({it.get("source_url", "") for it in candidates})
        return ordered, summary

    groups: Dict[str, List[Dict[str, str]]] = {}
    for it in candidates:
        groups.setdefault(str(it.get("source_url") or ""), []).append(it)

    gtype = {g: str(items[0].get("source_type") or "") for g, items in groups.items()}
    carry_groups = [g for g in groups if gtype[g] in _CARRYOVER_SOURCE_TYPES]

    def score_of(g: str) -> float:
        if gtype[g] in _CARRYOVER_SOURCE_TYPES:
            return 30.0
        if g in priority_scores:
            return priority_scores[g]
        irec = intel_sources.get(g) if isinstance(intel_sources.get(g), dict) else {}
        return compute_source_priority(hist_sources.get(g), irec, int(_rot_num(irec.get("last_checked_at"))), now_ts)

    def weight_of(g: str) -> int:
        return max(1, min(FAIR_PROBE_MAX_WEIGHT, 1 + int(score_of(g) // 30)))

    queues: Dict[str, deque] = {}
    for g, items in groups.items():
        if g in carry_groups and isinstance(stream_stats, dict):
            items = sorted(
                items,
                key=lambda it: _rot_num((stream_stats.get(it.get("url", "")) or {}).get("last_checked"))
                if isinstance(stream_stats.get(it.get("url", "")), dict) else 0.0,
            )
        queues[g] = deque(items)

    selected: List[Dict[str, str]] = []

    def round_robin(order: List[str], budget: int) -> None:
        budget = min(budget, limit - len(selected))
        taken = 0
        while taken < budget:
            progressed = False
            for g in order:
                q = queues[g]
                for _ in range(weight_of(g)):
                    if not q or taken >= budget:
                        break
                    selected.append(q.popleft())
                    taken += 1
                    progressed = True
            if not progressed:
                break

    by_score = lambda gs: sorted(gs, key=score_of, reverse=True)

    round_robin(by_score(carry_groups), int(limit * FAIR_PROBE_CARRYOVER_RATIO))
    new_groups = [g for g in groups if g not in carry_groups and tiers.get(g) in ("novel_domain", "new", "stale_recheck")]
    round_robin(by_score(new_groups), int(limit * FAIR_PROBE_NEW_RESERVE_RATIO))
    round_robin(by_score(list(groups)), limit - len(selected))

    picked_ids = {id(it) for it in selected}
    leftovers = [it for it in candidates if id(it) not in picked_ids]
    selected.sort(key=lambda it: trust_of(it.get("source_url", "")), reverse=True)

    summary["fair_probe_cut_candidates"] = len(leftovers)
    summary["fair_probe_sources_covered"] = len({str(it.get("source_url") or "") for it in selected})
    summary["fair_probe_new_source_items"] = sum(
        1 for it in selected if tiers.get(str(it.get("source_url") or "")) in ("novel_domain", "new")
    )
    summary["fair_probe_carryover_items"] = sum(
        1 for it in selected if str(it.get("source_type") or "") in _CARRYOVER_SOURCE_TYPES
    )
    return selected + leftovers, summary


# =====================================================================
# State persistence & progress helpers (Batched in-memory updates)
# =====================================================================
def load_verify_progress() -> Dict[str, Any]:
    if VERIFY_STATE_JSON.exists():
        progress = load_json_dict(VERIFY_STATE_JSON)
        if isinstance(progress, dict) and progress.get("_version") in (1, 2):
            progress.setdefault("items", {})
            if not isinstance(progress["items"], dict):
                progress["items"] = {}
            return progress
    return {"cursor": 0, "total_verified": 0, "last_batch_at": 0, "_version": 2, "items": {}}


def load_verification_items(progress: Optional[Dict[str, Any]] = None) -> Dict[str, Dict[str, Any]]:
    prog = progress if isinstance(progress, dict) else load_verify_progress()
    if prog.get("_version") == 2 and isinstance(prog.get("items"), dict):
        return prog["items"]
    return {}


def record_verification_item_in_memory(
    items_map: Dict[str, Dict[str, Any]],
    norm_url: str,
    status: str,
    now_ts: int,
    fail_count: int = 0,
    last_error: str = "",
    meta: Optional[Dict[str, Any]] = None,
) -> None:
    if not norm_url:
        return
    items_map[norm_url] = {
        "status": status,
        "last_checked_at": now_ts,
        "fail_count": fail_count,
        "last_error": last_error,
        "meta": meta or {},
    }


def load_verified_cache(norm_url: Optional[str] = None) -> Tuple[Dict[str, Dict[str, Any]], Optional[Dict[str, Any]]]:
    cache: Dict[str, Dict[str, Any]] = {}
    entry = None
    if VERIFIED_POOL_JSON.exists():
        data = load_json_dict(VERIFIED_POOL_JSON)
        if isinstance(data, dict):
            cache = {str(k): v for k, v in data.items() if isinstance(v, dict)}
            if norm_url and norm_url in cache:
                cached = cache[norm_url]
                verified_until = int(cached.get("verified_until", 0) or 0)
                now_ts = int(time.time())
                if verified_until > now_ts:
                    entry = cached
                else:
                    entry = {"status": "expired", "action": "re-verify", "url": norm_url}
    return cache, entry


def normalize_url_for_dedup(raw_u: str) -> str:
    u = (raw_u or "").strip()
    if not u:
        return ""
    if not u.lower().startswith(("http://", "https://")):
        return u
    parsed = urllib.parse.urlparse(u)
    if not parsed or not parsed.hostname:
        return ""
    scheme = parsed.scheme.lower()
    hostname = parsed.hostname.lower() if parsed.hostname else ""
    path = parsed.path.rstrip("/") or "/"
    query = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
    tracking = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"}
    clean_query = "&".join(
        f"{k}={v[0]}" for k, v in sorted(query.items()) if k not in tracking and v
    )
    return urllib.parse.urlunparse((scheme, hostname, path, parsed.params, clean_query, ""))


def is_url_in_cooldown(
    norm_url: str,
    cooldown_sec: int = 12 * 3600,
    force: bool = False,
    cache_snapshot: Optional[Dict[str, Dict[str, Any]]] = None,
) -> bool:
    if force or not norm_url:
        return False
    cache = cache_snapshot if isinstance(cache_snapshot, dict) else load_verified_cache()[0]
    entry = cache.get(norm_url)
    if isinstance(entry, dict):
        verified_until = int(entry.get("verified_until", 0) or 0)
        if verified_until > int(time.time()):
            return True
    return False


# =====================================================================
# A. INTELLIGENT CHANNEL DISCOVERY, J. ADVANCED IDENTITY & D. CATEGORY
# =====================================================================
def detect_stream_quality(name: str = "", url: str = "") -> str:
    blob = f" {name or ''} {url or ''} ".lower()
    if re.search(r"\b(uhd|4k|2160p)\b", blob):
        return "4K"
    if re.search(r"\b(fhd|1080p|full\s*hd)\b", blob):
        return "FHD"
    if re.search(r"\b(hd|720p)\b", blob):
        return "HD"
    if re.search(r"\b(sd|480p|360p|240p|low)\b", blob):
        return "SD"
    return "STD"


def resolve_canonical_channel(raw_name: str, stream_url: str = "") -> Tuple[str, str, Optional[str]]:
    base = str(raw_name or "").strip()
    if not base or base.lower() in ("unknown", "unnamed", "channel", "live", "stream", "playlist", "index"):
        parsed = safe_urlparse(stream_url)
        stem = Path(parsed.path).stem if parsed else ""
        base = re.sub(r"[_-]+", " ", stem).strip() or "Channel"

    cleaned = re.sub(r"\[[^\]]*\]|\([^\)]*\)", " ", base.lower())
    cleaned = cleaned.replace("&", " and ")
    cleaned = re.sub(r"([a-z])(tv|hd|fhd|4k|bd|live)\b", r"\1 \2", cleaned)
    cleaned = re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", cleaned)
    cleaned = re.sub(
        r"\b(hd|fhd|uhd|4k|sd|1080p|720p|480p|360p|hevc|h264|h265|live|bd|in|bgd|ind|bangla|bengali|hindi|tv|television|channel)\b",
        " ",
        cleaned,
    )
    core_key = re.sub(r"\s+", " ", cleaned).strip()

    if core_key in CHANNEL_CANONICAL_REGISTRY:
        return CHANNEL_CANONICAL_REGISTRY[core_key]

    raw_norm = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", base.lower())).strip()
    if raw_norm in CHANNEL_CANONICAL_REGISTRY:
        return CHANNEL_CANONICAL_REGISTRY[raw_norm]

    if not core_key:
        fallback_clean = re.sub(r"\s+", " ", base).strip()
        return fallback_clean.lower(), fallback_clean, None

    display_name = " ".join(
        w.upper() if w in ("tv", "hd", "fhd", "bbc", "cnn", "mtv", "espn", "wwe", "nhk", "dw") else w.capitalize()
        for w in core_key.split()
    )
    return core_key, display_name, None


def _normalize_country_code(raw_country: str, blob_text: str = "") -> str:
    c = re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", str(raw_country or "").strip().lower()).strip()
    bd_tokens = {"bd", "bgd", "bangladesh", "dhaka", "à¦¬à¦¾à¦‚à¦²à¦¾à¦¦à§‡à¦¶"}
    in_tokens = {"in", "ind", "india", "kolkata", "mumbai", "delhi", "à¦­à¦¾à¦°à¦¤"}
    us_tokens = {"us", "usa", "united states", "america"}
    uk_tokens = {"uk", "gb", "britain", "england", "united kingdom"}

    for tok in c.split():
        if tok in bd_tokens:
            return "BD"
        if tok in in_tokens:
            return "IN"
        if tok in us_tokens:
            return "US"
        if tok in uk_tokens:
            return "UK"
        if len(tok) == 2 and tok.isalpha():
            return tok.upper()

    low_b = f" {blob_text.lower()} "
    if any(f" {k} " in low_b for k in ("bd", "bgd", "bangladesh", "dhaka")) or "/bd" in low_b:
        return "BD"
    if any(f" {k} " in low_b for k in ("in", "ind", "india", "kolkata", "mumbai")) or "/in" in low_b:
        return "IN"
    return "INTL"


def _normalize_language_code(raw_lang: str, blob_text: str = "") -> str:
    l_clean = re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", str(raw_lang or "").strip().lower()).strip()
    if re.search(r"[\u0980-\u09ff]", f"{l_clean} {blob_text}"):
        return "Bengali"
    for tok in l_clean.split():
        if tok in ("bn", "ben", "bangla", "bengali"):
            return "Bengali"
        if tok in ("hi", "hin", "hindi"):
            return "Hindi"
        if tok in ("en", "eng", "english"):
            return "English"
        if tok in ("ta", "tam", "tamil"):
            return "Tamil"
        if tok in ("te", "tel", "telugu"):
            return "Telugu"
        if len(tok) >= 2:
            return tok.capitalize()

    low_b = f" {blob_text.lower()} "
    if any(w in low_b for w in (" bangla ", " bengali ", " jalsha ", " zee bangla ", " somoy ", " jamuna ", " ntv ", " rtv ")):
        return "Bengali"
    if any(w in low_b for w in (" hindi ", " bollywood ", " zee cinema ", " star gold ", " 9xm ", " mastiii ")):
        return "Hindi"
    return "English"


def build_advanced_channel_identity(
    raw_name: str,
    stream_url: str,
    extinf_meta: Optional[Dict[str, str]] = None,
    group_title: str = "",
) -> Dict[str, Any]:
    meta = extinf_meta or {}
    tvg_id = re.sub(r"[^a-z0-9._-]+", "", str(meta.get("tvg_id") or "").strip().lower())
    epg_name = str(meta.get("tvg_name") or "").strip()
    country_raw = str(meta.get("tvg_country") or "").strip()
    language_raw = str(meta.get("tvg_language") or "").strip()

    can_key, disp_name, auth_cat = resolve_canonical_channel(raw_name or epg_name, stream_url)
    if epg_name and can_key == re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", (raw_name or "").lower())).strip():
        epg_ck, epg_disp, epg_cat = resolve_canonical_channel(epg_name, stream_url)
        if epg_cat or epg_ck in CHANNEL_CANONICAL_REGISTRY:
            can_key, disp_name, auth_cat = epg_ck, epg_disp, epg_cat

    if tvg_id:
        base_epg = re.split(r"[.@]", tvg_id, maxsplit=1)[0]
        epg_id_ck, epg_id_disp, epg_id_cat = resolve_canonical_channel(base_epg, stream_url)
        if epg_id_cat or epg_id_ck in CHANNEL_CANONICAL_REGISTRY:
            can_key, disp_name, auth_cat = epg_id_ck, epg_id_disp, epg_id_cat

    epg_id = tvg_id or re.sub(r"[^a-z0-9]+", ".", can_key).strip(".")
    blob_ctx = f"{raw_name} {epg_name} {group_title} {stream_url}"
    country_code = _normalize_country_code(country_raw, blob_ctx)
    language_name = _normalize_language_code(language_raw, blob_ctx)
    region_code = country_code.lower() if country_code != "INTL" else ("bd" if language_name == "Bengali" else ("in" if language_name == "Hindi" else ""))
    lang_code = language_name[:3].lower() if language_name else ""
    quality = detect_stream_quality(raw_name or epg_name, stream_url)
    composite_identity = f"{can_key}|{region_code}|{lang_code}".strip("|")

    return {
        "canonical_key": can_key,
        "composite_identity": composite_identity,
        "display_name": disp_name,
        "epg_id": epg_id,
        "country": country_code,
        "language": language_name,
        "quality": quality,
        "authoritative_category": auth_cat,
        "group_title": group_title,
    }


def classify_hierarchical_category(
    channel_name: str,
    raw_group: str = "",
    stream_url: str = "",
) -> str:
    _, _, auth_cat = resolve_canonical_channel(channel_name, stream_url)
    if auth_cat:
        return auth_cat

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
        r"\bsports?\b", r"\bsportsnet\b", r"\bcricket\b", r"\bfootball\b", r"\bsoccer\b",
        r"\bt\s*sports\b", r"\bespn\w*\b", r"\bstar\s*sports\b", r"\bsony\s*ten\b",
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
        r"\bhbo\b", r"\bsky\s*cinema\b",
    )
    music_pats = (
        r"\bmusic\b", r"\bsongs?\b", r"\bmasti\b", r"\b9xm\b", r"\bmtv\b",
        r"\bvh1\b", r"\bhits\b", r"\bradio\b", r"\bgaana\b", r"\bbeats\b",
    )
    news_pats = (
        r"\bnews\b", r"\beuronews\b", r"\bcna\b", r"\bsomoy\b", r"\bjamuna\b", r"\bekattor\b", r"\bdbc\b",
        r"\bindependent\b", r"\b71\b", r"\bbbc\b", r"\bcnn\b", r"\bal\s*jazeera\b",
        r"\bwion\b", r"\baaj\s*tak\b", r"\bindia\s*tv\b", r"\brepublic\b", r"\babp\b",
        r"\bndtv\b", r"\bcnbc\b", r"\bsky\s*news\b", r"\bfrance\s*24\b", r"\bdw\b",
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
        r"\bsony\s*sab\b", r"\bzee\s*anmol\b", r"\bstar\s*plus\b", r"\b&tv\b", r"\b9xm\b", r"\bmasti\b",
        r"\baaj\s*tak\b", r"\babp\b", r"\bndtv\b", r"\brepublic\b", r"\btamil\b",
        r"\btelugu\b", r"\bmarathi\b", r"\bpunjabi\b", r"\bmalayalam\b", r"\bkannada\b",
    )
    hindi_pats = (
        r"\bhindi\b", r"\bbollywood\b", r"\bzee\s*cinema\b", r"\bstar\s*gold\b",
        r"\b&pictures\b", r"\bb4u\s*movies\b", r"\bmovies\s*now\b", r"\b9xm\b",
        r"\bmasti\b", r"\bzing\b", r"\bmtv\s*beats\b",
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


COUNTRY_HINT_TO_REGION: Dict[str, str] = {
    "bd": "Bangladesh", "bgd": "Bangladesh", "bangladesh": "Bangladesh", "dhaka": "Bangladesh",
    "in": "India", "ind": "India", "india": "India", "kolkata": "India", "mumbai": "India", "delhi": "India",
    "uk": "English", "gb": "English", "us": "English", "usa": "English", "ca": "English", "au": "English",
}


def _extract_extinf_metadata(extinf_line: str) -> Dict[str, str]:
    line = str(extinf_line or "")
    meta: Dict[str, str] = {"tvg_id": "", "tvg_name": "", "tvg_language": "", "tvg_country": "", "group_title": ""}
    patterns = {
        "tvg_id": r'tvg-id=(?:"([^"]*)"|\'([^\']*)\')',
        "tvg_name": r'tvg-name=(?:"([^"]*)"|\'([^\']*)\')',
        "tvg_language": r'tvg-language=(?:"([^"]*)"|\'([^\']*)\')',
        "tvg_country": r'tvg-country=(?:"([^"]*)"|\'([^\']*)\')',
        "group_title": r'group-title=(?:"([^"]*)"|\'([^\']*)\')',
    }
    for key, pat in patterns.items():
        m = re.search(pat, line, re.I)
        if m:
            val = m.group(1) if m.group(1) is not None else (m.group(2) or "")
            meta[key] = str(val).strip()
    return meta


def _load_historical_identity_categories() -> Dict[str, str]:
    hist_map: Dict[str, str] = {}
    for p in (LAST_GOOD_PLAYLIST_M3U, MASTER_PLAYLIST_M3U):
        try:
            if p and p.exists():
                txt = p.read_text(encoding="utf-8", errors="ignore")
                pending_grp = ""
                pending_tvg_id = ""
                for raw_l in txt.splitlines():
                    ln = raw_l.strip()
                    if not ln:
                        continue
                    if ln.upper().startswith("#EXTINF"):
                        m_g = re.search(r'group-title=(?:"([^"]*)"|\'([^\']*)\')', ln, re.I)
                        pending_grp = normalize_category_label(
                            ((m_g.group(1) if m_g and m_g.group(1) is not None else (m_g.group(2) if m_g else "")) or "").strip()
                        )
                        m_id = re.search(r'tvg-id=(?:"([^"]*)"|\'([^\']*)\')', ln, re.I)
                        pending_tvg_id = ((m_id.group(1) if m_id and m_id.group(1) is not None else (m_id.group(2) if m_id else "")) or "").strip()
                        after_c = ln.rsplit(",", 1)[1].strip() if "," in ln else ""
                        if pending_grp:
                            for candidate in (pending_tvg_id, after_c):
                                ck, _, auth_c = resolve_canonical_channel(candidate, "")
                                if ck and ck not in hist_map:
                                    hist_map[ck] = auth_c or pending_grp
                    elif not ln.startswith("#"):
                        ck, _, auth_c = resolve_canonical_channel(pending_tvg_id, ln)
                        if ck and pending_grp and ck not in hist_map:
                            hist_map[ck] = auth_c or pending_grp
                        pending_grp = ""
                        pending_tvg_id = ""
        except Exception as _exc:
            log(f"Ignored error: {type(_exc).__name__}: {_exc}")

    perf_hist = load_json_dict(PERFORMANCE_HISTORY_JSON)
    runs = perf_hist.get("runs") if isinstance(perf_hist.get("runs"), list) else []
    for r in reversed(runs[-20:]):
        if isinstance(r, dict):
            cat_hints = r.get("category_by_canonical")
            if isinstance(cat_hints, dict):
                for ck, grp in cat_hints.items():
                    if ck and grp and str(ck) not in hist_map:
                        hist_map[str(ck)] = normalize_category_label(str(grp))
    return hist_map


HISTORICAL_CATEGORY_CACHE: Dict[str, str] = _load_historical_identity_categories()


def detect_intelligent_category(
    channel_name: str,
    epg_name: str = "",
    language: str = "",
    country: str = "",
    original_source_category: str = "",
    stream_url: str = "",
    historical_category: str = "",
) -> Tuple[str, Dict[str, Any]]:
    can_key, _, auth_cat = resolve_canonical_channel(channel_name or epg_name, stream_url)
    if not auth_cat and epg_name:
        _, _, ep_auth = resolve_canonical_channel(epg_name, stream_url)
        if ep_auth:
            auth_cat = ep_auth

    hist_cat = normalize_category_label(str(historical_category or "").strip() or HISTORICAL_CATEGORY_CACHE.get(can_key, "")) if (historical_category or HISTORICAL_CATEGORY_CACHE.get(can_key, "")) else ""
    if auth_cat:
        return auth_cat, {"canonical_key": can_key, "source": "canonical_registry", "historical_used": bool(hist_cat)}

    lang_norm = re.sub(r"[^a-z0-9]+", " ", str(language or "").strip().lower()).strip()
    ctry_norm = re.sub(r"[^a-z0-9]+", " ", str(country or "").strip().lower()).strip()
    orig_grp = normalize_category_label(str(original_source_category or "").strip())
    epg_clean = str(epg_name or "").strip()
    name_clean = str(channel_name or "").strip()

    combined_text = f"{name_clean} {epg_clean} {orig_grp} {lang_norm} {ctry_norm}"
    has_bengali_script = bool(re.search(r"[\u0980-\u09ff]", combined_text))
    if not lang_norm:
        if has_bengali_script or any(w in combined_text.lower().split() for w in ("bangla", "bengali", "bn")):
            lang_norm = "bangla"
        elif any(w in combined_text.lower().split() for w in ("hindi", "hin")):
            lang_norm = "hindi"
        elif re.search(r"[a-z]", combined_text.lower()):
            lang_norm = "english"

    inferred_country = ""
    for tok in ctry_norm.split():
        if tok in COUNTRY_HINT_TO_REGION:
            inferred_country = COUNTRY_HINT_TO_REGION[tok]
            break

    cat_from_name = classify_hierarchical_category(name_clean or epg_clean, orig_grp, stream_url)
    cat_from_epg = classify_hierarchical_category(epg_clean, orig_grp, stream_url) if epg_clean else cat_from_name
    chosen = cat_from_epg if (cat_from_name == "English / Entertainment" and cat_from_epg != "English / Entertainment") else cat_from_name

    genre_suffix = "Entertainment"
    for g_label in ("News", "Movies", "Music", "Entertainment"):
        if chosen.endswith(f"/ {g_label}"):
            genre_suffix = g_label
            break
    if chosen in ("Kids & Cartoon", "Sports", "Informative"):
        genre_suffix = ""

    if genre_suffix:
        region_prefix = ""
        if inferred_country == "Bangladesh" or lang_norm in ("bn", "ben", "bangla", "bengali"):
            region_prefix = "Bangladesh"
        elif inferred_country == "India" or lang_norm in ("hi", "hin", "hindi"):
            region_prefix = "India"
        elif inferred_country == "English" or lang_norm in ("en", "eng", "english"):
            region_prefix = "English"

        if region_prefix:
            chosen = f"India / Hindi {genre_suffix}" if (region_prefix == "India" and genre_suffix in ("Movies", "Music")) else f"{region_prefix} / {genre_suffix}"

    if chosen == "English / Entertainment" and hist_cat and hist_cat.lower() in DEFAULT_ALLOWED_CATEGORIES:
        chosen = hist_cat

    chosen = normalize_category_label(chosen)
    if chosen.lower() not in DEFAULT_ALLOWED_CATEGORIES:
        chosen = "English / Entertainment"

    return chosen, {
        "canonical_key": can_key,
        "epg_used": bool(epg_clean),
        "language": lang_norm,
        "country": inferred_country or ctry_norm,
        "historical_used": bool(hist_cat and chosen == hist_cat),
    }


def auto_correct_channel_category(
    channel_name: str,
    raw_group: str,
    stream_url: str,
    epg_name: str = "",
    language: str = "",
    country: str = "",
    historical_category: str = "",
) -> Tuple[str, bool]:
    _, _, auth_cat = resolve_canonical_channel(channel_name or epg_name, stream_url)
    if auth_cat:
        corrected = auth_cat
    else:
        corrected, _ = detect_intelligent_category(
            channel_name=channel_name,
            epg_name=epg_name,
            language=language,
            country=country,
            original_source_category=raw_group,
            stream_url=stream_url,
            historical_category=historical_category,
        )
    raw_norm = re.sub(r"\s+", " ", str(raw_group or "").strip().lower())
    return corrected, bool(raw_norm) and (raw_norm != corrected.lower())


# =====================================================================
# C. SMART STREAM RANKING
# =====================================================================
def compute_stream_rank_score(
    stream: Dict[str, Any],
    stream_stats: Dict[str, Any],
    host_blocked: bool = False,
) -> float:
    avail_pts = 0.0 if host_blocked else 25.0
    lat = int(stream.get("latency_ms", 9999))
    lat_pts = 20.0 if lat <= 400 else (17.0 if lat <= 1000 else (13.0 if lat <= 2500 else (8.0 if lat <= 5000 else 3.0)))
    kind = str(stream.get("kind") or "media").lower()
    fmt_pts = {"hls": 15.0, "dash": 13.0, "ts": 11.0, "media": 8.0}.get(kind, 7.0)
    qual = str(stream.get("quality") or "STD").upper()
    res_pts = {"4K": 15.0, "FHD": 14.0, "HD": 12.0, "STD": 8.0, "SD": 6.0}.get(qual, 8.0)

    rec = stream_stats.get(stream.get("url", "")) if isinstance(stream_stats, dict) else None
    if isinstance(rec, dict) and int(rec.get("checks", 0)) > 0:
        checks = max(1, int(rec.get("checks", 1)))
        ok_runs = int(rec.get("successes", 1))
        recent_fails = int(rec.get("recent_failures", 0))
        stability_ratio = max(0.0, min(1.0, ok_runs / float(checks)))
        fail_rate = max(0.0, min(1.0, recent_fails / float(min(checks, 10))))
    else:
        stability_ratio = 0.85
        fail_rate = 0.0

    return round(avail_pts + lat_pts + fmt_pts + res_pts + round(15.0 * stability_ratio, 2) + round(10.0 * (1.0 - fail_rate), 2), 2)


# =====================================================================
# 3. SMART CHANNEL INTELLIGENCE ENGINE
# =====================================================================
def _detect_auth_drm_status(url: str, headers: Dict[str, str], text: str) -> str:
    low_t = (text or "").lower()
    low_u = (url or "").lower()
    if has_drm(low_t):
        return "drm_protected"
    is_exp, exp_rsn = detect_expired_stream(url, low_t, headers)
    if is_exp and any(tok in exp_rsn for tok in ("token", "unauthorized", "forbidden", "login", "sign_in", "auth")):
        return "auth_required"
    if any(k in low_u for k in ("token=", "auth=", "jwt=", "sig=", "hdnts=")):
        return "token_or_auth_param"
    return "open_unauthenticated"


def build_and_save_channel_intelligence(
    approved_channels: List[Dict[str, Any]],
    stream_stats: Dict[str, Any],
    now_ts: int,
) -> Dict[str, Any]:
    prev_intel = load_json_dict(CHANNEL_INTELLIGENCE_JSON)
    prev_channels: Dict[str, Dict[str, Any]] = prev_intel.get("channels") if isinstance(prev_intel.get("channels"), dict) else {}

    grouped: Dict[str, List[Dict[str, Any]]] = {}
    for ch in approved_channels:
        ck = str(ch.get("canonical_key") or resolve_canonical_channel(ch.get("name", ""), ch.get("url", ""))[0]).strip()
        if not ck:
            continue
        matched_ck = _fuzzy_match_existing_canonical(ck, str(ch.get("name") or ""), prev_channels) or ck
        grouped.setdefault(matched_ck, []).append(ch)

    all_keys = set(prev_channels.keys()) | set(grouped.keys())
    out_channels: Dict[str, Dict[str, Any]] = {}
    total_raw_urls_merged = 0

    for ck in sorted(all_keys):
        prev = prev_channels.get(ck) if isinstance(prev_channels.get(ck), dict) else {}
        variants = sorted(grouped.get(ck, []), key=lambda c: (-float(c.get("rank_score", 0.0)), int(c.get("latency_ms", 999999))))
        total_raw_urls_merged += len(variants)

        alt_names: List[str] = [str(a) for a in (prev.get("alternative_names") or []) if str(a).strip()]
        for v in variants:
            nm = str(v.get("name") or "").strip()
            if nm and nm not in alt_names:
                alt_names.append(nm)

        if variants:
            primary_ch = variants[0]
            display_name = str(primary_ch.get("name") or prev.get("channel_name") or ck).strip()
            if display_name in alt_names:
                alt_names = [a for a in alt_names if a != display_name]
            primary_url = str(primary_ch.get("url") or "").strip()
            backup_urls: List[str] = []
            seen_u: Set[str] = {primary_url}
            for v in variants[1:]:
                bu = str(v.get("url") or "").strip()
                if bu and bu not in seen_u:
                    seen_u.add(bu)
                    backup_urls.append(bu)
            for old_bu in (prev.get("backup_urls") or []):
                bu = str(old_bu or "").strip()
                if bu and bu not in seen_u:
                    seen_u.add(bu)
                    backup_urls.append(bu)
            backup_urls = backup_urls[:MAX_BACKUPS_PER_CHANNEL]

            domains_set: Set[str] = {str(d) for d in (prev.get("source_domains") or []) if str(d).strip()}
            for v in variants:
                for cand_u in (v.get("url"), v.get("final_url"), v.get("source_url")):
                    dom = extract_domain(str(cand_u or ""))
                    if dom and not dom.endswith(".m3u") and not dom.endswith(".json"):
                        domains_set.add(dom)

            country = str(primary_ch.get("country") or prev.get("country") or "INTL")
            language = str(primary_ch.get("language") or prev.get("language") or "English")
            category = normalize_category_label(str(primary_ch.get("group") or prev.get("category") or "English / Entertainment"))
            epg_id = str(primary_ch.get("epg_id") or prev.get("epg_id") or re.sub(r"[^a-z0-9]+", ".", ck).strip("."))
            stream_type = str(primary_ch.get("kind") or prev.get("stream_type") or "media")
            auth_drm_status = str(primary_ch.get("auth_drm_status") or prev.get("auth_drm_status") or "open_unauthenticated")
            last_verified_at = now_ts
            is_up_this_run = 1
            status = "ACTIVE"
        else:
            display_name = str(prev.get("channel_name") or ck)
            primary_url = str(prev.get("primary_url") or "")
            backup_urls = [str(u).strip() for u in (prev.get("backup_urls") or []) if str(u).strip()][:MAX_BACKUPS_PER_CHANNEL]
            domains_set = {str(d) for d in (prev.get("source_domains") or []) if str(d).strip()}
            country = str(prev.get("country") or "INTL")
            language = str(prev.get("language") or "English")
            category = normalize_category_label(str(prev.get("category") or "English / Entertainment"))
            epg_id = str(prev.get("epg_id") or re.sub(r"[^a-z0-9]+", ".", ck).strip("."))
            stream_type = str(prev.get("stream_type") or "media")
            auth_drm_status = str(prev.get("auth_drm_status") or "open_unauthenticated")
            last_verified_at = int(prev.get("last_verified_at") or 0)
            is_up_this_run = 0
            status = str(prev.get("status") or "OFFLINE")

        hist_list: List[Dict[str, Any]] = list(prev.get("uptime_history") or [])
        hist_list.append({"ts": now_ts, "utc": format_utc_timestamp(now_ts), "up": bool(is_up_this_run), "url_count": len(variants)})
        hist_list = hist_list[-MAX_UPTIME_HISTORY_LEN:]
        up_runs = sum(1 for h in hist_list if h.get("up"))
        uptime_pct = round((up_runs / float(max(1, len(hist_list)))) * 100.0, 1)

        out_channels[ck] = {
            "canonical_key": ck, "channel_name": display_name, "alternative_names": alt_names[-15:],
            "country": country, "language": language, "category": category, "epg_id": epg_id,
            "status": status, "primary_url": primary_url, "backup_urls": backup_urls,
            "total_urls_found_this_run": len(variants), "source_domains": sorted(domains_set),
            "last_verified_at": last_verified_at,
            "last_verified_utc": format_utc_timestamp(last_verified_at) if last_verified_at else "",
            "uptime_pct": uptime_pct, "uptime_history": hist_list,
            "stream_type": stream_type, "auth_drm_status": auth_drm_status,
        }

    payload = {
        "updated_at": now_ts, "updated_at_utc": format_utc_timestamp(now_ts),
        "summary": {
            "unique_channel_identities": len(out_channels),
            "active_channel_identities": sum(1 for c in out_channels.values() if c.get("status") == "ACTIVE"),
            "raw_verified_urls_grouped": total_raw_urls_merged,
            "dedup_compression_ratio": round(total_raw_urls_merged / float(max(1, len(grouped))), 2),
        },
        "channels": out_channels,
    }
    atomic_write_json(CHANNEL_INTELLIGENCE_JSON, payload, compact=True)
    return payload


# =====================================================================
# B. ENHANCED CHANNEL RECOVERY ENGINE
# =====================================================================
def _fuzzy_match_existing_canonical(
    candidate_key: str,
    candidate_name: str,
    known_records: Dict[str, Dict[str, Any]],
    threshold: float = 0.86,
) -> Optional[str]:
    if not candidate_key:
        return None
    if candidate_key in known_records:
        return candidate_key
    cand_norm = normalize_channel_key(candidate_name or candidate_key)
    best_ck: Optional[str] = None
    best_score = 0.0
    for ck, rec in known_records.items():
        if not isinstance(rec, dict):
            continue
        aliases = (
            [ck, str(rec.get("display_name") or ""), str(rec.get("channel_name") or "")]
            + [str(a) for a in (rec.get("aliases") or [])]
            + [str(a) for a in (rec.get("alternative_names") or [])]
        )
        for al in aliases:
            al_norm = normalize_channel_key(al)
            if not al_norm:
                continue
            if cand_norm == al_norm:
                return ck
            ratio = difflib.SequenceMatcher(None, cand_norm, al_norm).ratio()
            if ratio >= threshold and ratio > best_score:
                best_score = ratio
                best_ck = ck
    return best_ck


def _append_channel_history(rec: Dict[str, Any], now_ts: int, action: str, from_url: str = "", to_url: str = "", note: str = "") -> None:
    hist = rec.get("recovery_history")
    if not isinstance(hist, list):
        hist = []
    hist.append({
        "timestamp": now_ts, "timestamp_utc": format_utc_timestamp(now_ts),
        "action": action, "from_url": from_url, "to_url": to_url, "note": note,
    })
    rec["recovery_history"] = hist[-MAX_HISTORY_EVENTS_PER_CHANNEL:]


def update_channel_recovery_engine(
    previous_channels: List[Dict[str, Any]],
    active_approved_channels: List[Dict[str, Any]],
    now_ts: int,
    stream_stats: Optional[Dict[str, Any]] = None,
) -> Tuple[Dict[str, Any], Dict[str, int], List[Dict[str, Any]]]:
    q_data = load_json_dict(RECOVERY_QUEUE_JSON)
    queue_map: Dict[str, Dict[str, Any]] = {
        k: dict(v) for k, v in (q_data.get("channels") or {}).items() if isinstance(v, dict)
    }

    grouped_active: Dict[str, List[Dict[str, Any]]] = {}
    for ch in active_approved_channels:
        raw_ck = str(ch.get("canonical_key") or resolve_canonical_channel(ch.get("name", ""), ch.get("url", ""))[0])
        matched_ck = _fuzzy_match_existing_canonical(raw_ck, str(ch.get("name") or ""), queue_map) or raw_ck
        ch_copy = dict(ch)
        ch_copy["canonical_key"] = matched_ck
        grouped_active.setdefault(matched_ck, []).append(ch_copy)

    for ck in grouped_active:
        grouped_active[ck].sort(key=lambda c: (-float(c.get("rank_score", 0.0)), int(c.get("latency_ms", 999999))))

    prev_by_key: Dict[str, Dict[str, Any]] = {}
    for ch in previous_channels:
        raw_ck = str(ch.get("canonical_key") or resolve_canonical_channel(ch.get("name", ""), ch.get("url", ""))[0])
        matched_ck = _fuzzy_match_existing_canonical(raw_ck, str(ch.get("name") or ""), queue_map) or raw_ck
        if matched_ck and matched_ck not in prev_by_key:
            prev_by_key[matched_ck] = ch

    recovered_now = queued_now = grace_kept_now = backup_promoted_now = 0

    for ck, variants in grouped_active.items():
        primary_ch = variants[0]
        primary_url = str(primary_ch.get("url") or "").strip()
        prev_rec = queue_map.get(ck) or {}
        prev_status = str(prev_rec.get("status") or "")
        prev_active_url = str(prev_rec.get("active_url") or prev_rec.get("last_known_url") or "").strip()

        aliases: List[str] = list(prev_rec.get("aliases") or [])
        for v in variants:
            v_nm = str(v.get("name") or "").strip()
            if v_nm and v_nm not in aliases:
                aliases.append(v_nm)

        dead_urls: List[Dict[str, Any]] = list(prev_rec.get("dead_urls") or [])
        dead_url_set = {str(d.get("url") or "").strip() for d in dead_urls if isinstance(d, dict)}

        backup_candidates: List[str] = []
        seen_u: Set[str] = {primary_url}
        for v in variants[1:]:
            bu = str(v.get("url") or "").strip()
            if bu and bu not in seen_u and bu not in dead_url_set:
                seen_u.add(bu)
                backup_candidates.append(bu)
        for old_bu in (prev_rec.get("backup_urls") or []):
            bu = str(old_bu or "").strip()
            if bu and bu not in seen_u and bu not in dead_url_set:
                seen_u.add(bu)
                backup_candidates.append(bu)
        backup_urls = backup_candidates[:MAX_BACKUPS_PER_CHANNEL]

        rec_entry: Dict[str, Any] = {
            "canonical_key": ck,
            "display_name": primary_ch.get("name", prev_rec.get("display_name", ck)),
            "aliases": aliases[-15:],
            "category": normalize_category_label(primary_ch.get("group", prev_rec.get("category", ""))),
            "status": "ACTIVE",
            "active_url": primary_url,
            "last_known_url": primary_url,
            "backup_urls": backup_urls,
            "dead_urls": dead_urls[-15:],
            "offline_since": 0,
            "missed_runs": 0,
            "recovered_at": int(prev_rec.get("recovered_at", 0)),
            "recovery_count": int(prev_rec.get("recovery_count", 0)),
            "recovered_via_source": str(prev_rec.get("recovered_via_source") or ""),
            "last_seen_active": now_ts,
            "recovery_history": list(prev_rec.get("recovery_history") or []),
        }

        if prev_status in ("RECOVERY_PENDING", "OFFLINE", "DEGRADED"):
            recovered_now += 1
            rec_entry["recovery_count"] += 1
            rec_entry["recovered_at"] = now_ts
            rec_entry["recovered_via_source"] = str(primary_ch.get("source_url") or "")
            _append_channel_history(rec_entry, now_ts, "revived_from_new_source", prev_active_url, primary_url, f"Recovered from {prev_status}")
        elif not prev_rec:
            _append_channel_history(rec_entry, now_ts, "registered", to_url=primary_url, note=f"Discovered with {len(backup_urls)} backup(s).")
        elif prev_active_url and prev_active_url != primary_url:
            _append_channel_history(rec_entry, now_ts, "primary_stream_switched", prev_active_url, primary_url, "Promoted higher-ranked stream URL.")

        queue_map[ck] = rec_entry

    for ck in (set(queue_map.keys()) | set(prev_by_key.keys())):
        if ck in grouped_active:
            continue
        existing = dict(queue_map.get(ck) or {})
        prev_ch = prev_by_key.get(ck) or {}
        if not existing and not prev_ch:
            continue

        missed = int(existing.get("missed_runs", 0)) + 1
        last_url = str(existing.get("active_url") or existing.get("last_known_url") or prev_ch.get("url") or "").strip()
        backups = [str(u).strip() for u in (existing.get("backup_urls") or []) if str(u).strip()]
        dead_urls = list(existing.get("dead_urls") or [])

        rec_entry = {
            "canonical_key": ck,
            "display_name": prev_ch.get("name") or existing.get("display_name") or ck,
            "aliases": list(existing.get("aliases") or []),
            "category": normalize_category_label(prev_ch.get("group") or existing.get("category") or "English / Entertainment"),
            "status": existing.get("status") or "DEGRADED",
            "active_url": last_url,
            "last_known_url": last_url,
            "backup_urls": backups,
            "dead_urls": dead_urls[-15:],
            "offline_since": int(existing.get("offline_since") or now_ts),
            "missed_runs": missed,
            "recovered_at": int(existing.get("recovered_at", 0)),
            "recovery_count": int(existing.get("recovery_count", 0)),
            "recovered_via_source": str(existing.get("recovered_via_source") or ""),
            "last_seen_active": int(existing.get("last_seen_active", 0)),
            "recovery_history": list(existing.get("recovery_history") or []),
        }

        if missed < CHANNEL_FAIL_THRESHOLD and last_url:
            rec_entry["status"] = "DEGRADED"
            grace_kept_now += 1
            _append_channel_history(rec_entry, now_ts, "transient_failure_grace_kept", last_url, last_url, f"Missed {missed}/{CHANNEL_FAIL_THRESHOLD} runs.")
            queue_map[ck] = rec_entry
            continue

        if last_url and not any(isinstance(d, dict) and d.get("url") == last_url for d in dead_urls):
            dead_urls.append({"url": last_url, "failed_at": now_ts, "failed_at_utc": format_utc_timestamp(now_ts), "reason": f"missed_{missed}_consecutive_runs"})
            rec_entry["dead_urls"] = dead_urls[-15:]

        if backups:
            promoted_url = backups.pop(0)
            rec_entry["backup_urls"] = backups
            rec_entry["active_url"] = promoted_url
            rec_entry["last_known_url"] = promoted_url
            rec_entry["status"] = "DEGRADED"
            rec_entry["missed_runs"] = max(1, CHANNEL_FAIL_THRESHOLD - 1)
            rec_entry["recovery_count"] = int(rec_entry.get("recovery_count", 0)) + 1
            rec_entry["recovered_at"] = now_ts
            backup_promoted_now += 1
            _append_channel_history(rec_entry, now_ts, "backup_promoted", last_url, promoted_url, f"Promoted backup ({len(backups)} remaining).")
            queue_map[ck] = rec_entry
            continue

        if existing.get("status") != "RECOVERY_PENDING":
            queued_now += 1
        rec_entry["status"] = "RECOVERY_PENDING"
        _append_channel_history(rec_entry, now_ts, "marked_offline_preserved", last_url, "", f"Offline after {missed} missed runs.")
        queue_map[ck] = rec_entry

    enriched_export_channels: List[Dict[str, Any]] = []
    seen_export_urls: Set[str] = set()

    for ch in active_approved_channels:
        u = str(ch.get("url") or "").strip()
        uk = normalize_url_key(u)
        if u and uk and uk not in seen_export_urls:
            seen_export_urls.add(uk)
            enriched_export_channels.append(ch)

    for ck, rec in queue_map.items():
        if str(rec.get("status") or "") not in ("ACTIVE", "DEGRADED"):
            continue
        act_u = str(rec.get("active_url") or "").strip()
        act_k = normalize_url_key(act_u)
        if act_u and act_k and act_k not in seen_export_urls:
            seen_export_urls.add(act_k)
            fallback_item = {
                "name": rec.get("display_name") or ck,
                "canonical_key": ck, "composite_identity": ck,
                "quality": detect_stream_quality(str(rec.get("display_name") or ""), act_u),
                "group": normalize_category_label(rec.get("category") or "English / Entertainment"),
                "url": act_u, "final_url": act_u,
                "kind": "hls" if ".m3u8" in act_u.lower() else "media",
                "latency_ms": 2500,
                "source_url": rec.get("recovered_via_source") or "recovery_grace_cache",
                "status": "APPROVED_CHANNEL",
            }
            fallback_item["rank_score"] = max(10.0, compute_stream_rank_score(fallback_item, stream_stats or {}) - (int(rec.get("missed_runs", 0)) * 5.0))
            enriched_export_channels.append(fallback_item)

        for b_idx, b_u in enumerate(rec.get("backup_urls") or []):
            bu_clean = str(b_u or "").strip()
            bu_k = normalize_url_key(bu_clean)
            if not bu_clean or not bu_k or bu_k in seen_export_urls:
                continue
            seen_export_urls.add(bu_k)
            b_item = {
                "name": rec.get("display_name") or ck,
                "canonical_key": ck, "composite_identity": ck,
                "quality": detect_stream_quality(str(rec.get("display_name") or ""), bu_clean),
                "group": normalize_category_label(rec.get("category") or "English / Entertainment"),
                "url": bu_clean, "final_url": bu_clean,
                "kind": "hls" if ".m3u8" in bu_clean.lower() else "media",
                "latency_ms": 3000 + (b_idx * 250),
                "source_url": "stored_backup_pool",
                "status": "APPROVED_CHANNEL",
            }
            b_item["rank_score"] = max(5.0, compute_stream_rank_score(b_item, stream_stats or {}) - 10.0 - b_idx)
            enriched_export_channels.append(b_item)

    pending_total = sum(1 for v in queue_map.values() if v.get("status") == "RECOVERY_PENDING")
    degraded_total = sum(1 for v in queue_map.values() if v.get("status") == "DEGRADED")
    active_total = sum(1 for v in queue_map.values() if v.get("status") == "ACTIVE")

    out_payload = {
        "updated_at": now_ts, "updated_at_utc": format_utc_timestamp(now_ts),
        "summary": {
            "active_channels": active_total, "degraded_grace_channels": degraded_total,
            "recovery_pending_channels": pending_total, "newly_queued_this_run": queued_now,
            "recovered_this_run": recovered_now, "backups_promoted_this_run": backup_promoted_now,
            "grace_kept_this_run": grace_kept_now,
        },
        "channels": queue_map,
    }
    atomic_write_json(RECOVERY_QUEUE_JSON, out_payload, compact=True)
    return out_payload, {
        "active": active_total, "degraded_grace": degraded_total, "pending": pending_total,
        "newly_queued": queued_now, "recovered": recovered_now, "backups_promoted": backup_promoted_now,
    }, enriched_export_channels


# =====================================================================
# E. SOURCE INTELLIGENCE DATABASE
# =====================================================================
def update_source_intelligence_db(
    source_metrics: Dict[str, Dict[str, Any]],
    approved_channels: List[Dict[str, Any]],
    previous_known_canonicals: Set[str],
    now_ts: int,
) -> Dict[str, Any]:
    db = load_json_dict(SOURCE_INTELLIGENCE_JSON)
    sources_db: Dict[str, Dict[str, Any]] = {
        k: dict(v) for k, v in (db.get("sources") or {}).items() if isinstance(v, dict)
    }

    active_by_src: Dict[str, List[Dict[str, Any]]] = {}
    for ch in approved_channels:
        su = str(ch.get("source_url") or "").strip()
        if su:
            active_by_src.setdefault(su, []).append(ch)

    for src_u, m in source_metrics.items():
        if src_u == str(LAST_GOOD_PLAYLIST_M3U):
            continue
        prev = sources_db.get(src_u) or {}
        first_seen = int(prev.get("first_seen_at") or now_ts)
        extracted_now = int(m.get("extracted_urls", 0))
        active_list = active_by_src.get(src_u, [])
        active_now = len(active_list)
        dead_now = max(0, extracted_now - active_now)
        new_canonicals_now = len({
            str(c.get("canonical_key")) for c in active_list
            if c.get("canonical_key") and str(c.get("canonical_key")) not in previous_known_canonicals
        })
        succeeded_now = active_now > 0 or bool(m.get("feed_ok", False))
        last_success = now_ts if succeeded_now else int(prev.get("last_success_at", 0))
        active_days = round(max(0.0, (last_success - first_seen) / 86400.0), 2) if last_success >= first_seen and last_success > 0 else 0.0

        sources_db[src_u] = {
            "source_type": m.get("source_type", prev.get("source_type", "unknown")),
            "first_seen_at": first_seen, "last_checked_at": now_ts, "last_success_at": last_success,
            "active_days": active_days, "total_channels_given": int(prev.get("total_channels_given", 0)) + extracted_now,
            "active_channels": active_now, "dead_channels": dead_now,
            "new_channels_found_this_run": new_canonicals_now,
            "total_new_channels_found": int(prev.get("total_new_channels_found", 0)) + new_canonicals_now,
            "success_runs": int(prev.get("success_runs", 0)) + (1 if active_now > 0 else 0),
            "total_runs": int(prev.get("total_runs", 0)) + 1,
        }

    out = {"updated_at": now_ts, "total_sources": len(sources_db), "sources": sources_db}
    atomic_write_json(SOURCE_INTELLIGENCE_JSON, out, compact=True)
    return out


# =====================================================================
# GRANULAR STREAM METRICS & H. HISTORICAL PERFORMANCE DASHBOARD
# =====================================================================
def classify_rejection_bucket(outcome_reason: str) -> str:
    rsn = (outcome_reason or "").lower()
    if "drm_protected" in rsn:
        return "drm_protected"
    if any(tok in rsn for tok in ("http_401", "http_403", "unauthorized", "forbidden", "login", "sign_in", "token", "expired")):
        return "auth_required"
    if any(tok in rsn for tok in ("http_404", "http_410", "invalid_url", "malformed", "non_media_extension")):
        return "permanently_dead"
    return "temporarily_unavailable"


def build_detailed_stream_metrics(
    approved_channels: List[Dict[str, Any]],
    pipeline_results: Dict[str, Tuple[bool, Optional[Dict[str, Any]], str]],
    stream_stats: Dict[str, Any],
    now_ts: int,
) -> Dict[str, Any]:
    unique_channel_identities: Set[str] = set()
    unique_playable_urls: Set[str] = set()
    unique_primary_channels: Set[str] = set()

    for ch in approved_channels:
        ck = str(ch.get("canonical_key") or "").strip()
        nu = normalize_url_key(str(ch.get("url") or ""))
        if ck:
            unique_channel_identities.add(ck)
            unique_primary_channels.add(ck)
        if nu:
            unique_playable_urls.add(nu)

    recently_verified_count = 0
    if isinstance(stream_stats, dict):
        for _, srec in stream_stats.items():
            if not isinstance(srec, dict):
                continue
            last_chk = int(srec.get("last_checked", 0))
            last_ok = int(srec.get("last_success", last_chk))
            if int(srec.get("recent_failures", 0)) == 0 and (now_ts - max(last_chk, last_ok)) <= RECENT_VERIFIED_WINDOW_SEC:
                recently_verified_count += 1

    if recently_verified_count == 0 and approved_channels:
        recently_verified_count = len(unique_playable_urls)

    buckets = {"temporarily_unavailable": 0, "permanently_dead": 0, "drm_protected": 0, "auth_required": 0}
    for _, (is_ok, _, reason) in pipeline_results.items():
        if not is_ok:
            b = classify_rejection_bucket(reason)
            buckets[b] = buckets.get(b, 0) + 1

    fast_verified_at_ts = int(os.getenv("FAST_PREMIUM_VERIFIED_AT", str(now_ts)))
    fast_premium_count = sum(
        1 for ch in approved_channels
        if any(brand in str(ch.get("name") or "").strip().lower() for brand in FAST_PREMIUM_BRANDS)
    )

    return {
        "updated_at_epoch": now_ts, "updated_at_utc": format_utc_timestamp(now_ts),
        "active_streams": len(approved_channels),
        "unique_primary_channels": len(unique_primary_channels),
        "unique_channel_identities": len(unique_channel_identities),
        "unique_playable_stream_urls": len(unique_playable_urls),
        "verified_streams": len(unique_playable_urls),
        "recently_verified_streams": recently_verified_count,
        "recently_verified_window_hours": round(RECENT_VERIFIED_WINDOW_SEC / 3600.0, 1),
        "temporarily_unavailable_streams": buckets["temporarily_unavailable"],
        "permanently_dead_streams": buckets["permanently_dead"],
        "drm_protected_streams": buckets["drm_protected"],
        "auth_required_streams": buckets["auth_required"],
        "fast_premium_brand_streams": {
            "verified_count": fast_premium_count,
            "verification_criteria": FAST_PREMIUM_CRITERIA,
            "verified_at_epoch": fast_verified_at_ts,
            "verified_at_utc": format_utc_timestamp(fast_verified_at_ts),
        },
    }


def update_historical_performance_dashboard(
    approved_channels: List[Dict[str, Any]],
    recovery_queue_data: Dict[str, Any],
    source_intel_data: Dict[str, Any],
    now_ts: int,
    stream_metrics: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    hist = load_json_dict(PERFORMANCE_HISTORY_JSON)
    runs_log: List[Dict[str, Any]] = hist.get("runs") if isinstance(hist.get("runs"), list) else []

    cat_by_canonical: Dict[str, str] = {}
    for ch in approved_channels:
        ck = str(ch.get("canonical_key") or "").strip()
        grp = normalize_category_label(str(ch.get("group") or "").strip())
        if ck and grp and ck not in cat_by_canonical:
            cat_by_canonical[ck] = grp
            HISTORICAL_CATEGORY_CACHE[ck] = grp

    runs_log.append({
        "ts": now_ts, "active_canonicals": sorted(cat_by_canonical.keys()),
        "category_by_canonical": cat_by_canonical, "approved_streams": len(approved_channels),
    })

    cutoff_90d = now_ts - (90 * 86400)
    runs_log = [r for r in runs_log if int(r.get("ts", 0)) >= cutoff_90d][-1500:]
    atomic_write_json(PERFORMANCE_HISTORY_JSON, {"updated_at": now_ts, "runs": runs_log}, compact=True)

    q_channels = (recovery_queue_data.get("channels") or {}) if isinstance(recovery_queue_data, dict) else {}
    src_db = (source_intel_data.get("sources") or {}) if isinstance(source_intel_data, dict) else {}
    s_metrics = stream_metrics or build_detailed_stream_metrics(approved_channels, {}, {}, now_ts)
    fast_info = s_metrics.get("fast_premium_brand_streams") or {}

    def window_stats(days: int) -> Dict[str, Any]:
        cutoff = now_ts - (days * 86400)
        w_runs = [r for r in runs_log if int(r.get("ts", 0)) >= cutoff]
        total_w_runs = max(1, len(w_runs))
        appearances: Dict[str, int] = {}
        for r in w_runs:
            for ck in (r.get("active_canonicals") or []):
                appearances[ck] = appearances.get(ck, 0) + 1

        always_active: List[Dict[str, Any]] = []
        flapping: List[Dict[str, Any]] = []

        for ck, count in appearances.items():
            uptime_pct = round((count / float(total_w_runs)) * 100.0, 1)
            q_rec = q_channels.get(ck) or {}
            rec_cnt = int(q_rec.get("recovery_count", 0))
            disp = str(q_rec.get("display_name") or ck)
            entry = {
                "canonical_key": ck, "name": disp, "uptime_pct": uptime_pct,
                "active_runs": count, "total_runs": len(w_runs), "recovery_count": rec_cnt,
            }
            if uptime_pct >= 85.0:
                always_active.append(entry)
            if rec_cnt >= 1 or (20.0 <= uptime_pct < 75.0):
                flapping.append(entry)

        always_active.sort(key=lambda x: (-x["uptime_pct"], x["name"]))
        flapping.sort(key=lambda x: (-x["recovery_count"], x["uptime_pct"]))
        return {
            "window_days": days, "runs_recorded": len(w_runs),
            "avg_active_channels": round(sum(len(r.get("active_canonicals") or []) for r in w_runs) / float(total_w_runs), 1),
            "top_reliable_channels": always_active[:15], "frequently_flapping_channels": flapping[:15],
        }

    top_sources: List[Dict[str, Any]] = []
    for su, srec in src_db.items():
        if not isinstance(srec, dict):
            continue
        tot_r = max(1, int(srec.get("total_runs", 1)))
        succ_r = int(srec.get("success_runs", 0))
        top_sources.append({
            "source_url": su, "active_channels": int(srec.get("active_channels", 0)),
            "dead_channels": int(srec.get("dead_channels", 0)),
            "active_days": float(srec.get("active_days", 0.0)),
            "reliability_pct": round((succ_r / float(tot_r)) * 100.0, 1),
            "new_channels_found": int(srec.get("total_new_channels_found", 0)),
        })
    top_sources.sort(key=lambda x: (-x["active_channels"], -x["reliability_pct"], -x["active_days"]))

    dashboard = {
        "updated_at": now_ts, "updated_at_utc": format_utc_timestamp(now_ts),
        "stream_metrics": s_metrics,
        "windows": {"7d": window_stats(7), "30d": window_stats(30), "90d": window_stats(90)},
        "top_performing_sources": top_sources[:20],
    }
    atomic_write_json(PERFORMANCE_DASHBOARD_JSON, dashboard)

    w7, w30, w90 = dashboard["windows"]["7d"], dashboard["windows"]["30d"], dashboard["windows"]["90d"]
    md_lines = [
        "# IPTV Historical Performance Dashboard", "",
        f"- **Updated At:** `{format_utc_timestamp(now_ts)}` (`{now_ts}`)", "",
        "## Granular Stream & Identity Breakdown", "",
        "| Metric | Count | Notes / Scope |", "| :--- | :---: | :--- |",
        f"| **Active Streams** | `{s_metrics['active_streams']}` | Current playlist entries |",
        f"| **Unique Primary Channels** | `{s_metrics['unique_primary_channels']}` | Distinct primary channels selected |",
        f"| **Unique Channel Identities** | `{s_metrics['unique_channel_identities']}` | Distinct canonical channel IDs |",
        f"| **Unique Playable Stream URLs** | `{s_metrics['unique_playable_stream_urls']}` | Deduplicated playable stream URLs |",
        f"| **Verified Streams** | `{s_metrics['verified_streams']}` | Passed full verification pipeline |",
        f"| **Recently Verified Streams** | `{s_metrics['recently_verified_streams']}` | Verified within `{s_metrics['recently_verified_window_hours']}h` window |",
        f"| **Temporarily Unavailable Streams** | `{s_metrics['temporarily_unavailable_streams']}` | Transient errors, timeouts, or backoff |",
        f"| **Permanently Dead Streams** | `{s_metrics['permanently_dead_streams']}` | Dead / 404 / 410 / malformed streams |",
        f"| **DRM-Protected Streams** | `{s_metrics['drm_protected_streams']}` | Widevine / PlayReady / Sample-AES / CENC |",
        f"| **Authentication-Required Streams** | `{s_metrics['auth_required_streams']}` | Auth / login / token / 401 / 403 required |", "",
        "## FAST Premium-Brand Verification Audit",
        f"- **Verified FAST Premium-Brand Streams:** `{fast_info.get('verified_count', 0)}`",
        f"- **Verification Criteria:** {fast_info.get('verification_criteria', FAST_PREMIUM_CRITERIA)}",
        f"- **Last Verified Timestamp:** `{fast_info.get('verified_at_utc', format_utc_timestamp(now_ts))}`", "",
        "## Rolling Window Averages",
        f"- **7-Day Avg Active Channels:** `{w7['avg_active_channels']}` ({w7['runs_recorded']} runs)",
        f"- **30-Day Avg Active Channels:** `{w30['avg_active_channels']}` ({w30['runs_recorded']} runs)",
        f"- **90-Day Avg Active Channels:** `{w90['avg_active_channels']}` ({w90['runs_recorded']} runs)", "",
        "## Most Reliable Channels (30 Days)",
    ]
    for row in w30["top_reliable_channels"][:10]:
        md_lines.append(f"- **{row['name']}**: `{row['uptime_pct']}%` uptime ({row['active_runs']}/{row['total_runs']} runs)")
    md_lines.extend(["", "## Frequently Offline / Recovering Channels (30 Days)"])
    for row in w30["frequently_flapping_channels"][:10]:
        md_lines.append(f"- **{row['name']}**: `{row['uptime_pct']}%` uptime, recoveries=`{row['recovery_count']}`")
    md_lines.extend(["", "## Top Performing Sources"])
    for srow in top_sources[:10]:
        md_lines.append(f"- `{srow['source_url']}` - active=`{srow['active_channels']}`, reliability=`{srow['reliability_pct']}%`, active_days=`{srow['active_days']}`")
    atomic_write_text(PERFORMANCE_DASHBOARD_MD, "\n".join(md_lines) + "\n")
    return dashboard


# =====================================================================
# DISCOVERY FAILURE MANAGEMENT & SOURCE RECOVERY TRACKING
# =====================================================================
def load_failure_state(path: Path = FAILURE_STATE_JSON) -> Dict[str, Any]:
    data = load_json_dict(path)
    if isinstance(data.get("sources"), dict):
        data.setdefault("recovery_stats", {
            "total_recoveries": 0, "recovered_from_temporary": 0,
            "recovered_from_permanent": 0, "last_recovery_at": 0, "last_recovered_source": "",
        })
        return data
    return {
        "updated_at": 0,
        "recovery_stats": {
            "total_recoveries": 0, "recovered_from_temporary": 0,
            "recovered_from_permanent": 0, "last_recovery_at": 0, "last_recovered_source": "",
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
    if any(tok in low_r for tok in ("404", "410", "invalid_url", "malformed", "non_media_extension")) and consecutive_failures >= 2:
        return STATE_PERMANENT
    return STATE_TEMPORARY


def record_source_failure_outcome(
    state_data: Dict[str, Any], source_url: str, succeeded: bool, reason: str = "", now_ts: Optional[int] = None,
) -> Dict[str, Any]:
    src = (source_url or "").strip()
    if not src:
        return {}
    ts = int(now_ts if now_ts is not None else time.time())
    sources_map = state_data.setdefault("sources", {})
    rec_stats = state_data.setdefault("recovery_stats", {
        "total_recoveries": 0, "recovered_from_temporary": 0,
        "recovered_from_permanent": 0, "last_recovery_at": 0, "last_recovered_source": "",
    })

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
            "state": STATE_HEALTHY, "recovered_from": prev_state if was_failed else prev.get("recovered_from", ""),
            "consecutive_failures": 0, "total_failures": prev_total_fails, "last_reason": reason or "ok",
            "next_retry_at": 0, "retry_delay_sec": 0, "last_checked_at": ts, "last_success_at": ts,
            "recovery_count": prev_rec_count, "last_recovered_at": ts if was_failed else int(prev.get("last_recovered_at", 0)),
        }
        sources_map[src] = updated
        return updated

    consec = prev_consec + 1
    clean_rsn = (reason or "source_failed").strip()
    f_state = _classify_failure_state(consec, clean_rsn)
    delay_sec = PERMANENT_RECOVERY_PROBE_INTERVAL_SEC if f_state == STATE_PERMANENT else _compute_retry_delay_sec(consec, clean_rsn)

    updated = {
        "state": f_state, "recovered_from": prev.get("recovered_from", ""),
        "consecutive_failures": consec, "total_failures": prev_total_fails + 1, "last_reason": clean_rsn,
        "next_retry_at": ts + delay_sec, "retry_delay_sec": delay_sec, "last_checked_at": ts,
        "last_success_at": int(prev.get("last_success_at", 0)), "recovery_count": prev_rec_count,
        "last_recovered_at": int(prev.get("last_recovered_at", 0)),
    }
    sources_map[src] = updated
    return updated


def partition_sources_by_schedule(
    candidate_sources: Iterable[str],
    state_data: Dict[str, Any],
    now_ts: Optional[int] = None,
    verified_cache_snapshot: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    ts = int(now_ts if now_ts is not None else time.time())
    sources_map = state_data.get("sources") or {}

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
            (due_probes.append((next_retry, u)) if next_retry <= ts else skipped_perm.append(u))
        else:
            (due_retries.append((next_retry, u)) if next_retry <= ts else deferred_temp.append(u))

    due_retries.sort(key=lambda pair: pair[0])
    seen_norm: Set[str] = set()
    deduplicated_due_probes: List[Tuple[int, str]] = []
    for score, url in due_probes:
        norm = normalize_url_for_dedup(url)
        if not norm or is_url_in_cooldown(norm, cooldown_sec=STALE_SOURCE_AGE_SEC, force=bool(getattr(ARGS, "force", False)), cache_snapshot=verified_cache_snapshot) or norm in seen_norm:
            continue
        seen_norm.add(norm)
        deduplicated_due_probes.append((score, url))

    deduplicated_due_probes.sort(key=lambda pair: pair[0])
    retry_pending_batch = [u for _, u in due_retries[:MAX_RETRY_PENDING_PER_RUN]]
    overflow_retries = [u for _, u in due_retries[MAX_RETRY_PENDING_PER_RUN:]]
    recovery_probe_batch = [u for _, u in deduplicated_due_probes[:MAX_RECOVERY_PROBES_PER_RUN]]
    overflow_probes = [u for _, u in deduplicated_due_probes[MAX_RECOVERY_PROBES_PER_RUN:]]

    active_sources: List[str] = []
    seen_active: Set[str] = set()
    for u in fresh_or_healthy + retry_pending_batch + recovery_probe_batch:
        if u not in seen_active:
            seen_active.add(u)
            active_sources.append(u)

    return {
        "active_sources": active_sources, "retry_pending": retry_pending_batch,
        "recovery_probes": recovery_probe_batch,
        "deferred_temporary": deferred_temp + overflow_retries,
        "skipped_permanent": skipped_perm + overflow_probes,
    }


def summarize_failure_state(state_data: Dict[str, Any], now_ts: Optional[int] = None) -> Dict[str, Any]:
    ts = int(now_ts if now_ts is not None else time.time())
    sources_map = state_data.get("sources") or {}
    counts = {STATE_HEALTHY: 0, STATE_TEMPORARY: 0, STATE_RETRY_PENDING: 0, STATE_PERMANENT: 0, "total_failed": 0}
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
            counts[STATE_RETRY_PENDING if next_retry <= ts else STATE_TEMPORARY] += 1

    return {
        "updated_at": ts, "counts": counts,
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
                sleep_for = min(5.0, self.rate_limit_until - now)
        if sleep_for > 0:
            time.sleep(sleep_for)

    def record_http_429(self, url: str, retry_after_header: str = "") -> None:
        cooldown = RATE_LIMIT_COOLDOWN_SEC
        if retry_after_header:
            try:
                cooldown = max(2.0, min(30.0, float(retry_after_header.strip())))
            except ValueError as _exc:
                log(f"Ignored error: {type(_exc).__name__}: {_exc}")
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
_TLS_PIN_STATE = threading.local()


def _is_forbidden_ip(ip_obj: ipaddress._BaseAddress) -> bool:
    if isinstance(ip_obj, ipaddress.IPv6Address) and ip_obj.ipv4_mapped is not None:
        ip_obj = ip_obj.ipv4_mapped
    if (ip_obj.is_loopback or ip_obj.is_unspecified or ip_obj.is_private
            or ip_obj.is_link_local or ip_obj.is_multicast or ip_obj.is_reserved):
        return True
    if isinstance(ip_obj, ipaddress.IPv4Address):
        if ip_obj in ipaddress.IPv4Network("100.64.0.0/10") or ip_obj in ipaddress.IPv4Network("198.18.0.0/15"):
            return True
    elif isinstance(ip_obj, ipaddress.IPv6Address):
        if ip_obj in ipaddress.IPv6Network("fc00::/7") or ip_obj in ipaddress.IPv6Network("fec0::/10"):
            return True
    return False


def _resolve_and_validate_ssrf(url: str) -> Tuple[str, List[str]]:
    parsed = safe_urlparse(url)
    if not parsed or parsed.scheme not in ("http", "https"):
        return "", []
    hostname = (parsed.hostname or "").strip().lower()
    if not hostname or hostname in ("localhost", "localhost.localdomain") or hostname.endswith((".localhost", ".local", ".internal")):
        return "", []
    try:
        literal_ip = ipaddress.ip_address(hostname)
        return ("", []) if _is_forbidden_ip(literal_ip) else (url, [str(literal_ip)])
    except ValueError:
        pass
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    try:
        addr_info = socket.getaddrinfo(hostname, port, socket.AF_UNSPEC, socket.SOCK_STREAM)
    except Exception:
        return "", []
    validated_ips: List[str] = []
    for family, _, _, _, sockaddr in addr_info:
        if family not in (socket.AF_INET, socket.AF_INET6):
            continue
        ip_str = sockaddr[0]
        try:
            ip_obj = ipaddress.ip_address(ip_str)
        except ValueError:
            return "", []
        if _is_forbidden_ip(ip_obj):
            return "", []
        if ip_str not in validated_ips:
            validated_ips.append(ip_str)
    return (url, validated_ips) if validated_ips else ("", [])


_SSRF_CACHE: Dict[str, Tuple[float, str, List[str]]] = {}
_SSRF_CACHE_LOCK = threading.Lock()
_SSRF_CACHE_TTL_SEC = 600.0


def _cached_resolve_ssrf(url: str) -> Tuple[str, List[str]]:
    now_m = time.monotonic()
    with _SSRF_CACHE_LOCK:
        cached = _SSRF_CACHE.get(url)
        if cached and cached[0] > now_m:
            return cached[1], list(cached[2])
    safe_u, ips = _resolve_and_validate_ssrf(url)
    with _SSRF_CACHE_LOCK:
        _SSRF_CACHE[url] = (now_m + _SSRF_CACHE_TTL_SEC, safe_u, list(ips))
    return safe_u, ips


def _validate_url_ssrf(url: str) -> str:
    safe_u, _ = _cached_resolve_ssrf(url)
    return safe_u


class _SSRFSafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    max_redirections = 4

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        abs_newurl = urllib.parse.urljoin(req.full_url, newurl)
        safe_target, pinned_ips = _resolve_and_validate_ssrf(abs_newurl)
        if not safe_target or not pinned_ips:
            raise urllib.error.URLError(f"SSRF blocked redirect target: {abs_newurl}")
        parsed_t = safe_urlparse(safe_target)
        if parsed_t and parsed_t.hostname:
            pin_map = getattr(_TLS_PIN_STATE, "pin_map", None)
            if isinstance(pin_map, dict):
                pin_map[parsed_t.hostname.lower()] = pinned_ips[0]
        return super().redirect_request(req, fp, code, msg, headers, safe_target)


_ORIG_CREATE_CONNECTION = socket.create_connection


def _thread_aware_create_connection(address, *args, **kwargs):
    host, port = address
    host_l = str(host).lower()
    pin_map = getattr(_TLS_PIN_STATE, "pin_map", None)
    if isinstance(pin_map, dict) and host_l in pin_map:
        return _ORIG_CREATE_CONNECTION((pin_map[host_l], port), *args, **kwargs)
    _, hop_ips = _resolve_and_validate_ssrf(f"http://{host_l}:{port}/")
    if not hop_ips:
        raise urllib.error.URLError(f"SSRF blocked socket connection to {host}:{port}")
    return _ORIG_CREATE_CONNECTION((hop_ips[0], port), *args, **kwargs)


def install_ssrf_socket_guard() -> None:
    if socket.create_connection is not _thread_aware_create_connection:
        socket.create_connection = _thread_aware_create_connection


def _ssrf_safe_urlopen(req: urllib.request.Request, timeout: float, ssl_ctx: ssl.SSLContext):
    install_ssrf_socket_guard()
    target_url = req.full_url
    safe_u, pinned_ips = _resolve_and_validate_ssrf(target_url)
    if not safe_u or not pinned_ips:
        raise urllib.error.URLError(f"SSRF blocked request URL: {target_url}")
    parsed = safe_urlparse(safe_u)
    orig_host = (parsed.hostname or "").lower() if parsed else ""
    opener = urllib.request.build_opener(_SSRFSafeRedirectHandler(), urllib.request.HTTPSHandler(context=ssl_ctx))

    prev_pin_map = getattr(_TLS_PIN_STATE, "pin_map", None)
    _TLS_PIN_STATE.pin_map = {orig_host: pinned_ips[0]} if orig_host else {}
    try:
        return opener.open(req, timeout=timeout)
    finally:
        if prev_pin_map is not None:
            _TLS_PIN_STATE.pin_map = prev_pin_map
        else:
            _TLS_PIN_STATE.pin_map = None


def http_get(
    url: str,
    max_bytes: int = 262144,
    connect_timeout: float = CONNECT_TIMEOUT,
    read_timeout: float = READ_TIMEOUT,
    total_timeout: float = TOTAL_TIMEOUT,
    referer: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> Tuple[int, Dict[str, str], bytes, str]:
    if not safe_urlparse(url) or not _validate_url_ssrf(url) or GUARD.is_host_blocked(url):
        return 0, {}, b"", url

    GUARD.wait_if_rate_limited()
    headers = get_headers_for_url(url, referer=referer, user_agent=user_agent)
    eff_timeout = max(1.0, min(float(total_timeout), float(connect_timeout) + float(read_timeout) + 1.5))

    try:
        req = urllib.request.Request(url, headers=headers, method="GET")
        with _ssrf_safe_urlopen(req, timeout=eff_timeout, ssl_ctx=SSL_CTX) as resp:
            status = int(getattr(resp, "status", 200) or 200)
            final_url = resp.geturl() or url
            if not _validate_url_ssrf(final_url):
                return 0, {}, b"", url
            hdrs = {str(k).lower(): str(v) for k, v in (resp.headers.items() if resp.headers else [])}
            data = resp.read(max_bytes) if max_bytes > 0 else resp.read(2_000_000)
            if status == 429:
                GUARD.record_http_429(final_url or url, hdrs.get("retry-after", ""))
                if MAX_RETRIES > 0:
                    retry_after = hdrs.get("retry-after", "")
                    retry_sec = int(retry_after) if retry_after.isdigit() else 1
                    time.sleep(min(retry_sec, 3))
                    try:
                        req2 = urllib.request.Request(url, headers=headers, method="GET")
                        with _ssrf_safe_urlopen(req2, timeout=min(eff_timeout, 3.0), ssl_ctx=SSL_CTX) as resp2:
                            status2 = int(getattr(resp2, "status", 200) or 200)
                            final_url2 = resp2.geturl() or url
                            if not _validate_url_ssrf(final_url2):
                                return 0, {}, b"", url
                            hdrs2 = {str(k).lower(): str(v) for k, v in (resp2.headers.items() if resp2.headers else [])}
                            data2 = resp2.read(max_bytes) if max_bytes > 0 else resp2.read(2_000_000)
                            GUARD.record_success(final_url2 or url)
                            return status2, hdrs2, data2 or b"", final_url2
                    except Exception as _exc:
                        log(f"Ignored error: {type(_exc).__name__}: {_exc}")
            elif 200 <= status < 400:
                GUARD.record_success(final_url or url)
            return status, hdrs, data or b"", final_url
    except urllib.error.HTTPError as exc:
        hdrs = {str(k).lower(): str(v) for k, v in (exc.headers.items() if exc.headers else [])}
        code = int(exc.code)
        if code == 429:
            GUARD.record_http_429(url, hdrs.get("retry-after", ""))
        elif code >= 500:
            GUARD.record_network_failure(url)
        body = b""
        try:
            body = exc.read(4096) or b""
        except Exception as _exc:
            log(f"Ignored error: {type(_exc).__name__}: {_exc}")
        final_err_url = exc.geturl() or url
        if not _validate_url_ssrf(final_err_url):
            final_err_url = url
        return code, hdrs, body, final_err_url
    except Exception:
        GUARD.record_network_failure(url)
        return 0, {}, b"", url


# =====================================================================
# STAGES 2 TO 6: VALIDATION, ACCESSIBILITY, TYPE, PLAYABILITY & ID
# =====================================================================
def stage_url_validation(raw_url: str) -> Tuple[bool, str, str]:
    cleaned = clean_url(raw_url)
    if not cleaned:
        return False, "", "invalid_or_empty_url"
    parsed = safe_urlparse(cleaned)
    if not parsed or parsed.scheme not in ("http", "https") or not parsed.hostname:
        return False, "", "malformed_url_structure"
    if parsed.hostname.lower() in ("localhost", "127.0.0.1", "0.0.0.0", "example.com"):
        return False, "", "local_or_placeholder_host"
    if parsed.path.lower().endswith(NON_MEDIA_EXTENSIONS):
        return False, "", "non_media_extension"
    if not _validate_url_ssrf(cleaned):
        return False, "", "ssrf_blocked_private_or_local_host"
    return True, cleaned, "url_valid"


def is_empty_or_tiny_response(data: bytes, min_bytes: int = 16) -> bool:
    return not data or len(data) < min_bytes or len(data.strip()) == 0


def stage_accessibility_check(
    url: str,
    connect_timeout: float = CONNECT_TIMEOUT,
    read_timeout: float = READ_TIMEOUT,
    total_timeout: float = TOTAL_TIMEOUT,
    referer: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> Tuple[bool, Dict[str, str], bytes, str, int, str]:
    t0 = time.monotonic()
    st, hdrs, data, final_url = http_get(
        url, max_bytes=262144, connect_timeout=connect_timeout,
        read_timeout=read_timeout, total_timeout=total_timeout,
        referer=referer, user_agent=user_agent,
    )
    latency_ms = int((time.monotonic() - t0) * 1000)

    if st not in (200, 206):
        if st in RETRY_CODES and MAX_RETRIES > 0 and not GUARD.is_host_blocked(url):
            st, hdrs, data, final_url = http_get(
                url, max_bytes=262144, connect_timeout=connect_timeout,
                read_timeout=read_timeout, total_timeout=min(total_timeout, 3.0),
                referer=referer, user_agent=user_agent,
            )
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


def verify_hls(
    manifest_text: str, manifest_url: str, depth: int = 0,
    user_agent: Optional[str] = None,
) -> Tuple[bool, str]:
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

    for seg in segments[:2]:
        st, hdrs, seg_bytes, _ = http_get(
            seg, max_bytes=32768, referer=manifest_url,
            user_agent=user_agent, total_timeout=min(TOTAL_TIMEOUT, 3.0),
        )
        if st in (200, 206) and not is_empty_or_tiny_response(seg_bytes, min_bytes=16):
            ok_seg, seg_rsn = is_valid_media_segment(seg_bytes, hdrs)
            if ok_seg:
                return True, f"verified_hls_segment:{seg_rsn}"

    if depth < 1:
        for var in variants[:2]:
            st, hdrs, var_bytes, final_var = http_get(
                var, max_bytes=131072, referer=manifest_url,
                user_agent=user_agent, total_timeout=min(TOTAL_TIMEOUT, 3.0),
            )
            if st in (200, 206) and not is_empty_or_tiny_response(var_bytes, min_bytes=16):
                var_txt = var_bytes.decode("utf-8", errors="ignore")
                is_exp, _ = detect_expired_stream(final_var or var, var_txt, hdrs)
                if is_exp or has_drm(var_txt):
                    continue
                if "#extm3u" in var_txt.lower():
                    ok, rsn = verify_hls(
                        var_txt, final_var or var, depth=depth + 1,
                        user_agent=user_agent,
                    )
                    if ok:
                        return True, f"verified_hls_variant:{rsn}"
                else:
                    ok_seg, seg_rsn = is_valid_media_segment(var_bytes, hdrs)
                    if ok_seg:
                        return True, f"verified_hls_variant_media:{seg_rsn}"

    return False, "hls_no_playable_segment"


def verify_dash(
    mpd_text: str, mpd_url: str, user_agent: Optional[str] = None,
) -> Tuple[bool, str]:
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
                    exp = re.sub(r"\$Number(?:%0(\d+)d)?\$", lambda m: f"{start_num:0{int(m.group(1) or 1)}d}", exp)
                    u = clean_url(exp.replace("$$", "$"), mpd_url)
                    if u and u not in seg_urls:
                        seg_urls.append(u)
        if len(seg_urls) >= 3:
            break

    for seg in seg_urls[:3]:
        st, hdrs, seg_bytes, _ = http_get(
            seg, max_bytes=65536, referer=mpd_url,
            user_agent=user_agent, total_timeout=min(TOTAL_TIMEOUT, 3.0),
        )
        if st in (200, 206) and not is_empty_or_tiny_response(seg_bytes, min_bytes=16):
            ok_seg, _ = is_valid_media_segment(seg_bytes, hdrs)
            if ok_seg:
                return True, "verified_dash_segment"

    return False, "dash_segment_failed"


def stage_playability_check(
    final_url: str, headers: Dict[str, str], data: bytes,
    stream_kind: str, manifest_text: str, user_agent: Optional[str] = None,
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
        return verify_hls(txt, final_url, user_agent=user_agent)
    if stream_kind == "dash":
        return verify_dash(txt, final_url, user_agent=user_agent)
    if stream_kind == "ts":
        ok = is_valid_mpeg_ts_segment(data)
        return ok, "verified_mpeg_ts" if ok else "invalid_ts_segment"
    return is_valid_media_segment(data, headers)


def stage_channel_identification(
    raw_name: str, final_url: str, extinf_meta: Optional[Dict[str, str]] = None, group_title: str = "",
) -> Tuple[str, str, str, Dict[str, Any]]:
    raw_clean = re.sub(r"\s+", " ", str(raw_name or "")).strip()
    ident = build_advanced_channel_identity(raw_clean, final_url, extinf_meta=extinf_meta, group_title=group_title)
    quality = ident["quality"]
    canonical_key = ident["canonical_key"]
    canonical_display = ident["display_name"]
    display_name = (
        raw_clean if (raw_clean and raw_clean.lower() not in ("unknown", "unnamed", "channel", "live", "stream", "playlist", "index"))
        else (f"{canonical_display} {quality}" if quality in ("4K", "FHD", "HD") else canonical_display)
    )
    return display_name, canonical_key, quality, ident


def evaluate_candidate_pipeline(item: Dict[str, str], stream_stats: Dict[str, Any]) -> Tuple[bool, Optional[Dict[str, Any]], str]:
    raw_url = item.get("url", "")
    url_ok, valid_url, url_rsn = stage_url_validation(raw_url)
    if not url_ok:
        return False, None, f"stage_url_validation:{url_rsn}"

    if GUARD.is_host_blocked(valid_url):
        return False, None, "stage_accessibility:host_blocked"

    acc_ok, hdrs, data, final_url, latency_ms, acc_rsn = stage_accessibility_check(
        valid_url, referer=item.get("referer") or None,
        user_agent=item.get("user_agent") or None,
    )
    if not acc_ok:
        return False, None, f"stage_accessibility:{acc_rsn}"

    stream_kind, manifest_txt = stage_stream_type_detection(final_url, hdrs, data)
    play_ok, play_rsn = stage_playability_check(
        final_url, hdrs, data, stream_kind, manifest_txt,
        user_agent=item.get("user_agent") or None,
    )
    if not play_ok:
        return False, None, f"stage_playability:{play_rsn}"

    ext_meta = {
        "tvg_id": item.get("tvg_id", ""), "tvg_name": item.get("epg_name", ""),
        "tvg_language": item.get("language", ""), "tvg_country": item.get("country", ""),
    }
    channel_name, canonical_key, quality_tag, ident_meta = stage_channel_identification(
        item.get("name", ""), final_url, extinf_meta=ext_meta, group_title=item.get("group", ""),
    )
    hist_cat = HISTORICAL_CATEGORY_CACHE.get(canonical_key, "")
    channel_group, cat_corrected = auto_correct_channel_category(
        channel_name, item.get("group", ""), final_url,
        epg_name=item.get("epg_name", ""), language=item.get("language", ""),
        country=item.get("country", ""), historical_category=hist_cat,
    )
    auth_drm_status = _detect_auth_drm_status(final_url, hdrs, manifest_txt or data[:2048].decode("utf-8", errors="ignore"))

    approved_channel = {
        "name": channel_name, "canonical_key": canonical_key,
        "composite_identity": ident_meta.get("composite_identity", canonical_key),
        "epg_id": ident_meta.get("epg_id", ""), "country": ident_meta.get("country", "INTL"),
        "language": ident_meta.get("language", "English"), "quality": quality_tag,
        "group": channel_group, "category_corrected": cat_corrected, "auth_drm_status": auth_drm_status,
        "url": valid_url, "final_url": final_url, "source_domain": extract_domain(final_url or valid_url),
        "kind": stream_kind, "reason": play_rsn, "latency_ms": latency_ms,
        "source_url": item.get("source_url", ""), "status": "APPROVED_CHANNEL",
        "referer": item.get("referer", ""), "user_agent": item.get("user_agent", ""),
    }
    approved_channel["rank_score"] = compute_stream_rank_score(approved_channel, stream_stats, host_blocked=GUARD.is_host_blocked(valid_url))
    return True, approved_channel, f"approved:{play_rsn}"


def _parse_m3u_feed_items(feed_url: str, default_group: str = "Bangladesh / Entertainment") -> Tuple[bool, List[Dict[str, str]], str]:
    st, hdrs, data, final_url = http_get(feed_url, max_bytes=2_000_000, total_timeout=5.0)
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
    pending_extinf = ""
    pending_referer = ""
    pending_user_agent = ""
    for raw_line in txt.splitlines():
        line = raw_line.strip()
        if not line or line.upper().startswith("#EXTM3U"):
            continue
        if line.upper().startswith("#EXTINF"):
            pending_extinf = line
            pending_name = ""
            pending_group = default_group
            pending_referer = ""
            pending_user_agent = ""
            if "," in line:
                pending_name = line.rsplit(",", 1)[1].strip()
            if not pending_name:
                m_tvg = re.search(r'tvg-name=(?:"([^"]*)"|\'([^\']*)\')', line, re.I)
                if m_tvg:
                    pending_name = (m_tvg.group(1) if m_tvg.group(1) is not None else m_tvg.group(2) or "").strip()
            m_grp = re.search(r'group-title=(?:"([^"]*)"|\'([^\']*)\')', line, re.I)
            if m_grp:
                g_val = (m_grp.group(1) if m_grp.group(1) is not None else m_grp.group(2) or "").strip()
                if g_val:
                    pending_group = normalize_category_label(g_val)
            continue
        if line.upper().startswith("#EXTVLCOPT:"):
            option = line.split(":", 1)[1]
            key, sep, value = option.partition("=")
            if sep and key.strip().lower() in ("http-referrer", "http-referer", "http-origin"):
                pending_referer = value.strip().strip('"').strip()
            elif sep and key.strip().lower() == "http-user-agent":
                pending_user_agent = value.strip().strip('"').strip()
            continue
        if line.startswith("#"):
            continue
        u = clean_url(line, final_url or feed_url)
        if u:
            ext_meta = _extract_extinf_metadata(pending_extinf)
            epg_val = ext_meta.get("tvg_name") or ext_meta.get("tvg_id") or ""
            items.append({
                "name": pending_name, "tvg_id": ext_meta.get("tvg_id", ""), "epg_name": epg_val,
                "language": ext_meta.get("tvg_language", ""), "country": ext_meta.get("tvg_country", ""),
                "group": normalize_category_label(pending_group or default_group), "url": u, "source_url": feed_url, "source_type": "playlist",
                "referer": pending_referer, "user_agent": pending_user_agent,
            })
        pending_name = ""
        pending_group = default_group
        pending_extinf = ""
        pending_referer = ""
        pending_user_agent = ""
    return True, items, "feed_ok"


def _extract_json_stream_items(obj: Any, base_url: str, out: List[Tuple[str, str, str]], depth: int = 0) -> None:
    if depth > 6:
        return
    if isinstance(obj, list):
        for item in obj[:2000]:
            _extract_json_stream_items(item, base_url, out, depth + 1)
    elif isinstance(obj, dict):
        name = str(obj.get("name") or obj.get("title") or obj.get("tvg_name") or obj.get("channel_name") or "").strip()
        group = str(obj.get("group") or obj.get("category") or obj.get("group_title") or "English / Entertainment").strip()
        for key in ("url", "stream_url", "m3u8", "hls", "mpd", "ts", "link", "play_url"):
            val = obj.get(key)
            if isinstance(val, str):
                u = clean_url(val, base_url)
                if u:
                    out.append((name, group, u))
        for val in obj.values():
            if isinstance(val, (dict, list)):
                _extract_json_stream_items(val, base_url, out, depth + 1)


def _parse_json_api_items(api_url: str, default_group: str = "English / Entertainment") -> Tuple[bool, List[Dict[str, str]], str]:
    st, hdrs, data, final_url = http_get(api_url, max_bytes=2_000_000, total_timeout=5.0)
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
        for m in URL_RE.findall(txt)[:1000]:
            u = clean_url(m, final_url or api_url)
            if u and any(ext in u.lower() for ext in (".m3u8", ".mpd", ".ts")):
                raw_hits.append(("", default_group, u))

    items: List[Dict[str, str]] = []
    seen: Set[str] = set()
    for name, grp, u in raw_hits:
        if u not in seen:
            seen.add(u)
            items.append({"name": name, "group": normalize_category_label(grp or default_group), "url": u, "source_url": api_url, "source_type": "json_api_stream"})
    return True, items, "json_api_ok"


def update_long_term_source_history(
    current_metrics: Dict[str, Dict[str, Any]],
    failure_state: Dict[str, Any],
    stream_outcomes: Dict[str, bool],
    now_ts: int,
) -> Dict[str, Any]:
    prev_hist = load_json_dict(SOURCE_HISTORY_JSON)
    hist_sources: Dict[str, Dict[str, Any]] = {k: dict(v) for k, v in (prev_hist.get("sources") or {}).items() if isinstance(v, dict)}
    stream_stats: Dict[str, Dict[str, Any]] = {k: dict(v) for k, v in (prev_hist.get("streams") or {}).items() if isinstance(v, dict)}

    for su, ok_flag in stream_outcomes.items():
        srec = stream_stats.get(su) or {"checks": 0, "successes": 0, "recent_failures": 0}
        srec["checks"] = int(srec.get("checks", 0)) + 1
        if ok_flag:
            srec["successes"] = int(srec.get("successes", 0)) + 1
            srec["recent_failures"] = max(0, int(srec.get("recent_failures", 0)) - 1)
            srec["last_success"] = now_ts
        else:
            srec["recent_failures"] = min(10, int(srec.get("recent_failures", 0)) + 1)
        srec["last_checked"] = now_ts
        stream_stats[su] = srec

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
        delta = min(22.0, 5.0 + playable_now * 0.5) if playable_now > 0 else (-1.0 if feed_ok_now else -5.0)
        new_trust = round(max(5.0, min(100.0, prev_trust * 0.85 + (prev_trust + delta) * 0.15)), 2)

        hist_sources[src_u] = {
            "source_type": m.get("source_type", old.get("source_type", "unknown")),
            "runs": runs, "total_extracted": total_extracted, "total_playable": total_playable,
            "last_playable": playable_now, "last_feed_ok": feed_ok_now,
            "failure_state": str(f_rec.get("state") or STATE_HEALTHY),
            "recovery_count": rec_count, "trust_score": new_trust, "last_seen": now_ts,
        }

    out = {"updated_at": now_ts, "total_tracked_sources": len(hist_sources), "sources": hist_sources, "streams": stream_stats}
    atomic_write_json(SOURCE_HISTORY_JSON, out, compact=True)
    return out


# =====================================================================
# INTEGRATED AYNAOTT LIVE TV SCRAPER
# =====================================================================
AYNAOTT_ENABLED = os.getenv("AYNAOTT_ENABLED", "true").lower() in ("1", "true", "yes", "on")
AYNAOTT_BASE_URL = os.getenv("AYNAOTT_BASE_URL", "https://web.aynaott.com").rstrip("/")
AYNAOTT_TENANT_ID = os.getenv("AYNAOTT_TENANT_ID", "").strip()
AYNAOTT_PER_PAGE = max(1, min(200, int(os.getenv("AYNAOTT_PER_PAGE", "100"))))
AYNAOTT_MAX_PAGES = max(1, min(500, int(os.getenv("AYNAOTT_MAX_PAGES", "100"))))
AYNAOTT_MAX_WORKERS = max(1, min(32, int(os.getenv("AYNAOTT_MAX_WORKERS", "12"))))
AYNAOTT_INCLUDE_PAID = os.getenv("AYNAOTT_INCLUDE_PAID", "true").lower() in ("1", "true", "yes", "on")


def _aynaott_fetch_json(url: str) -> Optional[Dict[str, Any]]:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json, text/plain, */*",
        "Cache-Control": "no-cache",
        "Referer": f"{AYNAOTT_BASE_URL}/",
        "Origin": AYNAOTT_BASE_URL,
    }
    if AYNAOTT_TENANT_ID:
        headers["X-Tenant-Id"] = AYNAOTT_TENANT_ID
    try:
        req = urllib.request.Request(url, headers=headers, method="GET")
        with _ssrf_safe_urlopen(req, timeout=max(5.0, TOTAL_TIMEOUT + 3.0), ssl_ctx=SSL_CTX) as resp:
            raw = resp.read(2_000_000)
            data = json.loads(raw.decode("utf-8", errors="ignore"))
            return data if isinstance(data, dict) else None
    except Exception as exc:
        log(f"AynaOTT fetch failed: {url} -> {exc}")
        return None


def _aynaott_fetch_channel_stream(item: Dict[str, Any]) -> Optional[Dict[str, str]]:
    slug = str(item.get("slug") or "").strip()
    channel_data = item.get("data") or {}
    if not slug or not isinstance(channel_data, dict):
        return None

    access = channel_data.get("access") if isinstance(channel_data.get("access"), dict) else {}
    access_level = str(access.get("level") or "free").strip().lower()
    if not AYNAOTT_INCLUDE_PAID and access_level == "subscription":
        return None

    raw_title = str(channel_data.get("title") or "Unknown").strip() or "Unknown"
    detail_url = f"{AYNAOTT_BASE_URL}/api/v5/browse/live-tvs/{urllib.parse.quote(slug, safe='')}"
    data = _aynaott_fetch_json(detail_url)
    if not data:
        return None

    rec = data.get("record", data)
    if not isinstance(rec, dict):
        return None

    stream = rec.get("stream") if isinstance(rec.get("stream"), dict) else {}
    stream_url = str(stream.get("url") or "").strip()
    if not stream_url:
        for key in ("stream_url", "hls", "dash", "m3u8", "mpd"):
            val = rec.get(key)
            if val:
                stream_url = str(val).strip()
                break
    if not stream_url:
        return None

    stream_url = clean_url(urllib.parse.urljoin(AYNAOTT_BASE_URL + "/", stream_url))
    if not stream_url:
        return None

    stream_headers: Dict[str, Any] = {}
    if isinstance(stream.get("headers"), dict):
        stream_headers.update(stream["headers"])
    if isinstance(rec.get("headers"), dict):
        stream_headers.update(rec["headers"])

    referer = str(
        stream_headers.get("Referer") or stream_headers.get("referer")
        or rec.get("referer") or rec.get("referrer") or f"{AYNAOTT_BASE_URL}/"
    ).strip()
    user_agent = str(
        stream_headers.get("User-Agent") or stream_headers.get("user-agent")
        or rec.get("user_agent") or USER_AGENT
    ).strip()

    taxonomies = rec.get("taxonomies") if isinstance(rec.get("taxonomies"), dict) else {}
    cat_list = taxonomies.get("category") if isinstance(taxonomies.get("category"), list) else []
    categories = [str(c.get("title") or "").strip() for c in cat_list if isinstance(c, dict) and c.get("title")]
    raw_group = normalize_category_label(categories[0] if categories else "Bangladesh / Entertainment")

    return {
        "name": raw_title,
        "tvg_id": str(channel_data.get("id") or slug).strip(),
        "epg_name": raw_title,
        "group": raw_group,
        "url": stream_url,
        "source_url": f"{AYNAOTT_BASE_URL}/live-tvs/{slug}",
        "source_type": "aynaott_live",
        "referer": referer,
        "user_agent": user_agent,
    }


def scrape_aynaott_candidates() -> Tuple[bool, List[Dict[str, str]], str]:
    if not AYNAOTT_ENABLED:
        return False, [], "aynaott_disabled"

    catalog: List[Dict[str, Any]] = []
    seen_slugs: Set[str] = set()
    for page in range(1, AYNAOTT_MAX_PAGES + 1):
        cat_url = (
            f"{AYNAOTT_BASE_URL}/api/v5/catalog/contents"
            f"?type=live-tvs&per_page={AYNAOTT_PER_PAGE}&page={page}"
        )
        data = _aynaott_fetch_json(cat_url)
        if not data:
            break
        records = data.get("records")
        if not isinstance(records, list) or not records:
            break
        for record in records:
            if not isinstance(record, dict):
                continue
            slug = str(record.get("slug") or "").strip()
            if slug and slug not in seen_slugs:
                seen_slugs.add(slug)
                catalog.append({"slug": slug, "data": record})
        if len(records) < AYNAOTT_PER_PAGE:
            break

    if not catalog:
        return False, [], "aynaott_empty_catalog"

    log(f"AynaOTT inline scraper -> {len(catalog)} catalog channel(s) found; fetching stream URLs...")
    results: List[Dict[str, str]] = []
    seen_urls: Set[str] = set()
    with ThreadPoolExecutor(max_workers=AYNAOTT_MAX_WORKERS) as pool:
        fmap = {pool.submit(_aynaott_fetch_channel_stream, item): item["slug"] for item in catalog}
        try:
            for fut in as_completed(fmap, timeout=60):
                try:
                    res = fut.result(timeout=10)
                except Exception as exc:
                    log(f"AynaOTT worker error ({fmap[fut]}): {exc}")
                    continue
                if res and res.get("url"):
                    u_key = normalize_url_key(res["url"])
                    if u_key and u_key not in seen_urls:
                        seen_urls.add(u_key)
                        results.append(res)
        except FuturesTimeoutError:
            log("AynaOTT inline scraper timed out; using partial results.")

    log(f"AynaOTT inline scraper -> extracted {len(results)} unique stream(s).")
    return bool(results), results, "aynaott_inline_ok" if results else "aynaott_no_streams"


# =====================================================================
# STAGE 1: DISCOVERED INGESTION (Parallel feed fetching)
# =====================================================================
JAGOBD_SOURCE_LABEL = "jagobd_official"


def load_jagobd_playlist() -> Tuple[bool, List[Dict[str, str]], str]:
    """
    Read the M3U that JagoBD supplies, from the JAGOBD_PLAYLIST_URL secret.
    The URL may carry a key, so it is never logged or stored.
    """
    feed_url = (os.getenv("JAGOBD_PLAYLIST_URL") or "").strip()
    if not feed_url:
        return False, [], "jagobd_not_configured"
    try:
        if not feed_url.lower().startswith(("http://", "https://")):
            raise ValueError("unsupported scheme")
        req = urllib.request.Request(feed_url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as resp:
            text = resp.read(5_000_000).decode("utf-8", errors="ignore")
        _, entries = parse_m3u_to_channel_dicts(text)
    except Exception as exc:
        log(f"JagoBD playlist load failed ({type(exc).__name__}).")
        return False, [], "jagobd_fetch_failed"

    items = [{
        "name": e.get("name") or "",
        "epg_name": e.get("name") or "",
        "group": normalize_category_label(e.get("group") or "Bangladesh / Entertainment"),
        "url": e["url"],
        "source_url": JAGOBD_SOURCE_LABEL,
        "source_type": "jagobd_official",
        "referer": e.get("referer", ""),
        "user_agent": e.get("user_agent", ""),
    } for e in entries if e.get("url")]
    log(f"JagoBD playlist -> {len(items)} channel(s).")
    return bool(items), items, "jagobd_ok" if items else "jagobd_empty"


def ingest_discovered_candidates(
    discovery_data: Dict[str, Any],
    synth_data: Dict[str, Any],
    history_data: Dict[str, Any],
    failure_state: Dict[str, Any],
    now_ts: int,
    verified_cache_snapshot: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Tuple[List[Dict[str, str]], Dict[str, Dict[str, Any]], Dict[str, Any]]:
    expanded_discovery = expand_multi_source_discovery(discovery_data)
    hist_sources = history_data.get("sources") if isinstance(history_data.get("sources"), dict) else {}

    def src_trust(u: str) -> float:
        rec = hist_sources.get(u)
        return float(rec.get("trust_score", 50.0)) if isinstance(rec, dict) else 50.0

    raw_playlists = sorted({clean_url(str(u)) for u in (expanded_discovery.get("playlists") or []) if clean_url(str(u))}, key=src_trust, reverse=True)
    raw_direct = sorted({clean_url(str(u)) for u in (expanded_discovery.get("direct_streams") or []) if clean_url(str(u))}, key=src_trust, reverse=True)
    raw_json_apis = sorted({clean_url(str(u)) for u in (expanded_discovery.get("json_api_streams") or []) if clean_url(str(u))}, key=src_trust, reverse=True)

    sched_pl = partition_sources_by_schedule(raw_playlists, failure_state, now_ts=now_ts, verified_cache_snapshot=verified_cache_snapshot)
    sched_dir = partition_sources_by_schedule(raw_direct, failure_state, now_ts=now_ts, verified_cache_snapshot=verified_cache_snapshot)
    sched_api = partition_sources_by_schedule(raw_json_apis, failure_state, now_ts=now_ts, verified_cache_snapshot=verified_cache_snapshot)

    rot_pl = select_rotated_sources(sched_pl["active_sources"], failure_state, now_ts=now_ts, batch_size=ROTATION_BATCH_SIZE)
    rot_api = select_rotated_sources(sched_api["active_sources"], failure_state, now_ts=now_ts, batch_size=ROTATION_BATCH_SIZE)

    priority_scores: Dict[str, float] = {**rot_pl["priority_scores"], **rot_api["priority_scores"]}
    source_tiers: Dict[str, str] = {**rot_pl["tiers"], **rot_api["tiers"]}

    schedule_summary = {
        "retry_pending_due": len(sched_pl["retry_pending"]) + len(sched_dir["retry_pending"]) + len(sched_api["retry_pending"]),
        "permanent_recovery_probes": len(sched_pl["recovery_probes"]) + len(sched_dir["recovery_probes"]) + len(sched_api["recovery_probes"]),
        "deferred_temporary": len(sched_pl["deferred_temporary"]) + len(sched_dir["deferred_temporary"]) + len(sched_api["deferred_temporary"]),
        "skipped_permanent": len(sched_pl["skipped_permanent"]) + len(sched_dir["skipped_permanent"]) + len(sched_api["skipped_permanent"]),
        "rotation_playlist_new": rot_pl["new_sources_count"],
        "rotation_playlist_retested_failed": rot_pl["failed_retested_count"],
        "rotation_api_new": rot_api["new_sources_count"],
        "rotation_api_retested_failed": rot_api["failed_retested_count"],
        "rotation_novel_domains": rot_pl["novel_domain_count"] + rot_api["novel_domain_count"],
        "rotation_stale_rechecked": rot_pl["stale_rechecked_count"] + rot_api["stale_rechecked_count"],
        "rotation_rotated_known": rot_pl["rotated_existing_count"] + rot_api["rotated_existing_count"],
    }

    source_metrics: Dict[str, Dict[str, Any]] = {}
    discovered_candidates: List[Dict[str, str]] = []
    seen_urls: Set[str] = set()

    def add_discovered(item: Dict[str, str]) -> None:
        u = item.get("url", "")
        uk = normalize_url_key(u)
        if u and uk and uk not in seen_urls:
            seen_urls.add(uk)
            discovered_candidates.append(item)

    pl_urls = list(rot_pl["selected_sources"])
    api_urls = list(rot_api["selected_sources"])

    if pl_urls or api_urls:
        with ThreadPoolExecutor(max_workers=min(MAX_WORKERS, 16)) as fpool:
            pl_fmap = {fpool.submit(_parse_m3u_feed_items, p_url, "Bangladesh / Entertainment"): p_url for p_url in pl_urls}
            api_fmap = {fpool.submit(_parse_json_api_items, j_url, "English / Entertainment"): j_url for j_url in api_urls}
            all_fmap: Dict[Future, Tuple[str, str]] = {
                **{fut: (url, "playlist") for fut, url in pl_fmap.items()},
                **{fut: (url, "json_api_stream") for fut, url in api_fmap.items()},
            }
            try:
                for fut in as_completed(all_fmap, timeout=60):
                    url, stype = all_fmap[fut]
                    try:
                        ok, items_out, feed_rsn = fut.result(timeout=8)
                    except Exception as exc:
                        ok, items_out, feed_rsn = False, [], f"error:{type(exc).__name__}"
                    source_metrics[url] = {
                        "source_type": stype, "feed_ok": ok, "feed_reason": feed_rsn,
                        "extracted_urls": len(items_out), "playable_streams": 0, "allowed_category_matches": 0,
                    }
                    for it in items_out:
                        add_discovered(it)
            except FuturesTimeoutError:
                log("Feed ingestion pool timed out; keeping completed feeds.")

    for d_url in sched_dir["active_sources"]:
        source_metrics[d_url] = {
            "source_type": "direct_stream", "feed_ok": True, "feed_reason": "direct_stream_seed",
            "extracted_urls": 1, "playable_streams": 0, "allowed_category_matches": 0,
        }
        add_discovered({"name": "", "group": "English / Entertainment", "url": d_url, "source_url": d_url, "source_type": "direct_stream"})

    endpoints_map = synth_data.get("endpoints") if isinstance(synth_data, dict) else {}
    if isinstance(endpoints_map, dict):
        for ep_url, rec in endpoints_map.items():
            if not isinstance(rec, dict):
                continue
            v_streams = rec.get("verified_streams") or []
            if not isinstance(v_streams, list) or not v_streams:
                continue
            source_metrics.setdefault(ep_url, {
                "source_type": "synthesized_ott", "feed_ok": True, "feed_reason": "synthesized_ott_ok",
                "extracted_urls": len(v_streams), "playable_streams": 0, "allowed_category_matches": 0,
            })
            for vs in v_streams:
                su = clean_url(str(vs.get("url") if isinstance(vs, dict) else vs))
                if su:
                    add_discovered({"name": "", "group": "English / Entertainment", "url": su, "source_url": ep_url, "source_type": "synthesized_ott"})

    if DISCOVERED_IMPORTED_M3U.exists():
        try:
            imported_text = DISCOVERED_IMPORTED_M3U.read_text(encoding="utf-8", errors="ignore")
            _, imported_entries = parse_m3u_to_channel_dicts(imported_text)
            imported_source_key = str(DISCOVERED_IMPORTED_M3U)
            source_metrics.setdefault(imported_source_key, {
                "source_type": "discovered_imported", "feed_ok": bool(imported_entries),
                "feed_reason": "discovered_imported_m3u_ok" if imported_entries else "empty_discovered_imported_m3u",
                "extracted_urls": len(imported_entries), "playable_streams": 0, "allowed_category_matches": 0,
            })
            for ie in imported_entries:
                src_u = str(ie.get("source_url") or "").strip()
                if not src_u or src_u == ie.get("url"):
                    src_u = imported_source_key
                add_discovered({
                    "name": ie.get("name") or "", "tvg_id": ie.get("canonical_key") or "",
                    "epg_name": ie.get("name") or "", "group": normalize_category_label(ie.get("group") or "English / Entertainment"),
                    "url": ie["url"], "source_url": src_u, "source_type": "discovered_imported",
                    "referer": ie.get("referer", ""), "user_agent": ie.get("user_agent", ""),
                })
        except Exception as exc:
            log(f"Failed ingesting {DISCOVERED_IMPORTED_M3U}: {exc}")

    if AYNAOTT_ENABLED:
        try:
            ayna_ok, ayna_items, ayna_rsn = scrape_aynaott_candidates()
            source_metrics[AYNAOTT_BASE_URL] = {
                "source_type": "aynaott_live", "feed_ok": ayna_ok,
                "feed_reason": ayna_rsn, "extracted_urls": len(ayna_items),
                "playable_streams": 0, "allowed_category_matches": 0,
            }
            for ae in ayna_items:
                add_discovered(ae)
        except Exception as exc:
            log(f"AynaOTT inline scrape failed: {exc}")

    jagobd_ok, jagobd_items, jagobd_rsn = load_jagobd_playlist()
    if jagobd_rsn != "jagobd_not_configured":
        source_metrics[JAGOBD_SOURCE_LABEL] = {
            "source_type": "jagobd_official", "feed_ok": jagobd_ok,
            "feed_reason": jagobd_rsn, "extracted_urls": len(jagobd_items),
            "playable_streams": 0, "allowed_category_matches": 0,
        }
        for je in jagobd_items:
            add_discovered(je)

    if LAST_GOOD_PLAYLIST_M3U.exists():
        _, prev_entries = parse_m3u_to_channel_dicts(LAST_GOOD_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore"))
        for pe in prev_entries:
            add_discovered({
                "name": pe.get("name") or "", "group": normalize_category_label(pe.get("group") or "English / Entertainment"),
                "url": pe["url"], "source_url": str(LAST_GOOD_PLAYLIST_M3U), "source_type": "last_good_carryover",
            })

    rec_q_data = load_json_dict(RECOVERY_QUEUE_JSON)
    rec_channels_map = rec_q_data.get("channels") if isinstance(rec_q_data.get("channels"), dict) else {}
    for ck, r_rec in rec_channels_map.items():
        if not isinstance(r_rec, dict):
            continue
        disp = str(r_rec.get("display_name") or ck)
        cat = normalize_category_label(str(r_rec.get("category") or "English / Entertainment"))
        for bu in (r_rec.get("backup_urls") or [])[:MAX_BACKUPS_PER_CHANNEL]:
            bu_clean = clean_url(str(bu))
            if bu_clean:
                add_discovered({"name": disp, "group": cat, "url": bu_clean, "source_url": "recovery_backup_pool", "source_type": "recovery_backup_pool"})

    synth_verified = _parse_synthesized_verified_streams_txt()
    for stream in synth_verified:
        add_discovered(stream)
    source_metrics.setdefault("synthesized_channel_scraper", {
        "source_type": "synthesized_verified_streams", "feed_ok": bool(synth_verified),
        "feed_reason": "synthesized_verified_streams_txt" if synth_verified else "no_streams",
        "extracted_urls": len(synth_verified), "playable_streams": 0, "allowed_category_matches": 0,
    })
    _save_synthesized_verified_streams_json(synth_verified)

    intel_all = load_json_dict(SOURCE_INTELLIGENCE_JSON).get("sources")
    # Custom-list channels bypass the MAX_VERIFY_STREAMS cut and go first
    custom_first, discovered_candidates = split_custom_priority(discovered_candidates)
    discovered_candidates, fair_summary = fair_order_candidates(
        discovered_candidates, priority_scores=priority_scores, tiers=source_tiers,
        hist_sources=hist_sources, intel_sources=intel_all if isinstance(intel_all, dict) else {},
        stream_stats=history_data.get("streams") if isinstance(history_data.get("streams"), dict) else {},
        now_ts=now_ts, limit=MAX_VERIFY_STREAMS,
    )
    schedule_summary.update(fair_summary)
    log(f"Custom priority candidates: {len(custom_first)}")
    discovered_candidates = custom_first + discovered_candidates
    return discovered_candidates, source_metrics, schedule_summary


def split_custom_priority(
    candidates: List[Dict[str, str]], per_channel: int = 3
) -> Tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    """Pick up to per_channel URLs for each custom_channels.txt name that are not in cooldown."""
    picked: List[Dict[str, str]] = []
    picked_ids: Set[int] = set()
    cache = load_verified_cache()[0]
    checked = load_verification_items()

    def last_checked(cand: Dict[str, str]) -> int:
        item = checked.get(normalize_url_for_dedup(cand.get("url", ""))) or {}
        return int(item.get("last_checked_at", 0) or 0)

    # Never-checked first, then oldest, so dead URLs don't block the alternatives
    candidates_by_age = sorted(candidates, key=last_checked)
    for spec in load_custom_channel_specs():
        name, found = spec["name"], 0
        for cand in candidates_by_age:
            if found >= per_channel:
                break
            if id(cand) in picked_ids or not _matches_priority_name(cand, name):
                continue
            if not _is_valid_custom_candidate(name, cand)[0]:
                continue
            norm_u = normalize_url_for_dedup(cand.get("url", ""))
            if not norm_u or is_url_in_cooldown(norm_u, force=ARGS.force, cache_snapshot=cache):
                continue
            cand["custom_priority"] = "1"
            picked.append(cand)
            picked_ids.add(id(cand))
            found += 1
    return picked, [c for c in candidates if id(c) not in picked_ids]


def _parse_synthesized_verified_streams_txt() -> List[Dict[str, str]]:
    txt_path = Path("synthesized_verified_streams.txt")
    if not txt_path.exists():
        log("synthesized_verified_streams.txt not found; skipping synthesized verified streams ingestion.")
        return []
    try:
        raw_text = txt_path.read_text(encoding="utf-8", errors="ignore")
    except Exception as exc:
        log(f"Failed reading synthesized_verified_streams.txt: {exc}")
        return []

    candidates: List[Dict[str, str]] = []
    seen_urls: Set[str] = set()
    for line in raw_text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        url = line if line.startswith(("http://", "https://")) else ""
        if not url:
            url_match = re.search(r"https?://[^\s]+", line)
            if url_match:
                url = url_match.group(0)
        if not url:
            continue
        clean_u = clean_url(url)
        uk = normalize_url_key(clean_u)
        if not clean_u or not uk or uk in seen_urls:
            continue
        seen_urls.add(uk)
        parsed = safe_urlparse(clean_u)
        src_dom = (parsed.hostname or "unknown").lower() if parsed else "unknown"
        if src_dom.startswith("www."):
            src_dom = src_dom[4:]
        channel_name = ""
        if parsed and parsed.path:
            stem = Path(parsed.path).stem
            if stem:
                channel_name = re.sub(r"[_-]+", " ", stem).strip().capitalize()
        candidates.append({
            "url": clean_u, "name": channel_name or "Synthesized Verified Stream", "group": "English / Entertainment",
            "source_url": f"https://{src_dom}" if src_dom != "unknown" else "synthesized_channel_scraper",
            "source_type": "synthesized_verified_streams", "verified": "true",
        })
    log(f"Parsed {len(candidates)} unique verified streams from synthesized_verified_streams.txt")
    return candidates


def _save_synthesized_verified_streams_json(candidates: List[Dict[str, str]]) -> None:
    if not candidates:
        return
    now_ts = int(time.time())
    atomic_write_json(SYNTH_VERIFIED_STREAMS_JSON, {
        "updated_at": now_ts, "updated_at_utc": format_utc_timestamp(now_ts), "streams": candidates,
    }, compact=True)


def is_allowed_category(group_name: str, allowed_categories: Set[str]) -> bool:
    g_low = normalize_category_label(group_name).strip().lower()
    return True if (not g_low or g_low in allowed_categories) else any(cat in g_low for cat in allowed_categories)


def _category_priority_index(group_name: str) -> int:
    g_low = normalize_category_label(group_name).strip().lower()
    for idx, cat in enumerate(CATEGORY_PRIORITY_ORDER):
        if g_low == cat.lower():
            return idx
    return len(CATEGORY_PRIORITY_ORDER) + 10


def create_pre_update_snapshot(target_m3u: Path, snapshot_dir: Path = SNAPSHOT_DIR) -> Optional[Path]:
    try:
        if not target_m3u.exists():
            return None
        snapshot_dir.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d_%H%M%S", time.gmtime())
        snap_path = snapshot_dir / f"{target_m3u.stem}_{stamp}_{os.getpid()}{target_m3u.suffix}"
        snap_path.write_text(target_m3u.read_text(encoding="utf-8", errors="ignore"), encoding="utf-8")
        for old_snap in sorted(snapshot_dir.glob(f"{target_m3u.stem}_*{target_m3u.suffix}"))[:-15]:
            try:
                old_snap.unlink()
            except Exception as _exc:
                log(f"Ignored error: {type(_exc).__name__}: {_exc}")
        return snap_path
    except Exception as exc:
        log(f"Snapshot creation failed: {exc}")
        return None


def _count_m3u_entries(m3u_text: str) -> int:
    return sum(1 for line in (m3u_text or "").splitlines() if line.strip().startswith("#EXTINF"))


def validate_playlist_content(
    path: Path, min_entries: int = 1,
    required_categories: Optional[Set[str]] = None,
    check_urls: bool = True,
) -> Tuple[bool, Dict[str, Any]]:
    details: Dict[str, Any] = {
        "file_exists": False, "file_size_bytes": 0, "has_extm3u_header": False,
        "entry_count": 0, "extinf_count": 0, "url_count": 0, "valid_url_count": 0,
        "invalid_urls": [], "extinf_url_pairs_ok": False, "category_integrity_ok": True,
        "category_mismatches": [], "min_entries_met": False,
    }
    if not path.exists():
        details["error"] = "File does not exist"
        return False, details
    file_size = path.stat().st_size
    details["file_size_bytes"] = file_size
    if file_size == 0:
        details["error"] = "File is empty (0 bytes)"
        return False, details
    details["file_exists"] = True
    content = path.read_text(encoding="utf-8", errors="ignore")
    lines = [ln.strip() for ln in content.splitlines() if ln.strip()]
    if not lines:
        details["error"] = "File has no content after stripping"
        return False, details
    has_header = lines[0].upper().startswith("#EXTM3U")
    details["has_extm3u_header"] = has_header
    if not has_header:
        details["error"] = "Missing #EXTM3U header"
        return False, details

    _, entries = parse_m3u_to_channel_dicts(content)
    extinf_count = _count_m3u_entries(content)
    details["extinf_count"] = extinf_count
    valid_urls = 0
    invalid_urls = []
    for ch in entries:
        url = str(ch.get("url") or "").strip()
        if url:
            details["url_count"] += 1
            if check_urls:
                ok_u, _, rsn = stage_url_validation(url)
                if ok_u:
                    valid_urls += 1
                else:
                    invalid_urls.append(f"{url} ({rsn})")
            else:
                valid_urls += 1
    details["valid_url_count"] = valid_urls
    details["invalid_urls"] = invalid_urls[:10]
    details["entry_count"] = len(entries)
    sampled_urls_ok = (valid_urls == details["url_count"])
    details["extinf_url_pairs_ok"] = (extinf_count == len(entries) and sampled_urls_ok)

    if required_categories:
        allowed_lower = {c.lower() for c in required_categories}
        cat_mismatches = []
        for ch in entries:
            ck = str(ch.get("canonical_key") or "")
            got_grp = normalize_category_label(str(ch.get("raw_group") or ch.get("group") or "").strip())
            if ck in CHANNEL_CANONICAL_REGISTRY:
                expected_grp = CHANNEL_CANONICAL_REGISTRY[ck][2]
                if got_grp != expected_grp and got_grp.lower() not in allowed_lower:
                    cat_mismatches.append(f"{ck}: got={got_grp}, expected={expected_grp}")
            elif got_grp and got_grp.lower() not in allowed_lower:
                cat_mismatches.append(f"{ck or ch.get('name')}: got={got_grp}")
        details["category_mismatches"] = cat_mismatches[:25]
        details["category_integrity_ok"] = len(cat_mismatches) == 0

    details["min_entries_met"] = len(entries) >= min_entries
    is_valid = (
        has_header
        and len(entries) >= min_entries
        and extinf_count == len(entries)
        and details["extinf_url_pairs_ok"]
        and details["category_integrity_ok"]
    )
    details["error"] = None if is_valid else "validation_failed"
    return is_valid, details


def _resolve_final_category(disp_name: str, raw_group: str, url: str, can_key: str) -> str:
    hist_cat = HISTORICAL_CATEGORY_CACHE.get(can_key, "")
    group, _ = auto_correct_channel_category(disp_name, normalize_category_label(raw_group), url, historical_category=hist_cat)
    _, parsed_ck, _, _ = stage_channel_identification(disp_name, url, extinf_meta={"tvg_id": can_key}, group_title=group)
    reg_entry = CHANNEL_CANONICAL_REGISTRY.get(parsed_ck) or CHANNEL_CANONICAL_REGISTRY.get(can_key)
    final_grp = reg_entry[2] if reg_entry else group
    final_grp = normalize_category_label(final_grp)
    if final_grp.lower() not in DEFAULT_ALLOWED_CATEGORIES:
        final_grp = "English / Entertainment"
    return final_grp


def _m3u_request_directives(channel: Dict[str, Any]) -> List[str]:
    directives: List[str] = []
    referer = str(channel.get("referer") or "").replace("\r", "").replace("\n", "").strip()
    user_agent = str(channel.get("user_agent") or "").replace("\r", "").replace("\n", "").strip()
    if referer:
        directives.append(f"#EXTVLCOPT:http-referrer={referer}")
    if user_agent:
        directives.append(f"#EXTVLCOPT:http-user-agent={user_agent}")
    return directives


def render_master_m3u(
    channels: Iterable[Dict[str, Any]],
    priority_names: Optional[Iterable[str]] = None,
    validate_urls: bool = True,
) -> str:
    lines: List[str] = ['#EXTM3U url-tvg="" x-tvg-url="" playlist-name="TestBot Master Playlist"']
    seen_url_keys: Set[str] = set()
    dropped_duplicate = dropped_invalid = 0
    grouped_by_canonical: Dict[str, List[Dict[str, Any]]] = {}

    approved_sorted = sorted(
        [ch for ch in (channels or []) if ch.get("status") == "APPROVED_CHANNEL"],
        key=lambda c: (-float(c.get("rank_score", 0.0)), int(c.get("latency_ms", 999999))),
    )
    for ch in approved_sorted:
        u = str(ch.get("url") or "").strip()
        if not u:
            continue
        if validate_urls:
            ok_u, valid_u, _ = stage_url_validation(u)
            if not ok_u:
                dropped_invalid += 1
                continue
            u = valid_u or u
        else:
            valid_u = clean_url(u)
            if not valid_u:
                dropped_invalid += 1
                continue
            u = valid_u
        u_key = normalize_url_key(u)
        if not u_key:
            dropped_invalid += 1
            continue
        if u_key in seen_url_keys:
            dropped_duplicate += 1
            continue
        seen_url_keys.add(u_key)
        raw_name = str(ch.get("name") or "").strip()
        disp_name, can_key, qual, _ = stage_channel_identification(raw_name, u, group_title=str(ch.get("group") or ""))
        group = _resolve_final_category(disp_name, str(ch.get("group") or ""), u, can_key)
        enriched = dict(ch)
        enriched.update({"name": disp_name, "canonical_key": can_key, "quality": ch.get("quality") or qual, "group": group, "url": u})
        grouped_by_canonical.setdefault(can_key, []).append(enriched)

    prio_rank_map = {}
    for idx, pname in enumerate(load_custom_top_channels(priority_names)):
        p_norm = normalize_channel_key(pname)
        if p_norm and p_norm not in prio_rank_map:
            prio_rank_map[p_norm] = idx

    def canonical_sort_key(ck: str) -> Tuple[int, int, int, float, str]:
        best = grouped_by_canonical[ck][0]
        best_norm = normalize_channel_key(best.get("name", ""))
        return (0 if best_norm in prio_rank_map else 1, prio_rank_map.get(best_norm, 99999), _category_priority_index(best["group"]), -float(best.get("rank_score", 0.0)), best["name"].lower())

    for can_key in sorted(grouped_by_canonical.keys(), key=canonical_sort_key):
        variants = sorted(grouped_by_canonical[can_key], key=lambda c: (-float(c.get("rank_score", 0.0)), int(c.get("latency_ms", 999999))))
        for idx, ch in enumerate(variants[: 1 + MAX_BACKUPS_PER_CHANNEL]):
            role = "primary" if idx == 0 else f"backup-{idx}"
            kind = str(ch.get("kind") or "stream").strip()
            lat = int(ch.get("latency_ms", 999999))
            qual = str(ch.get("quality") or "STD").strip()
            rscore = float(ch.get("rank_score", 0.0))
            src_tag = str(ch.get("source_url") or ch.get("url") or "").strip().replace('"', "")
            lines.append(
                f'#EXTINF:-1 group-title="{ch["group"]}" tvg-id="{can_key}" '
                f'tvg-quality="{qual}" tvg-role="{role}" tvg-type="{kind}" '
                f'tvg-score="{rscore:.1f}" tvg-latency="{lat}" tvg-source="{src_tag}",{ch["name"]}'
            )
            lines.extend(_m3u_request_directives(ch))
            lines.append(ch["url"])

    if dropped_duplicate or dropped_invalid:
        log(f"render_master_m3u -> dropped {dropped_duplicate} duplicate(s) and {dropped_invalid} invalid URL(s).")
    return "\n".join(lines) + "\n"


def sanitize_m3u_text(
    m3u_text: str,
    priority_names: Optional[Iterable[str]] = None,
    validate_urls: bool = True,
) -> str:
    _, parsed_items = parse_m3u_to_channel_dicts(m3u_text or "")
    sanitized_channels: List[Dict[str, Any]] = []
    for item in parsed_items:
        raw_u = str(item.get("url") or "").strip()
        if validate_urls:
            ok_u, valid_u, _ = stage_url_validation(raw_u)
            if not ok_u:
                continue
        else:
            valid_u = clean_url(raw_u)
            if not valid_u:
                continue
        ck = str(item.get("canonical_key") or "").strip()
        nm = str(item.get("name") or "").strip()
        grp = _resolve_final_category(nm, str(item.get("raw_group") or item.get("group") or ""), valid_u, ck)
        sanitized_channels.append({
            "name": nm, "canonical_key": ck, "quality": item.get("quality") or "STD", "group": grp,
            "url": valid_u, "source_url": item.get("source_url") or valid_u,
            "referer": item.get("referer", ""), "user_agent": item.get("user_agent", ""),
            "latency_ms": int(item.get("latency_ms", 999999)), "rank_score": float(item.get("rank_score", 50.0)),
            "kind": "hls" if ".m3u8" in valid_u.lower() else ("dash" if ".mpd" in valid_u.lower() else "media"),
            "status": "APPROVED_CHANNEL",
        })
    return render_master_m3u(sanitized_channels, priority_names=priority_names, validate_urls=validate_urls)


def merge_rollback_preserving_new(
    previous_m3u_text: str,
    new_entries: List[Dict[str, Any]],
    *,
    active_urls: Optional[Set[str]] = None,
    dead_urls: Optional[Set[str]] = None,
    priority_names: Optional[Iterable[str]] = None,
    validate_urls: bool = True,
    allow_http: bool = True,
) -> Tuple[str, Dict[str, int]]:
    """
    Merge new scan entries with the previous good playlist when Rollback Guard triggers:
    1) Keep new scan entries first so newly discovered channels are never lost.
    2) Keep active entries from the previous playlist next.
    3) Append remaining previous entries to preserve playlist continuity.
    4) Deduplicate by normalized URL key and drop dead/invalid URLs.
    """
    active_norm = {normalize_url_key(u) for u in (active_urls or set()) if u}
    dead_norm = {normalize_url_key(u) for u in (dead_urls or set()) if u}
    _, prev_items = parse_m3u_to_channel_dicts(previous_m3u_text or "")

    merged_channels: List[Dict[str, Any]] = []
    seen_urls: Set[str] = set()
    stats = {
        "new_added": 0,
        "prev_active_kept": 0,
        "prev_other_kept": 0,
        "dups_dropped": 0,
        "dead_dropped": 0,
        "scheme_dropped": 0,
        "invalid_dropped": 0,
    }

    def _to_channel_dict(item: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        raw_u = str(item.get("url") or "").strip()
        if not raw_u:
            return None
        if validate_urls:
            ok_u, valid_u, _ = stage_url_validation(raw_u)
            if not ok_u:
                stats["invalid_dropped"] += 1
                return None
        else:
            valid_u = clean_url(raw_u)
            if not valid_u:
                stats["invalid_dropped"] += 1
                return None
        if not allow_http and valid_u.lower().startswith("http://"):
            stats["scheme_dropped"] += 1
            return None
        u_key = normalize_url_key(valid_u)
        if not u_key:
            stats["invalid_dropped"] += 1
            return None
        if u_key in dead_norm and u_key not in active_norm:
            stats["dead_dropped"] += 1
            return None
        if u_key in seen_urls:
            stats["dups_dropped"] += 1
            return None
        seen_urls.add(u_key)
        nm = str(item.get("name") or "").strip()
        ck = str(item.get("canonical_key") or "").strip()
        grp = _resolve_final_category(nm, str(item.get("raw_group") or item.get("group") or ""), valid_u, ck)
        return {
            "name": nm,
            "canonical_key": ck,
            "quality": item.get("quality") or "STD",
            "group": grp,
            "url": valid_u,
            "source_url": item.get("source_url") or valid_u,
            "referer": item.get("referer", ""),
            "user_agent": item.get("user_agent", ""),
            "latency_ms": int(item.get("latency_ms", 999999)),
            "rank_score": float(item.get("rank_score", 50.0)),
            "kind": item.get("kind") or ("hls" if ".m3u8" in valid_u.lower() else ("dash" if ".mpd" in valid_u.lower() else "media")),
            "status": "APPROVED_CHANNEL",
        }

    # 1. New scan entries first
    for item in (new_entries or []):
        ch = _to_channel_dict(item)
        if ch is not None:
            merged_channels.append(ch)
            stats["new_added"] += 1

    # 2. Active entries from previous playlist
    for item in prev_items:
        uk = normalize_url_key(str(item.get("url") or ""))
        if uk in active_norm:
            ch = _to_channel_dict(item)
            if ch is not None:
                merged_channels.append(ch)
                stats["prev_active_kept"] += 1

    # 3. Remaining entries from previous playlist
    for item in prev_items:
        ch = _to_channel_dict(item)
        if ch is not None:
            merged_channels.append(ch)
            stats["prev_other_kept"] += 1

    merged_m3u = render_master_m3u(merged_channels, priority_names=priority_names, validate_urls=validate_urls)
    return merged_m3u, stats


def normalize_channel_key(name: str) -> str:
    s = str(name or "").strip().lower().replace("&", " and ")
    s = re.sub(r"\[[^\]]*\]|\([^\)]*\)", " ", s)
    s = re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def normalize_core_channel_key(name: str) -> str:
    can_key, _, _ = resolve_canonical_channel(name)
    if can_key:
        return can_key
    s = re.sub(r"\b(hd|fhd|uhd|4k|sd|hevc|h264|h265|live|bd|in|bengali|tv|channel)\b", " ", normalize_channel_key(name))
    return re.sub(r"\s+", " ", s).strip()


def normalize_url_key(url: str) -> str:
    u = str(url or "").strip()
    if not u:
        return ""
    parsed = safe_urlparse(u)
    if not parsed:
        return u.lower()
    scheme = "https" if parsed.scheme.lower() == "http" else parsed.scheme.lower()
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    port = parsed.port
    netloc = f"{host}:{port}" if port and not ((scheme == "https" and port == 443) or (scheme == "http" and port == 80)) else host
    clean_path = re.sub(r"/+", "/", parsed.path or "/")
    return urllib.parse.urlunparse((scheme, netloc, clean_path, "", parsed.query, ""))


def parse_m3u_to_channel_dicts(m3u_text: str, latency_lookup: Optional[Dict[str, int]] = None) -> Tuple[str, List[Dict[str, Any]]]:
    header = '#EXTM3U url-tvg="" x-tvg-url=""'
    items: List[Dict[str, Any]] = []
    pending_extinf = ""
    pending_referer = ""
    pending_user_agent = ""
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
            pending_referer = ""
            pending_user_agent = ""
            continue
        if line.upper().startswith("#EXTVLCOPT:"):
            option = line.split(":", 1)[1]
            key, sep, value = option.partition("=")
            if sep and key.strip().lower() in ("http-referrer", "http-referer", "http-origin"):
                pending_referer = value.strip().strip('"').strip()
            elif sep and key.strip().lower() == "http-user-agent":
                pending_user_agent = value.strip().strip('"').strip()
            continue
        if line.upper().startswith("#EXTHTTP:"):
            try:
                hdr_obj = json.loads(line.split(":", 1)[1])
                if isinstance(hdr_obj, dict):
                    for h_key, h_value in hdr_obj.items():
                        if str(h_key).lower() in ("referer", "referrer", "origin"):
                            pending_referer = str(h_value).strip()
                        elif str(h_key).lower() == "user-agent":
                            pending_user_agent = str(h_value).strip()
            except (ValueError, TypeError) as _exc:
                log(f"Ignored error: {type(_exc).__name__}: {_exc}")
            continue
        if line.startswith("#"):
            continue
        url = line
        if not url.startswith(("http://", "https://", "rtmp://", "rtsp://")):
            pending_extinf = ""
            continue
        ext_meta = _extract_extinf_metadata(pending_extinf)
        m_tvg = re.search(r'tvg-name=(?:"([^"]*)"|\'([^\']*)\')', pending_extinf, re.I)
        tvg_name = (m_tvg.group(1) if m_tvg and m_tvg.group(1) is not None else (m_tvg.group(2) if m_tvg else "")).strip()
        after_comma = pending_extinf.rsplit(",", 1)[1].strip() if "," in pending_extinf else ""
        raw_grp = ext_meta.get("group_title", "")
        name, can_key, qual, ident_meta = stage_channel_identification(tvg_name or after_comma, url, extinf_meta=ext_meta, group_title=raw_grp)
        group = _resolve_final_category(name, raw_grp, url, can_key)
        norm_u = normalize_url_key(url)
        lat_ms = int(lat_map.get(url, lat_map.get(norm_u, -1)))
        if lat_ms < 0:
            m_lat = re.search(r'tvg-latency=(?:"(\d+)"|\'(\d+)\'|(\d+))', pending_extinf, re.I)
            lat_ms = int(m_lat.group(1) or m_lat.group(2) or m_lat.group(3)) if m_lat else 999999
        m_score = re.search(r'tvg-score=(?:"([0-9.]+)"|\'([0-9.]+)\'|([0-9.]+))', pending_extinf, re.I)
        rank_score = float((m_score.group(1) or m_score.group(2) or m_score.group(3)) if m_score else 50.0)
        if pending_extinf:
            extinf = (
                re.sub(r'(group-title=)(?:"[^"]*"|\'[^\']*\')', rf'\1"{group}"', pending_extinf, count=1, flags=re.I)
                if re.search(r'group-title=(?:"[^"]*"|\'[^\']*\')', pending_extinf, re.I)
                else pending_extinf.replace("#EXTINF:-1", f'#EXTINF:-1 group-title="{group}"', 1)
            )
        else:
            extinf = f'#EXTINF:-1 group-title="{group}" tvg-quality="{qual}",{name}'
        m_src = re.search(r'tvg-source=(?:"([^"]*)"|\'([^\']*)\')', pending_extinf, re.I)
        parsed_src_url = (m_src.group(1) if m_src and m_src.group(1) is not None else (m_src.group(2) if m_src else "")).strip()
        items.append({
            "name": name, "canonical_key": can_key, "composite_identity": ident_meta.get("composite_identity", can_key),
            "quality": qual, "norm_name": normalize_channel_key(name), "core_name": can_key or normalize_core_channel_key(name),
            "group": group, "raw_group": group, "url": url, "norm_url": norm_u,
            "source_url": parsed_src_url or url, "extinf": extinf, "latency_ms": lat_ms, "rank_score": rank_score,
            "referer": pending_referer, "user_agent": pending_user_agent,
        })
        pending_extinf = ""
        pending_referer = ""
        pending_user_agent = ""
    return header, items


def parse_custom_channel_spec(raw_line: str) -> Tuple[str, str]:
    line = str(raw_line or "").strip()
    if not line or line.startswith("#"):
        return "", ""
    for sep in (" | ", " -> "):
        if sep in line:
            left, right = line.split(sep, 1)
            url_part = clean_url(right.strip())
            if url_part:
                return left.strip(), url_part
    for pat in (r"^(.*?),\s*(https?://\S+)\s*$", r"^(.*?)\s+(https?://\S+)\s*$"):
        m = re.match(pat, line, re.I)
        if m:
            url_part = clean_url(m.group(2).strip())
            if url_part:
                return m.group(1).strip(), url_part
    return line, ""


def _resolve_custom_channels_file(txt_path: Path) -> Optional[Path]:
    if txt_path.exists() and txt_path.is_file():
        return txt_path
    parent = txt_path.parent if txt_path.parent.exists() else Path(".")
    target_lower = txt_path.name.lower()
    try:
        for candidate in parent.iterdir():
            if candidate.is_file() and candidate.name.lower() == target_lower:
                return candidate
    except Exception as _exc:
        log(f"Ignored error: {type(_exc).__name__}: {_exc}")
    return None


def load_custom_channel_specs(
    explicit_names: Optional[Iterable[Any]] = None,
    txt_path: Path = CUSTOM_CHANNELS_TXT,
    json_path: Path = CUSTOM_CHANNELS_JSON,
) -> List[Dict[str, str]]:
    raw_entries: List[Tuple[str, str]] = []
    if explicit_names is not None:
        for item in explicit_names:
            if isinstance(item, dict):
                nm = str(item.get("name") or item.get("channel") or "").strip()
                fb = clean_url(str(item.get("fallback_url") or item.get("url") or item.get("link") or ""))
                if nm:
                    raw_entries.append((nm, fb))
            else:
                nm, fb = parse_custom_channel_spec(str(item or ""))
                if nm:
                    raw_entries.append((nm, fb))
    else:
        env_top = os.getenv("CUSTOM_TOP_CHANNELS", "").strip()
        if env_top:
            for part in re.split(r"[\n;]+", env_top):
                nm, fb = parse_custom_channel_spec(part)
                if nm:
                    raw_entries.append((nm, fb))
        elif _resolve_custom_channels_file(txt_path) is not None:
            resolved_txt = _resolve_custom_channels_file(txt_path)
            assert resolved_txt is not None
            for line in resolved_txt.read_text(encoding="utf-8-sig", errors="ignore").splitlines():
                nm, fb = parse_custom_channel_spec(line)
                if nm:
                    raw_entries.append((nm, fb))
        elif json_path.exists():
            try:
                data = json.loads(json_path.read_text(encoding="utf-8-sig"))
            except Exception as exc:
                log(f"Failed reading {json_path}: {exc}")
                data = {}
            candidates_list = data if isinstance(data, list) else (data.get("custom_channels") or data.get("top_channels") or data.get("channels") or [])
            for row in candidates_list:
                if isinstance(row, dict):
                    nm = str(row.get("name") or row.get("channel") or "").strip()
                    fb = clean_url(str(row.get("fallback_url") or row.get("url") or row.get("link") or ""))
                    if nm:
                        raw_entries.append((nm, fb))
                else:
                    nm, fb = parse_custom_channel_spec(str(row or ""))
                    if nm:
                        raw_entries.append((nm, fb))

    if not raw_entries:
        raw_entries = [(nm, "") for nm in DEFAULT_CUSTOM_TOP_CHANNELS]

    ordered: List[Dict[str, str]] = []
    index_by_key: Dict[str, int] = {}
    for nm, fb in raw_entries:
        k = normalize_channel_key(nm)
        if not k:
            continue
        if k not in index_by_key:
            index_by_key[k] = len(ordered)
            ordered.append({"name": nm, "fallback_url": fb})
        elif fb and not ordered[index_by_key[k]]["fallback_url"]:
            ordered[index_by_key[k]]["fallback_url"] = fb
    log(f"Loaded {len(ordered)} custom channel spec(s) from {txt_path.name}")
    return ordered


def load_custom_top_channels(explicit_names: Optional[Iterable[Any]] = None) -> List[str]:
    return [spec["name"] for spec in load_custom_channel_specs(explicit_names)]


CUSTOM_SOURCE_PRIORITY_TIERS: Tuple[Tuple[str, ...], ...] = (
    ("aynaott", "ayna ott", "ayna"), ("jagobd", "jago bd", "jago"), ("gpcdn", "gp cdn", "gpcnd", "gp-cdn", "grameenphone", "gp"),
)
ALL_BD_OTT_SOURCE_TIERS: Tuple[Tuple[str, ...], ...] = (
    ("aynaott", "ayna.tv"),
    ("jagobd", "jagobd.com", "jago.tv"),
    ("gpcdn", "gpcnd", "gp-cdn", "grameenphone"),
    ("toffeelive", "toffee.live", "toffeelive.com"),
    ("bioscopelive", "bioscopelive.com"),
    ("bongobd", "bongobd.com", "bongo.tv"),
    ("tsports", "tsports.com", "tsportsbd"),
    ("rabbitholebd", "rabbitholebd.com"),
)


def _all_bd_ott_source_tier(entry: Dict[str, Any]) -> int:
    raw = str(entry.get("url") or "").strip()
    if not raw:
        return len(ALL_BD_OTT_SOURCE_TIERS)
    parsed = safe_urlparse(raw)
    host = (parsed.hostname or "").lower().strip(".") if parsed else ""
    if not host:
        return len(ALL_BD_OTT_SOURCE_TIERS)

    for tier_idx, tokens in enumerate(ALL_BD_OTT_SOURCE_TIERS):
        if any(host == token or host.endswith("." + token) or token in host.split(".") for token in tokens):
            return tier_idx
    return len(ALL_BD_OTT_SOURCE_TIERS)


def build_all_bd_ott_playlist(
    base_m3u_text: str, output_path: Path = ALL_BD_OTT_PLAYLIST_M3U, dedup_by_name: bool = True,
    latency_lookup: Optional[Dict[str, int]] = None, extra_m3u_texts: Optional[Iterable[str]] = None,
    validate_urls: bool = True,
) -> Dict[str, int]:
    header, entries = parse_m3u_to_channel_dicts(base_m3u_text or "", latency_lookup=latency_lookup)
    for extra_txt in (extra_m3u_texts or []):
        if extra_txt:
            _, extra_entries = parse_m3u_to_channel_dicts(extra_txt, latency_lookup=latency_lookup)
            entries.extend(extra_entries)

    tier_entries = []
    for ch in entries:
        raw_url = str(ch.get("url") or "")
        if validate_urls:
            ok_u, valid_u, _ = stage_url_validation(raw_url)
            if not ok_u:
                continue
        else:
            valid_u = raw_url
            if not valid_u.startswith(("http://", "https://")):
                continue
        ch_clean = dict(ch)
        ch_clean["url"] = valid_u
        ch_clean["norm_url"] = normalize_url_key(valid_u)
        tier = _all_bd_ott_source_tier(ch_clean)
        if tier < len(ALL_BD_OTT_SOURCE_TIERS):
            tier_entries.append((tier, ch_clean))

    tier_entries.sort(key=lambda pair: (pair[0], _category_priority_index(pair[1].get("group", "")), -float(pair[1].get("rank_score", 50.0)), int(pair[1].get("latency_ms", 999999))))

    seen_urls: Set[str] = set()
    seen_names: Set[str] = set()
    selected: List[Dict[str, Any]] = []
    tier_counts: Dict[int, int] = {i: 0 for i in range(len(ALL_BD_OTT_SOURCE_TIERS))}

    for tier, ch in tier_entries:
        u_key = ch.get("norm_url") or normalize_url_key(ch.get("url", ""))
        n_key = ch.get("norm_name") or normalize_channel_key(ch.get("name", ""))
        c_key = ch.get("core_name") or normalize_core_channel_key(ch.get("name", ""))
        if not u_key or u_key in seen_urls or (dedup_by_name and ((n_key and n_key in seen_names) or (c_key and c_key in seen_names))):
            continue
        seen_urls.add(u_key)
        if n_key:
            seen_names.add(n_key)
        if c_key:
            seen_names.add(c_key)
        selected.append(ch)
        tier_counts[tier] += 1

    out_lines = [header]
    for ch in selected:
        out_lines.append(str(ch.get("extinf") or f'#EXTINF:-1 group-title="{ch.get("group", "English / Entertainment")}",{ch.get("name", "Channel")}'))
        out_lines.extend(_m3u_request_directives(ch))
        out_lines.append(str(ch["url"]))

    final_m3u_content = "\n".join(out_lines) + "\n"
    target_out = Path(output_path).resolve()
    atomic_write_text(target_out, final_m3u_content)
    if target_out != ALL_BD_OTT_PLAYLIST_M3U:
        atomic_write_text(ALL_BD_OTT_PLAYLIST_M3U, final_m3u_content)

    stats = {
        "total": len(selected), "aynaott": tier_counts.get(0, 0), "jagobd": tier_counts.get(1, 0),
        "gpcdn": tier_counts.get(2, 0), "toffee": tier_counts.get(3, 0), "bioscope": tier_counts.get(4, 0),
        "bongo": tier_counts.get(5, 0), "tsports": tier_counts.get(6, 0), "rabbithole": tier_counts.get(7, 0),
        "other_bd_ott": tier_counts.get(8, 0),
    }
    log(
        f"All BD OTT playlist -> {output_path}: total={stats['total']} "
        f"(aynaott={stats['aynaott']}, jagobd={stats['jagobd']}, gpcdn={stats['gpcdn']}, "
        f"toffee={stats['toffee']}, bioscope={stats['bioscope']}, bongo={stats['bongo']}, "
        f"tsports={stats['tsports']}, rabbithole={stats['rabbithole']}, other_bd_ott={stats['other_bd_ott']})"
    )
    return stats


def _custom_source_priority_tier(entry: Dict[str, Any]) -> int:
    blob = " ".join(str(entry.get(k) or "") for k in ("source_url", "url", "source_type", "extinf")).lower()
    for tier_idx, tokens in enumerate(CUSTOM_SOURCE_PRIORITY_TIERS):
        if any(tok in blob for tok in tokens):
            return tier_idx
    return len(CUSTOM_SOURCE_PRIORITY_TIERS)


CUSTOM_SUSPICIOUS_URL_TOKENS: Tuple[str, ...] = (
    "dfsdfsdf",
    "placeholder",
    "dummy",
    "example.com",
    "test123",
)

CUSTOM_CHANNEL_NEGATIVE_RULES: Dict[str, Dict[str, Any]] = {
    "star jalsha": {"country": "IN", "neg": ("russia", "smotrim", "ooe", "rtv-ooe", "austria")},
    "zee bangla": {"country": "IN", "neg": ("russia", "smotrim", "ooe", "rtv-ooe", "austria")},
    "colors bangla": {"country": "IN", "neg": ("russia", "smotrim", "ooe", "rtv-ooe", "austria")},
    "jalsha movies": {"country": "IN", "neg": ("russia", "smotrim", "ooe", "rtv-ooe", "austria")},
    "gazi tv": {"country": "BD", "neg": ("russia", "smotrim", "ooe", "rtv-ooe", "austria")},
    "gtv": {"country": "BD", "neg": ("russia", "smotrim", "ooe", "rtv-ooe", "austria")},
    "deepto tv": {"country": "BD", "neg": ("dfsdfsdf", "dummy", "placeholder", "smotrim")},
    "deepto": {"country": "BD", "neg": ("dfsdfsdf", "dummy", "placeholder", "smotrim")},
    "ntv": {"country": "BD", "neg": ("russia", "smotrim", "ooe", "skygo.mn", "mongolia")},
    "rtv": {"country": "BD", "neg": ("rtv-ooe", "ooe.at", "austria", "russia", "smotrim")},
    "channel 1": {"country": "BD", "neg": ("russia1", "smotrim.ru", "vgtrk", "russia")},
    "duronto tv": {"country": "BD", "neg": ("dfsdfsdf", "dummy", "placeholder")},
    "rajdhani tv": {"country": "BD", "neg": ("russia", "smotrim", "ooe")},
}


def _is_valid_custom_candidate(raw_target: str, entry: Dict[str, Any]) -> Tuple[bool, str]:
    """Validate custom channel candidate against dummy URLs, numeric tvg-id collisions, and wrong-country streams."""
    url_l = str(entry.get("url") or "").strip().lower()
    name_l = str(entry.get("name") or "").strip().lower()
    group_l = str(entry.get("group") or entry.get("raw_group") or "").strip().lower()
    src_l = str(entry.get("source_url") or "").strip().lower()
    ext_l = str(entry.get("extinf") or "").lower()

    if not url_l.startswith(("http://", "https://")) or any(tok in url_l for tok in CUSTOM_SUSPICIOUS_URL_TOKENS):
        return False, "invalid_or_dummy_url"

    # Guard against short numeric tvg-id collisions (e.g. tvg-id="1" matching "Channel 1" to Russia 1)
    m_tvg = re.search(r'tvg-id=(?:"([^"]*)"|\'([^\']*)\')', ext_l, re.I)
    tvg_id = (m_tvg.group(1) if m_tvg and m_tvg.group(1) is not None else (m_tvg.group(2) if m_tvg else "")).strip().lower()
    if tvg_id.isdigit() and len(tvg_id) <= 2 and normalize_channel_key(raw_target) != tvg_id:
        return False, "numeric_tvg_id_collision"

    target_norm = normalize_channel_key(raw_target)
    target_core = normalize_core_channel_key(raw_target)
    rule = CUSTOM_CHANNEL_NEGATIVE_RULES.get(target_norm) or CUSTOM_CHANNEL_NEGATIVE_RULES.get(target_core)
    if rule:
        if any(neg in url_l or neg in name_l for neg in rule.get("neg", ())):
            return False, "negative_keyword_match"
        expected_country = rule.get("country")
        if expected_country == "BD" and group_l and "india" in group_l and "bangladesh" not in group_l:
            return False, "country_mismatch"
        if expected_country == "IN" and group_l and "bangladesh" in group_l and "india" not in group_l:
            return False, "country_mismatch"

    if src_l in ("recovery_grace_cache", "stored_backup_pool") and any(tok in url_l for tok in CUSTOM_SUSPICIOUS_URL_TOKENS):
        return False, "unverified_dummy_cache_entry"

    return True, "ok"


def _matches_priority_name(entry: Dict[str, Any], raw_target: str) -> bool:
    target_norm = normalize_channel_key(raw_target)
    entry_norm = entry.get("norm_name") or normalize_channel_key(entry.get("name", ""))
    if not target_norm or not entry_norm:
        return False
    if target_norm == entry_norm:
        return True

    target_core = normalize_core_channel_key(raw_target)
    entry_core = entry.get("core_name") or normalize_core_channel_key(entry.get("name", ""))
    if target_core and entry_core and target_core == entry_core:
        return True

    target_key, _, _ = resolve_canonical_channel(raw_target)
    entry_key = str(entry.get("canonical_key") or "").strip().lower()
    if target_key and entry_key and target_key == entry_key:
        return True

    if len(target_core) >= 4 and len(entry_core) >= 4:
        if difflib.SequenceMatcher(None, target_core, entry_core).ratio() >= 0.88:
            return True
    return False


def find_near_match_suggestions(raw_target: str, entries: Iterable[Dict[str, Any]], limit: int = 5, min_ratio: float = 0.55) -> List[Tuple[str, float]]:
    target_norm = normalize_channel_key(raw_target)
    if not target_norm:
        return []
    target_tokens = {t for t in target_norm.split() if len(t) >= 2}
    scored_candidates: Dict[str, Tuple[str, float]] = {}
    for ch in entries:
        actual_name = str(ch.get("name") or "").strip()
        cand_norm = ch.get("norm_name") or normalize_channel_key(actual_name)
        if not actual_name or not cand_norm or cand_norm == target_norm:
            continue
        seq_ratio = difflib.SequenceMatcher(None, target_norm, cand_norm).ratio()
        cand_tokens = {t for t in cand_norm.split() if len(t) >= 2}
        token_overlap = len(target_tokens & cand_tokens) / float(len(target_tokens)) if target_tokens else 0.0
        combined_score = round((seq_ratio * 0.65) + (token_overlap * 0.35), 3)
        if combined_score >= min_ratio or (target_tokens and (target_tokens & cand_tokens)):
            prev = scored_candidates.get(actual_name)
            if not prev or combined_score > prev[1]:
                scored_candidates[actual_name] = (actual_name, combined_score)
    return sorted(scored_candidates.values(), key=lambda x: (-x[1], x[0].lower()))[:limit]


def write_unmatched_suggestions_report(unmatched_items: List[Tuple[str, str, str, List[Tuple[str, float]]]], output_path: Path = UNMATCHED_SUGGESTIONS_TXT) -> None:
    lines = ["=== CUSTOM LIST UNMATCHED NAMES & NEARBY SUGGESTIONS ===", f"Total unmatched custom names: {len(unmatched_items)}", ""]
    if not unmatched_items:
        lines.append("All custom names matched exact entries in the playlist.")
    else:
        for idx, (target_name, fallback_url, fallback_status, suggestions) in enumerate(unmatched_items, start=1):
            lines.append(f"{idx}. Custom Name Not Found (Exact): {target_name}")
            if fallback_url:
                lines.append(f"   -> Fallback Link: {fallback_url} [{fallback_status}]")
            if suggestions:
                for s_name, score in suggestions:
                    lines.append(f"   -> Possible Match: {s_name} (similarity: {score:.2f})")
            else:
                lines.append("   -> Possible Match: None found")
            lines.append("")
    atomic_write_text(output_path, "\n".join(lines).rstrip() + "\n")


# Names produced when a video segment or ad URL is mistaken for a channel
_SEGMENT_NAME_RE = re.compile(
    r"^(\d+|epid=.*|index \d+ \d+|l( \d+){2,}|media \w+ b\d+ \d+|chunks)$", re.IGNORECASE
)


_PLACEHOLDER_NAME_RE = re.compile(
    r"^(playlist|master|index|stream|chunklist|unknown|unnamed|mono|live)([ _-]?\d+)?$", re.IGNORECASE
)


# Segment names and URLs seen in the playlist, plus audio-only radio files
_SEGMENT_NAME_EXTRA_RE = re.compile(
    r"^(seg \d+( hd)?|media \w+ \d+( \d+)?|\d+( \d+){2,}( hd)?|\d+ \d{4,}|playlist\w* \d{4,}|segment \d+( .*)?|block)$", re.IGNORECASE
)
_JUNK_URL_RE = re.compile(
    r"/beacon/|[?&]seg_id=\d|/segment[-_][^/?]*\.ts($|\?)|\d{5,}\.ts($|\?)|/media_\w+_\d+\.ts($|\?)|\d-\d{4,}\.ts($|\?)|\.(mp3|aac)($|\?)", re.IGNORECASE
)


def drop_junk_entries(m3u_text: str) -> str:
    """Remove channel blocks that are video segments, radio files or unnamed placeholders."""
    out: List[str] = []
    block: List[str] = []
    dropped = 0
    for line in m3u_text.splitlines():
        if line.startswith("#EXTINF"):
            out.extend(block)
            block = [line]
        elif not block:
            out.append(line)
        else:
            block.append(line)
            if line.strip() and not line.startswith("#"):
                name = block[0].rsplit(",", 1)[-1].strip()
                if (_SEGMENT_NAME_RE.match(name) or _PLACEHOLDER_NAME_RE.match(name)
                        or _SEGMENT_NAME_EXTRA_RE.match(name) or _JUNK_URL_RE.search(line.strip())):
                    dropped += 1
                else:
                    out.extend(block)
                block = []
    out.extend(block)
    log(f"Junk filter removed {dropped} entries.")
    return "\n".join(out) + "\n"


def _is_junk_or_beacon_entry(entry: Dict[str, Any]) -> bool:
    if _SEGMENT_NAME_RE.match(str(entry.get("name") or "").strip()):
        return True
    url = str(entry.get("url") or "").lower()
    name = str(entry.get("name") or "").strip().lower()
    if any(tok in url for tok in ("/beacon/", "bcn=1", "seen-ad=", "redirect_url=", "seg_id=")):
        return True
    if re.match(r"^seg\s+\d+", name):
        return True
    if name in ("playlist", "master", "index", "stream", "chunklist", "unknown", "unnamed"):
        return True
    return False


def build_custom_priority_playlist(
    base_m3u_text: str, custom_top_names: Optional[Iterable[str]] = None,
    output_path: Path = CUSTOM_PLAYLIST_M3U, dedup_by_name: bool = True,
    latency_lookup: Optional[Dict[str, int]] = None, validate_urls: bool = True,
    extra_entries: Optional[Iterable[Dict[str, Any]]] = None,
    write_report: bool = True,
) -> Dict[str, int]:
    header, entries = parse_m3u_to_channel_dicts(base_m3u_text, latency_lookup=latency_lookup)
    if extra_entries:
        for ex in extra_entries:
            ex_url = clean_url(str(ex.get("url") or ""))
            if not ex_url:
                continue
            ex_name = str(ex.get("name") or "").strip()
            ex_grp = str(ex.get("group") or "English / Entertainment").strip()
            disp_name, can_key, qual, _ = stage_channel_identification(ex_name, ex_url, group_title=ex_grp)
            grp = _resolve_final_category(disp_name, ex_grp, ex_url, can_key)
            ex_copy = {
                "name": disp_name,
                "canonical_key": can_key,
                "composite_identity": can_key,
                "quality": ex.get("quality") or qual,
                "norm_name": normalize_channel_key(disp_name),
                "core_name": can_key or normalize_core_channel_key(disp_name),
                "group": grp,
                "raw_group": grp,
                "url": ex_url,
                "norm_url": normalize_url_key(ex_url),
                "source_url": str(ex.get("source_url") or ex_url),
                "extinf": f'#EXTINF:-1 group-title="{grp}" tvg-id="{can_key}" tvg-quality="{ex.get("quality") or qual}",{disp_name}',
                "latency_ms": int(ex.get("latency_ms", 999999)),
                "rank_score": float(ex.get("rank_score", 60.0)),
                "referer": str(ex.get("referer") or ""),
                "user_agent": str(ex.get("user_agent") or ""),
            }
            entries.append(ex_copy)
    valid_entries = []
    for ch in entries:
        raw_url = str(ch.get("url") or "")
        if validate_urls:
            ok_u, valid_u, _ = stage_url_validation(raw_url)
            if not ok_u:
                continue
        else:
            valid_u = raw_url
            if not valid_u.startswith(("http://", "https://")):
                continue
        if _is_junk_or_beacon_entry(ch):
            continue
        ch_clean = dict(ch)
        ch_clean["url"] = valid_u
        ch_clean["norm_url"] = normalize_url_key(valid_u)
        valid_entries.append(ch_clean)

    custom_specs = load_custom_channel_specs(custom_top_names)
    entries_sorted = sorted(valid_entries, key=lambda c: (_custom_source_priority_tier(c), -float(c.get("rank_score", 50.0)), int(c.get("latency_ms", 999999))))

    seen_urls: Set[str] = set()
    seen_names: Set[str] = set()
    used_indices: Set[int] = set()
    custom_slots: List[Tuple[str, Dict[str, Any]]] = []
    unmatched_report: List[Tuple[str, str, str, List[Tuple[str, float]]]] = []
    fallback_added = 0
    matched_spec_keys: Set[str] = set()

    for spec in custom_specs:
        target = spec["name"]
        fallback_url = spec.get("fallback_url", "")
        target_key = normalize_channel_key(target)
        matched_idx: Optional[int] = None
        for idx, ch in enumerate(entries_sorted):
            if idx in used_indices:
                continue
            if _matches_priority_name(ch, target):
                ok_cand, _ = _is_valid_custom_candidate(target, ch)
                if not ok_cand:
                    continue
                u_key = ch["norm_url"]
                n_key = ch["norm_name"]
                c_key = ch["core_name"]
                if not u_key or u_key in seen_urls:
                    continue
                if dedup_by_name and ((n_key and n_key in seen_names) or (c_key and c_key in seen_names)):
                    continue
                matched_idx = idx
                break

        if matched_idx is not None:
            ch = entries_sorted[matched_idx]
            used_indices.add(matched_idx)
            seen_urls.add(ch["norm_url"])
            if ch["norm_name"]:
                seen_names.add(ch["norm_name"])
            if ch["core_name"]:
                seen_names.add(ch["core_name"])
            if target_key:
                matched_spec_keys.add(target_key)
                seen_names.add(target_key)
            custom_slots.append((target, ch))
            continue

        if fallback_url:
            fb_u = clean_url(fallback_url)
            fb_ok, _, fb_rsn = stage_url_validation(fb_u)
            if fb_ok:
                fb_norm_u = normalize_url_key(fb_u)
                if fb_norm_u not in seen_urls:
                    disp_name, can_key, qual, _ = stage_channel_identification(target, fb_u)
                    fb_grp = _resolve_final_category(disp_name, "", fb_u, can_key)
                    fb_entry = {
                        "name": disp_name, "canonical_key": can_key, "quality": qual,
                        "norm_name": normalize_channel_key(disp_name), "core_name": can_key,
                        "group": fb_grp, "url": fb_u, "norm_url": fb_norm_u, "source_url": fb_u,
                        "extinf": f'#EXTINF:-1 group-title="{fb_grp}" tvg-logo="" tvg-id="{can_key}" tvg-quality="{qual}",{target}',
                        "latency_ms": 999999, "rank_score": 40.0,
                    }
                    seen_urls.add(fb_norm_u)
                    if target_key:
                        matched_spec_keys.add(target_key)
                        seen_names.add(target_key)
                    custom_slots.append((target, fb_entry))
                    fallback_added += 1
                    continue
            unmatched_report.append((target, fallback_url, f"fallback_invalid:{fb_rsn}", find_near_match_suggestions(target, entries_sorted)))
        else:
            unmatched_report.append((target, "", "no_fallback", find_near_match_suggestions(target, entries_sorted)))

    custom_matched_count = len(custom_slots)

    remaining_entries: List[Tuple[str, Dict[str, Any]]] = []
    for idx, ch in enumerate(entries_sorted):
        if idx in used_indices:
            continue
        u_key = ch["norm_url"]
        n_key = ch["norm_name"]
        c_key = ch["core_name"]
        if not u_key or u_key in seen_urls:
            continue
        if dedup_by_name and ((n_key and n_key in seen_names) or (c_key and c_key in seen_names)):
            continue
        seen_urls.add(u_key)
        if n_key:
            seen_names.add(n_key)
        if c_key:
            seen_names.add(c_key)
        remaining_entries.append((str(ch.get("name") or "Channel"), ch))

    remaining_entries.sort(key=lambda pair: (_category_priority_index(pair[1].get("group", "")), -float(pair[1].get("rank_score", 50.0)), pair[0].lower()))

    def _strip_logo_and_rename(extinf_line: str, target_name: str, fallback_grp: str, fallback_id: str) -> str:
        line = str(extinf_line or "").strip()
        if not line.upper().startswith("#EXTINF"):
            return f'#EXTINF:-1 group-title="{fallback_grp}" tvg-logo="" tvg-id="{fallback_id}",{target_name}'
        if re.search(r'tvg-logo=(?:"[^"]*"|\'[^\']*\')', line, re.I):
            line = re.sub(r'tvg-logo=(?:"[^"]*"|\'[^\']*\')', 'tvg-logo=""', line, count=1, flags=re.I)
        else:
            line = line.replace("#EXTINF:-1", '#EXTINF:-1 tvg-logo=""', 1)
        if "," in line:
            prefix, _ = line.rsplit(",", 1)
            line = f"{prefix},{target_name}"
        else:
            line = f"{line},{target_name}"
        return line

    out_lines = [header]
    for display_name, ch in custom_slots:
        extinf = _strip_logo_and_rename(
            str(ch.get("extinf") or ""),
            display_name,
            str(ch.get("group") or "English / Entertainment"),
            str(ch.get("canonical_key") or ""),
        )
        out_lines.append(extinf)
        out_lines.extend(_m3u_request_directives(ch))
        out_lines.append(str(ch["url"]))

    for display_name, ch in remaining_entries:
        extinf = _strip_logo_and_rename(
            str(ch.get("extinf") or ""),
            display_name,
            str(ch.get("group") or "English / Entertainment"),
            str(ch.get("canonical_key") or ""),
        )
        out_lines.append(extinf)
        out_lines.extend(_m3u_request_directives(ch))
        out_lines.append(str(ch["url"]))

    atomic_write_text(output_path, "\n".join(out_lines) + "\n")
    if write_report:
        write_unmatched_suggestions_report(unmatched_report)

    stats = {
        "total": custom_matched_count + len(remaining_entries),
        "top_matched": custom_matched_count,
        "fallback_added": fallback_added,
        "unmatched": len(unmatched_report),
        "rest": len(remaining_entries),
    }
    log(
        f"Custom priority playlist -> {output_path}: total={stats['total']} "
        f"(top_matched={stats['top_matched']}, fallback_added={stats['fallback_added']}, "
        f"unmatched={stats['unmatched']}, rest={stats['rest']})"
    )
    return stats


def _extract_playlist_metrics(m3u_text: str) -> Dict[str, Any]:
    _, entries = parse_m3u_to_channel_dicts(m3u_text or "")
    cat_counts: Dict[str, int] = {}
    canonicals: Set[str] = set()
    urls: Set[str] = set()
    for ch in entries:
        grp = str(ch.get("group") or "English / Entertainment")
        cat_counts[grp] = cat_counts.get(grp, 0) + 1
        if ch.get("canonical_key"):
            canonicals.add(str(ch["canonical_key"]))
        if ch.get("norm_url"):
            urls.add(str(ch["norm_url"]))
    return {"total": len(entries), "categories": cat_counts, "canonicals": canonicals, "urls": urls}


def evaluate_smart_rollback_guard(
    prev_m3u_text: str, new_m3u_text: str,
    min_keep_ratio: float = MIN_KEEP_RATIO,
    min_identity_keep_ratio: float = MIN_IDENTITY_KEEP_RATIO,
    min_category_keep_ratio: float = MIN_CATEGORY_KEEP_RATIO,
) -> Tuple[bool, Dict[str, Any]]:
    prev_m = _extract_playlist_metrics(prev_m3u_text)
    new_m = _extract_playlist_metrics(new_m3u_text)

    if prev_m["total"] == 0:
        return True, {"reason": "no_previous_baseline", "prev_count": 0, "new_count": new_m["total"]}
    if new_m["total"] == 0:
        return False, {"reason": "new_playlist_empty", "prev_count": prev_m["total"], "new_count": 0}

    count_ratio = new_m["total"] / float(max(1, prev_m["total"]))
    identity_retention_ratio = len(prev_m["canonicals"] & new_m["canonicals"]) / float(max(1, len(prev_m["canonicals"]))) if prev_m["canonicals"] else 1.0
    cat_retention_scores: Dict[str, float] = {
        cat: round(new_m["categories"].get(cat, 0) / float(cnt), 3)
        for cat, cnt in prev_m["categories"].items() if cnt >= 3
    }
    avg_cat_retention = sum(cat_retention_scores.values()) / float(len(cat_retention_scores)) if cat_retention_scores else 1.0
    severe_cat_drops = {cat: sc for cat, sc in cat_retention_scores.items() if sc < 0.40}

    should_keep = (
        count_ratio >= min_keep_ratio
        and identity_retention_ratio >= min_identity_keep_ratio
        and avg_cat_retention >= min_category_keep_ratio
        and len(severe_cat_drops) <= 1
    )
    return should_keep, {
        "prev_count": prev_m["total"], "new_count": new_m["total"],
        "count_ratio": round(count_ratio, 3), "identity_retention_ratio": round(identity_retention_ratio, 3),
        "category_retention_ratio": round(avg_cat_retention, 3), "severe_category_drops": severe_cat_drops,
        "approved": should_keep,
    }


def run_automated_regression_tests(
    final_playlist_text: str, custom_playlist_text: str,
    recovery_summary: Dict[str, int], source_intel_data: Dict[str, Any],
    dashboard_data: Dict[str, Any], channel_intel_data: Dict[str, Any],
    now_ts: int,
) -> Dict[str, Any]:
    checks: Dict[str, Dict[str, Any]] = {}

    def record_check(name: str, ok: bool, detail: str) -> None:
        checks[name] = {"passed": bool(ok), "detail": detail}

    check_playlist_urls = os.getenv("REGRESSION_CHECK_URLS", "false").lower() in ("1", "true", "yes")
    valid_master, master_details = validate_playlist_content(MASTER_PLAYLIST_M3U, min_entries=1, required_categories=None, check_urls=check_playlist_urls)
    record_check("playlist_integrity", valid_master, f"valid={valid_master}, entries={master_details['entry_count']}, extinf={master_details['extinf_count']}, error={master_details.get('error')}")

    valid_custom, custom_details = validate_playlist_content(CUSTOM_PLAYLIST_M3U, min_entries=1, required_categories=None, check_urls=check_playlist_urls)
    record_check("custom_playlist_integrity", valid_custom, f"valid={valid_custom}, entries={custom_details['entry_count']}, extinf={custom_details['extinf_count']}, error={custom_details.get('error')}")

    cat_hits = sum(1 for ch in [
        ("Jamuna TV", "India", "Bangladesh / News"),
        ("Star Jalsha HD", "English", "India / Entertainment"),
        ("9XM", "Bangladesh", "India / Hindi Music"),
        ("HBO", "India", "English / Movies"),
    ] if auto_correct_channel_category(ch[0], ch[1], "https://example.com/a.m3u8")[0] == ch[2])
    record_check("category_classification", cat_hits == 4, f"passed={cat_hits}/4")

    cat_mismatches = master_details.get("category_mismatches", [])
    record_check("master_playlist_categories", len(cat_mismatches) == 0, f"mismatches={len(cat_mismatches)}")

    id_a = build_advanced_channel_identity("Star Jalsha HD", "https://cdn1.example.com/a.m3u8", {"tvg_id": "StarJalsha.in"})
    id_b = build_advanced_channel_identity("Jalsha Bangla", "https://cdn2.example.com/b.m3u8", {"tvg_name": "Star Jalsha", "tvg_country": "IN"})
    record_check("canonical_identity_resolution", id_a["canonical_key"] == id_b["canonical_key"] == "star jalsha", f"a={id_a['canonical_key']}, b={id_b['canonical_key']}")

    _, dup_master = parse_m3u_to_channel_dicts(final_playlist_text or "")
    u_keys = [d["norm_url"] for d in dup_master if d.get("norm_url")]
    dups = len(u_keys) - len(set(u_keys))
    record_check("duplicate_removal", dups == 0, f"duplicates_in_master={dups}")

    dummy_m3u = (
        "#EXTM3U\n"
        '#EXTINF:-1 group-title="India / Entertainment",Star Jalsha\nhttps://cdn1.test/sj.m3u8\n'
        '#EXTINF:-1 group-title="Bangladesh / News",Jamuna TV\nhttps://cdn2.test/jamuna.m3u8\n'
        '#EXTINF:-1 group-title="English / Movies",HBO\nhttps://cdn3.test/hbo.m3u8\n'
    )
    tmp_custom = Path(".tmp_regression_custom.m3u")
    try:
        build_custom_priority_playlist(dummy_m3u, ["HBO", "Star Jalsha"], output_path=tmp_custom, validate_urls=False, write_report=False)
        _, parsed_tmp = parse_m3u_to_channel_dicts(tmp_custom.read_text(encoding="utf-8"))
        order_ok = [p["canonical_key"] for p in parsed_tmp[:2]] == ["hbo", "star jalsha"]
    finally:
        if tmp_custom.exists():
            tmp_custom.unlink()
    record_check("custom_ordering_preservation", order_ok, f"order_ok={order_ok}")

    rec_ok = RECOVERY_QUEUE_JSON.exists() and isinstance(recovery_summary, dict)
    record_check("recovery_engine_integrity", rec_ok, f"recovery_queue_exists={RECOVERY_QUEUE_JSON.exists()}")

    si_sources = source_intel_data.get("sources") if isinstance(source_intel_data, dict) else {}
    record_check("source_intelligence_db", isinstance(si_sources, dict), f"tracked_sources={len(si_sources) if isinstance(si_sources, dict) else 0}")

    ci_channels = channel_intel_data.get("channels") if isinstance(channel_intel_data, dict) else {}
    record_check("channel_intelligence_db", CHANNEL_INTELLIGENCE_JSON.exists() and isinstance(ci_channels, dict), f"unique_identities={len(ci_channels) if isinstance(ci_channels, dict) else 0}")

    sm = dashboard_data.get("stream_metrics") if isinstance(dashboard_data, dict) else {}
    dash_ok = isinstance(sm, dict) and "active_streams" in sm and "fast_premium_brand_streams" in sm
    record_check("dashboard_metrics_schema", dash_ok, f"metrics_keys={len(sm) if isinstance(sm, dict) else 0}")

    passed_count = sum(1 for v in checks.values() if v["passed"])
    failed_checks = [name for name, v in checks.items() if not v["passed"]]
    soft_failed = [name for name in failed_checks if name in REGRESSION_SOFT_CHECKS]
    hard_failed = [name for name in failed_checks if name not in REGRESSION_SOFT_CHECKS]

    report = {
        "updated_at": now_ts, "updated_at_utc": format_utc_timestamp(now_ts),
        "total_checks": len(checks), "passed_checks": passed_count, "failed_checks": failed_checks,
        "soft_failed_checks": soft_failed, "hard_failed_checks": hard_failed,
        "all_passed": len(hard_failed) == 0, "checks": checks,
    }
    atomic_write_json(REGRESSION_REPORT_JSON, report)
    return report


# =====================================================================
# MAIN ORCHESTRATION
# =====================================================================
def run_auto_update() -> int:
    start_monotonic = time.monotonic()
    now_ts = int(time.time())
    install_ssrf_socket_guard()
    log("Starting TestBot Unified Auto-Update Engine (V4.5)...")

    if ARGS.generate_only:
        log("=== GENERATE-ONLY MODE: Building playlists from verified cache ===")
        cache_data, _ = load_verified_cache()
        if not cache_data:
            log("ERROR: verified_pool.json is empty or missing. Run verification first.")
            return 1
        approved_from_cache = []
        for norm_u, entry in cache_data.items():
            if not isinstance(entry, dict):
                continue
            status = entry.get("status")
            if status in ("ok", "APPROVED_CHANNEL") and int(entry.get("verified_until", 0) or 0) > now_ts:
                url = entry.get("url") or norm_u
                meta = entry.get("meta", {}) if isinstance(entry.get("meta"), dict) else {}
                approved_from_cache.append({
                    "name": meta.get("name", "") or "Channel", "group": meta.get("group", "English / Entertainment"),
                    "url": url, "final_url": meta.get("final_url", url), "source_url": meta.get("source_url", url),
                    "canonical_key": meta.get("canonical_key", ""), "kind": meta.get("kind", "hls"),
                    "quality": meta.get("quality", "STD"), "latency_ms": int(meta.get("latency_ms", 999999)),
                    "rank_score": float(meta.get("rank_score", 50.0)), "status": "APPROVED_CHANNEL",
                })
        log(f"Loaded {len(approved_from_cache)} valid verified entries from cache.")
        if not approved_from_cache:
            log("ERROR: No valid unexpired entries in verified_pool.json.")
            return 1
        final_playlist_text = render_master_m3u(approved_from_cache)
        atomic_write_text(MASTER_PLAYLIST_M3U, final_playlist_text)
        atomic_write_text(LAST_GOOD_PLAYLIST_M3U, final_playlist_text)
        latency_lookup = {str(ch.get("url") or ""): int(ch.get("latency_ms", 999999)) for ch in approved_from_cache if ch.get("url")}
        build_custom_priority_playlist(final_playlist_text, latency_lookup=latency_lookup, extra_entries=approved_from_cache)
        extra_bd_ott_texts = []
        if DISCOVERED_IMPORTED_M3U.exists():
            try:
                extra_bd_ott_texts.append(DISCOVERED_IMPORTED_M3U.read_text(encoding="utf-8", errors="ignore"))
            except Exception as _exc:
                log(f"Ignored error: {type(_exc).__name__}: {_exc}")
        build_all_bd_ott_playlist(final_playlist_text, latency_lookup=latency_lookup, extra_m3u_texts=extra_bd_ott_texts)
        log("=== GENERATE-ONLY COMPLETE ===")
        return EXIT_OK

    discovery_data = load_json_dict(DISCOVERED_SOURCES_JSON)
    synth_data = load_json_dict(SYNTH_ENDPOINTS_JSON)
    history_data = load_json_dict(SOURCE_HISTORY_JSON)
    failure_state = load_failure_state(FAILURE_STATE_JSON)
    prev_recovery_q = load_json_dict(RECOVERY_QUEUE_JSON)
    prev_known_canonicals: Set[str] = set((prev_recovery_q.get("channels") or {}).keys()) if isinstance(prev_recovery_q.get("channels"), dict) else set()
    stream_stats = history_data.get("streams") if isinstance(history_data.get("streams"), dict) else {}

    verified_cache, _ = load_verified_cache()
    verify_progress = load_verify_progress()
    verify_items = load_verification_items(verify_progress)

    prev_baseline_text = ""
    if LAST_GOOD_PLAYLIST_M3U.exists():
        prev_baseline_text = LAST_GOOD_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore")
    elif MASTER_PLAYLIST_M3U.exists():
        prev_baseline_text = MASTER_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore")
    _, previous_channels = parse_m3u_to_channel_dicts(prev_baseline_text) if prev_baseline_text else ("", [])

    candidates, source_metrics, sched_summary = ingest_discovered_candidates(
        discovery_data, synth_data, history_data, failure_state, now_ts=now_ts, verified_cache_snapshot=verified_cache
    )
    log(
        f"Stage 1 (Discovered) -> {len(candidates)} candidate streams from {len(source_metrics)} sources "
        f"| retries_due={sched_summary['retry_pending_due']} | probes={sched_summary['permanent_recovery_probes']} "
        f"| deferred_temp={sched_summary['deferred_temporary']} | skipped_perm={sched_summary['skipped_permanent']} "
        f"| rot_pl_new={sched_summary['rotation_playlist_new']} | rot_pl_retest={sched_summary['rotation_playlist_retested_failed']} "
        f"| rot_novel={sched_summary['rotation_novel_domains']} | rot_stale={sched_summary['rotation_stale_rechecked']} "
        f"| fair_cut={sched_summary['fair_probe_cut_candidates']} | fair_src={sched_summary['fair_probe_sources_covered']} "
        f"| fair_new={sched_summary['fair_probe_new_source_items']} | fair_carry={sched_summary['fair_probe_carryover_items']}"
    )

    if ARGS.batch_size > 0 and not ARGS.force and len(candidates) > ARGS.batch_size:
        batch_size = ARGS.batch_size
        custom_batch = [c for c in candidates if c.get("custom_priority")]
        candidates = [c for c in candidates if not c.get("custom_priority")]
        cursor = int(verify_progress.get("cursor", 0) or 0)
        total_cand = len(candidates)
        if cursor >= total_cand:
            cursor = 0
            log(f"Cursor wrapped around: starting fresh from index 0/{total_cand}.")

        batch_candidates = []
        skipped_cooldown = 0
        checked_indices = 0
        idx = cursor
        while total_cand and len(batch_candidates) < batch_size and checked_indices < total_cand:
            cand = candidates[idx]
            norm_u = normalize_url_for_dedup(cand.get("url", ""))
            if not norm_u or is_url_in_cooldown(norm_u, force=ARGS.force, cache_snapshot=verified_cache):
                skipped_cooldown += 1
            else:
                batch_candidates.append(cand)
            idx = (idx + 1) % total_cand
            checked_indices += 1

        next_cursor = idx
        verify_progress["cursor"] = next_cursor
        verify_progress["last_batch_at"] = now_ts
        verify_progress["total_verified"] = int(verify_progress.get("total_verified", 0) or 0) + len(batch_candidates)
        log(f"Batch-cursor active: cursor {cursor}->{next_cursor}, selected {len(batch_candidates)}/{total_cand} (skipped {skipped_cooldown} in cooldown).")
        candidates = custom_batch + batch_candidates
    elif ARGS.force:
        log(f"--force flag active: skipping cooldown checks, verifying all {len(candidates)} candidates.")

    stage_stats = {
        "stage_url_validation_fail": 0, "stage_accessibility_fail": 0,
        "stage_playability_fail": 0, "stage_category_filtered": 0, "approved": 0,
    }
    approved_channels: List[Dict[str, Any]] = []
    stream_outcomes: Dict[str, bool] = {}
    pipeline_results: Dict[str, Tuple[bool, Optional[Dict[str, Any]], str]] = {}

    if candidates:
        workers = min(MAX_WORKERS, max(4, len(candidates)))
        hard_deadline = start_monotonic + MAX_PIPELINE_RUNTIME_SEC
        soft_deadline = start_monotonic + int(MAX_PIPELINE_RUNTIME_SEC * 0.85)
        log(f"Verifying {len(candidates)} candidates with workers={workers}, soft_budget={int(MAX_PIPELINE_RUNTIME_SEC*0.85)}s, hard_budget={MAX_PIPELINE_RUNTIME_SEC}s")

        completed_count = 0
        executor = ThreadPoolExecutor(max_workers=workers)
        fmap: Dict[Future, Dict[str, str]] = {}
        try:
            for item in candidates:
                fmap[executor.submit(evaluate_candidate_pipeline, item, stream_stats)] = item

            remaining = set(fmap.keys())
            while remaining:
                now_m = time.monotonic()
                if now_m >= hard_deadline:
                    log(f"Hard budget ({MAX_PIPELINE_RUNTIME_SEC}s) reached; cancelling {len(remaining)} pending futures.")
                    for f in remaining:
                        f.cancel()
                    break
                if now_m >= soft_deadline and completed_count >= max(50, len(candidates) // 5):
                    log(f"Soft budget reached with {completed_count}/{len(candidates)} completed; gracefully finalizing.")
                    for f in remaining:
                        f.cancel()
                    break

                wait_slice = min(10.0, max(1.0, hard_deadline - now_m))
                try:
                    for fut in as_completed(list(remaining), timeout=wait_slice):
                        remaining.discard(fut)
                        item = fmap[fut]
                        completed_count += 1
                        try:
                            ok, ch_obj, rsn = fut.result(timeout=2)
                        except Exception as exc:
                            ok, ch_obj, rsn = False, None, f"stage_accessibility:worker_error_{type(exc).__name__}"

                        u_str = item.get("url", "")
                        norm_u = normalize_url_for_dedup(u_str)
                        pipeline_results[u_str] = (ok, ch_obj, rsn)
                        stream_outcomes[u_str] = bool(ok)

                        if ok and ch_obj is not None:
                            stage_stats["approved"] += 1
                            approved_channels.append(ch_obj)
                            if norm_u:
                                verified_cache[norm_u] = {
                                    "url": u_str, "status": "ok",
                                    "verified_at": now_ts, "verified_until": now_ts + VERIFIED_POOL_TTL_SEC,
                                    "meta": ch_obj,
                                }
                                record_verification_item_in_memory(verify_items, norm_u, "ok", now_ts, fail_count=0, last_error="", meta={"url": u_str, "reason": rsn})
                            s_url = item.get("source_url", "")
                            if s_url in source_metrics:
                                source_metrics[s_url]["playable_streams"] += 1
                                source_metrics[s_url]["allowed_category_matches"] += 1
                        else:
                            if norm_u:
                                prev_f = int((verify_items.get(norm_u) or {}).get("fail_count", 0) or 0)
                                record_verification_item_in_memory(verify_items, norm_u, "fail", now_ts, fail_count=prev_f + 1, last_error=rsn[:100], meta={"url": u_str})
                            if rsn.startswith("stage_url_validation"):
                                stage_stats["stage_url_validation_fail"] += 1
                            elif rsn.startswith("stage_accessibility"):
                                stage_stats["stage_accessibility_fail"] += 1
                            elif rsn.startswith("stage_playability"):
                                stage_stats["stage_playability_fail"] += 1

                        if completed_count % 50 == 0:
                            elapsed = time.monotonic() - start_monotonic
                            log(f"Progress: {completed_count}/{len(candidates)} verified ({elapsed:.1f}s) | approved={stage_stats['approved']} | pending={len(remaining)}")
                except FuturesTimeoutError:
                    elapsed = time.monotonic() - start_monotonic
                    log(f"Heartbeat: {completed_count}/{len(candidates)} verified ({elapsed:.1f}s) | approved={stage_stats['approved']} | still pending={len(remaining)}")
        finally:
            executor.shutdown(wait=False, cancel_futures=True)

    atomic_write_json(VERIFIED_POOL_JSON, verified_cache, compact=True)
    verify_progress["items"] = verify_items
    verify_progress["_version"] = 2
    atomic_write_json(VERIFY_STATE_JSON, verify_progress, compact=True)

    log(f"Pipeline stats -> {stage_stats} | elapsed={time.monotonic() - start_monotonic:.1f}s")

    for src_u, metrics in source_metrics.items():
        if src_u == str(LAST_GOOD_PLAYLIST_M3U):
            continue
        succeeded = (metrics.get("playable_streams", 0) > 0) or bool(metrics.get("feed_ok", False))
        reason = "ok" if metrics.get("playable_streams", 0) > 0 else (str(metrics.get("feed_reason") or "no_playable_streams"))
        record_source_failure_outcome(failure_state, src_u, succeeded=succeeded, reason=reason, now_ts=now_ts)

    saved_failure_state = save_failure_state(failure_state, FAILURE_STATE_JSON, now_ts=now_ts)
    history_updated = update_long_term_source_history(source_metrics, saved_failure_state, stream_outcomes, now_ts=now_ts)
    stream_stats_updated = history_updated.get("streams") if isinstance(history_updated.get("streams"), dict) else {}

    post_t0 = time.monotonic()
    channel_intel_data = build_and_save_channel_intelligence(approved_channels, stream_stats_updated, now_ts=now_ts)
    recovery_queue_data, recovery_summary, export_channels = update_channel_recovery_engine(
        previous_channels, approved_channels, now_ts=now_ts, stream_stats=stream_stats_updated
    )
    source_intel_data = update_source_intelligence_db(source_metrics, approved_channels, prev_known_canonicals, now_ts=now_ts)

    # Also include valid unexpired cached streams from verified_pool.json so batch runs accumulate into full playlists
    cached_for_playlist: List[Dict[str, Any]] = []
    for norm_u, entry in verified_cache.items():
        if not isinstance(entry, dict):
            continue
        if entry.get("status") in ("ok", "APPROVED_CHANNEL") and int(entry.get("verified_until", 0) or 0) > now_ts:
            meta = entry.get("meta") if isinstance(entry.get("meta"), dict) else {}
            u_val = str(entry.get("url") or meta.get("url") or norm_u).strip()
            if u_val:
                cached_for_playlist.append({
                    "name": meta.get("name", "") or "Channel",
                    "group": meta.get("group", "English / Entertainment"),
                    "url": u_val,
                    "final_url": meta.get("final_url", u_val),
                    "source_url": meta.get("source_url", u_val),
                    "canonical_key": meta.get("canonical_key", ""),
                    "kind": meta.get("kind", "hls"),
                    "quality": meta.get("quality", "STD"),
                    "latency_ms": int(meta.get("latency_ms", 999999)),
                    "rank_score": float(meta.get("rank_score", 50.0)),
                    "referer": meta.get("referer", ""),
                    "user_agent": meta.get("user_agent", ""),
                    "status": "APPROVED_CHANNEL",
                })
    merged_export_seen: Set[str] = {normalize_url_key(str(c.get("url") or "")) for c in export_channels if c.get("url")}
    for c_item in cached_for_playlist:
        ck_u = normalize_url_key(str(c_item.get("url") or ""))
        if ck_u and ck_u not in merged_export_seen:
            merged_export_seen.add(ck_u)
            export_channels.append(c_item)

    new_master_text = drop_junk_entries(render_master_m3u(export_channels))
    should_accept, rollback_report = evaluate_smart_rollback_guard(prev_baseline_text, new_master_text)
    log(f"Smart Rollback Guard -> {rollback_report}")

    if should_accept:
        create_pre_update_snapshot(MASTER_PLAYLIST_M3U)
        final_playlist_text = sanitize_m3u_text(new_master_text)
        atomic_write_text(MASTER_PLAYLIST_M3U, final_playlist_text)
        atomic_write_text(LAST_GOOD_PLAYLIST_M3U, final_playlist_text)
    elif prev_baseline_text:
        log("Rollback Guard triggered: preserving previous good playlist while merging new verified channels.")
        active_set = {
            str(u).strip()
            for ch in approved_channels
            for u in (ch.get("url"), ch.get("final_url"))
            if u
        }
        final_playlist_text, merge_stats = merge_rollback_preserving_new(
            prev_baseline_text, export_channels, active_urls=active_set, validate_urls=True
        )
        log(f"Rollback merge stats -> {merge_stats}")
        final_playlist_text = drop_junk_entries(final_playlist_text)
        create_pre_update_snapshot(MASTER_PLAYLIST_M3U)
        atomic_write_text(MASTER_PLAYLIST_M3U, final_playlist_text)
    else:
        final_playlist_text = sanitize_m3u_text(new_master_text)
        atomic_write_text(MASTER_PLAYLIST_M3U, final_playlist_text)

    latency_lookup = {str(ch.get("url") or ""): int(ch.get("latency_ms", 999999)) for ch in export_channels if ch.get("url")}
    build_custom_priority_playlist(final_playlist_text, latency_lookup=latency_lookup, extra_entries=export_channels)

    extra_bd_ott_texts = []
    if DISCOVERED_IMPORTED_M3U.exists():
        try:
            extra_bd_ott_texts.append(DISCOVERED_IMPORTED_M3U.read_text(encoding="utf-8", errors="ignore"))
        except Exception as _exc:
            log(f"Ignored error: {type(_exc).__name__}: {_exc}")
    build_all_bd_ott_playlist(final_playlist_text, latency_lookup=latency_lookup, extra_m3u_texts=extra_bd_ott_texts)

    custom_playlist_text = CUSTOM_PLAYLIST_M3U.read_text(encoding="utf-8", errors="ignore") if CUSTOM_PLAYLIST_M3U.exists() else ""
    stream_metrics = build_detailed_stream_metrics(export_channels, pipeline_results, stream_stats_updated, now_ts=now_ts)
    dashboard_data = update_historical_performance_dashboard(
        export_channels, recovery_queue_data, source_intel_data, now_ts=now_ts, stream_metrics=stream_metrics
    )
    regression_report = run_automated_regression_tests(
        final_playlist_text, custom_playlist_text, recovery_summary,
        source_intel_data, dashboard_data, channel_intel_data, now_ts=now_ts
    )

    health_report = {
        "updated_at": now_ts, "updated_at_utc": format_utc_timestamp(now_ts),
        "stage_stats": stage_stats, "schedule_summary": sched_summary,
        "rollback_guard": rollback_report, "recovery_summary": recovery_summary,
        "stream_metrics": stream_metrics, "regression_passed": regression_report["all_passed"],
        "sources": source_metrics,
    }
    atomic_write_json(SOURCE_HEALTH_JSON, health_report)
    log(f"Post-processing finished in {time.monotonic() - post_t0:.1f}s.")

    log(f"Regression report -> passed={regression_report['passed_checks']}/{regression_report['total_checks']}, all_passed={regression_report['all_passed']}")
    if not regression_report["all_passed"]:
        log(f"HARD REGRESSION FAILURES: {regression_report['hard_failed_checks']}")
        return EXIT_REGRESSION_FAILED

    log(f"Auto-update finished successfully in {time.monotonic() - start_monotonic:.1f}s.")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(run_auto_update())
