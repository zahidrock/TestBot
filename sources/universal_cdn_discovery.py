# ENGINE: {"output": "playlists/cdn_discovery.m3u", "priority": 50, "timeout": 18, "group": "discovery", "data": ["data/cloudfront_stats.json"], "args": ["--workers", "8", "--max-checks", "300", "--prune-days", "30"]}
"""
Universal CDN IPTV Discovery v1.4.5 (Standalone / No config.ini)

Discovers publicly available playlist/manifest URLs and maintains a persistent
SQLite history. It does not bypass DRM, authentication, paywalls, signed-URL
expiry, geo restrictions, or access controls.

Fixes & upgrades in v1.4.5:
- Keeps all v1.4.4 features (backward-compatible Discovery.__init__, zero
  config.ini dependency, hop-by-hop redirect SSRF validation, canonical URL
  deduplication, atomic writes, WAL checkpointing, stale DB pruning).
- Upgrades rate-limit handling with bounded Retry-After / exponential backoff
  and per-provider consecutive-429 circuit breaker instead of aborting on the
  first 429 response.
- Fixes GitLab/Codeberg path encoding and guards against oversized responses.
- Keeps CLI flags (--workers, --max-checks, --prune-days, --no-prune,
  --no-verify, --no-deep-verify, --output-dir) and preserves
  playlists/source_discovery.m3u entries safely when merging.
"""

import argparse
import configparser
import ipaddress
import json
import logging
import os
import re
import shutil
import sqlite3
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, urljoin, urlparse

try:
    import requests
    import urllib3
except ImportError:
    print("Missing dependency. Install with: python -m pip install requests")
    raise SystemExit(2)


VERSION = "1.4.5"
MAX_REDIRECTS = 5
MAX_RESPONSE_BYTES = 2_000_000

# Built-in defaults (no config.ini required)
SETTINGS = {
    "output_dir": "data",
    "request_timeout": 15,
    "verify_ssl": True,
    "verify_streams": True,
    "deep_verify_child": True,
    "verify_workers": 8,
    "recheck_hours": 24,
    "max_checks_per_run": 300,
    "max_repositories_per_provider": 15,
    "max_files_per_repository": 25,
    "max_candidates_per_domain": 500,
    "max_search_pages": 2,
    "backup_count": 5,
    "prune_days": 30,
    "merge_into_imported": True,
    "enable_github": True,
    "enable_gitlab": True,
    "enable_codeberg": True,
    "public_index_urls": (),
}

CDNS = (
    "cloudfront.net", "akamaized.net", "akamaihd.net", "fastly.net",
    "cloudflarestream.com", "googlevideo.com", "b-cdn.net", "cdn77.org",
    "gcorelabs.com", "edgecastcdn.net", "llnwd.net", "azureedge.net",
)
URL_RE = re.compile(r"""(?i)(?:https?:)?//[^\s"'<>\\]+""")
MANIFEST_RE = re.compile(r"(?i)\.(?:m3u8?|mpd)(?:[?#].*)?$")
ATTR_RE = re.compile(r'([A-Z0-9_-]+)="([^"]*)"', re.I)

# Curated queries for public IPTV & CDN manifests (regional + genre + CDN)
QUERIES = (
    # Core public IPTV & CDN
    "iptv m3u playlist",
    "public tv m3u8 playlist",
    "live tv m3u8 github",
    "cloudfront m3u8 playlist",
    "akamaized m3u8 live tv",
    "hls live stream cloudfront",
    "m3u8 playlist akamaized",
    # Regional: Bangladesh & Kolkata
    "bangla iptv m3u8",
    "bengali live tv m3u8",
    "kolkata tv m3u8",
    # Genre: Sports, Movies & Entertainment
    "sports iptv m3u8",
    "live sports m3u8 playlist",
    "cricket football m3u8",
    "movies iptv m3u8",
    "entertainment live m3u8",
)

DB_COLUMNS = {
    "group_name": "TEXT DEFAULT 'General'",
    "country": "TEXT DEFAULT ''",
    "logo": "TEXT DEFAULT ''",
    "attempts": "INTEGER DEFAULT 0",
    "successes": "INTEGER DEFAULT 0",
    "failures": "INTEGER DEFAULT 0",
    "last_checked": "TEXT DEFAULT ''",
    "last_http_status": "INTEGER DEFAULT 0",
    "last_note": "TEXT DEFAULT ''",
    "norm_key": "TEXT DEFAULT ''",
}


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _is_tests_path(path):
    parts = {part.lower() for part in Path(path).parts}
    return "tests" in parts


def atomic_write(path, content, binary=False):
    """Write to a temporary file first, then atomically replace the target."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    mode = "wb" if binary else "w"
    kwargs = {} if binary else {"encoding": "utf-8", "newline": "\n"}
    try:
        with open(temp, mode, **kwargs) as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
    finally:
        if temp.exists():
            try:
                temp.unlink()
            except OSError:
                pass


def is_safe_public_host(host):
    """Reject localhost, .local, and private/loopback/reserved IP literals."""
    if not host:
        return False
    low = host.strip().lower().rstrip(".")
    if low in ("localhost", "ip6-localhost", "0.0.0.0") or low.endswith((".local", ".internal")):
        return False
    try:
        ip = ipaddress.ip_address(low)
        return not (
            ip.is_private
            or ip.is_loopback
            or ip.is_link_local
            or ip.is_multicast
            or ip.is_reserved
            or ip.is_unspecified
        )
    except ValueError:
        return True


def clean_url(raw, base=""):
    raw = str(raw).strip().strip("`'\"<>[](){};,")
    if raw.startswith("//"):
        raw = "https:" + raw
    if base:
        raw = urljoin(base, raw)
    try:
        parsed = urlparse(raw)
        host = (parsed.hostname or "").lower()
        if parsed.scheme not in ("http", "https") or not is_safe_public_host(host):
            return ""
        if any(x in host for x in ("doubleclick.net", "googlesyndication.com")):
            return ""
        return raw
    except (ValueError, TypeError):
        return ""


def normalize_url_key(url):
    """Normalize URL for reliable deduplication (lowercase host, https, no fragment)."""
    cleaned = clean_url(url)
    if not cleaned:
        return ""
    try:
        parsed = urlparse(cleaned)
        scheme = "https" if parsed.scheme.lower() == "http" else parsed.scheme.lower()
        host = (parsed.hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        port = parsed.port
        netloc = (
            f"{host}:{port}"
            if port and not ((scheme == "https" and port == 443) or (scheme == "http" and port == 80))
            else host
        )
        path = re.sub(r"/+", "/", parsed.path or "/").rstrip("/") or "/"
        query = parsed.query
        return f"{scheme}://{netloc}{path}" + (f"?{query}" if query else "")
    except (ValueError, TypeError):
        return cleaned.lower()


def cdn_name(url):
    host = (urlparse(url).hostname or "").lower()
    for suffix in CDNS:
        if host == suffix or host.endswith("." + suffix):
            return suffix
    return "other"


def is_candidate(url):
    low = url.lower()
    return bool(MANIFEST_RE.search(low)) or (
        cdn_name(url) != "other"
        and any(x in low for x in (".m3u8", ".mpd", "/hls/", "/live/", "/manifest"))
    )


def infer_group(name, url=""):
    value = f"{name} {url}".lower()
    rules = [
        ("Bangladesh", (
            "bangla", "bangladesh", "jamuna", "somoy", "ekattor",
            "channel i", "ntv", "atn", "gazi", "gtv", "maasranga", "bijoy",
            "deepto", "boishakhi", "desh tv", "nagorik", "dbc", "news 24", "channel 24",
        )),
        ("Sports", (
            "sport", "cricket", "football", "soccer", "tennis", "bein",
            "espn", "match", "odi", "ipl", "racing", "formula", "t sports", "tsports", "gtv",
        )),
        ("Kids", ("kids", "children", "cartoon", "nickelodeon", "disney junior", "pogo")),
        ("Movies", ("movie", "cinema", "film", "hbo", "cinemax", "star movies", "zee cinema")),
        ("Music", ("music", "mtv", "vh1", "9xm", "b4u music", "radio")),
        ("News", (
            "news", "cnn", "bbc", "dw", "wion", "euronews", "bloomberg",
            "cnbc", "al jazeera", "france 24",
        )),
        ("Documentary", (
            "documentary", "discovery", "animal planet", "nat geo",
            "national geographic", "history", "nature",
        )),
        ("Islamic", ("islam", "quran", "qur'an", "makkah", "madinah", "madina", "mecca")),
        ("Education", ("education", "educational", "learning", "university")),
    ]
    for group, terms in rules:
        if any(term in value for term in terms):
            return group
    return "General"


def parse_playlist(text, source):
    rows, name, group, logo, country, referer, user_agent = [], "", "", "", "", "", ""
    for raw in text.replace("\ufeff", "").splitlines():
        line = raw.strip()
        if line.upper().startswith("#EXTINF"):
            attrs = {k.upper(): v for k, v in ATTR_RE.findall(line)}
            group = attrs.get("GROUP-TITLE", "")
            logo = attrs.get("TVG-LOGO", "")
            country = attrs.get("TVC-COUNTRY", attrs.get("COUNTRY", ""))
            name = line.split(",", 1)[1].strip() if "," in line else attrs.get("TVG-NAME", "Unknown")
            referer = ""
            user_agent = ""
        elif line.upper().startswith("#EXTVLCOPT:"):
            option = line.split(":", 1)[1]
            key, sep, value = option.partition("=")
            if sep and key.strip().lower() in ("http-referrer", "http-referer", "http-origin"):
                referer = value.strip().strip('"').strip()
            elif sep and key.strip().lower() == "http-user-agent":
                user_agent = value.strip().strip('"').strip()
        elif line and not line.startswith("#"):
            url = clean_url(line, source)
            if url and is_candidate(url):
                channel = name or "Unknown channel"
                rows.append({
                    "name": channel,
                    "url": url,
                    "group": group if group and group.lower() != "uncategorized"
                             else infer_group(channel, url),
                    "country": country,
                    "logo": logo,
                    "referer": referer,
                    "user_agent": user_agent,
                    "cdn": cdn_name(url),
                    "source": source,
                })
            name = ""
            referer = ""
            user_agent = ""
    return rows


def extract_json_urls(text, source):
    """Extract candidate URLs from JSON-like API responses without calling APIs recursively."""
    found = []
    try:
        payload = json.loads(text)
    except (ValueError, TypeError):
        return found

    def walk(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if isinstance(item, str):
                    url = clean_url(item, source)
                    if url and is_candidate(url):
                        found.append((key, url))
                else:
                    walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(payload)
    return found


def extract_first_child_url(manifest_text, base_url):
    """Return the first non-comment child playlist or media segment URL from an HLS manifest."""
    for raw in manifest_text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        child = clean_url(line, base_url)
        if child:
            return child
    return ""


def _read_limited(response, max_bytes, deadline, partial_ok):
    """Buffer at most max_bytes of a streamed body, so endless live streams cannot hang."""
    def chunks():
        read1 = getattr(response.raw, "read1", None)
        if read1 is None:  # urllib3 < 2
            yield from response.iter_content(chunk_size=4096)
            return
        # read1 returns as soon as any data arrives, so a trickling server
        # cannot keep us away from the deadline check.
        try:
            while True:
                chunk = read1(4096, decode_content=True)
                if not chunk:
                    return
                yield chunk
        except (urllib3.exceptions.HTTPError, OSError) as exc:
            raise requests.ConnectionError(exc) from exc

    body = bytearray()
    try:
        for chunk in chunks():
            body.extend(chunk)
            if len(body) >= max_bytes:
                break
            if time.monotonic() >= deadline:
                if partial_ok:
                    break
                raise requests.Timeout("Response body exceeded total time limit.")
    except requests.RequestException:
        response.close()
        raise
    response._content = bytes(body[:max_bytes])
    response._content_consumed = True
    response.close()


def _fetch_safe_redirects(session, url, headers, timeout, verify_ssl, max_redirects=MAX_REDIRECTS,
                          max_bytes=None, partial_ok=False):
    """Fetch URL while validating every redirect target against the SSRF guard."""
    current_url = clean_url(url)
    if not current_url:
        raise ValueError("Blocked by URL safety guard.")

    visited = set()
    for _ in range(max_redirects + 1):
        if current_url in visited:
            raise requests.TooManyRedirects("Redirect loop detected.")
        visited.add(current_url)

        response = session.get(
            current_url,
            headers=headers,
            timeout=timeout,
            verify=verify_ssl,
            allow_redirects=False,
            stream=True,
        )
        if response.is_redirect or response.is_permanent_redirect:
            location = response.headers.get("Location", "")
            response.close()
            next_url = clean_url(location, current_url)
            if not next_url:
                raise ValueError("Redirected to unsafe or invalid URL.")
            current_url = next_url
            continue
        # One byte over the cap lets callers' size checks still reject oversized files.
        _read_limited(
            response,
            max_bytes or MAX_RESPONSE_BYTES + 1,
            time.monotonic() + max(30, timeout * 3),
            partial_ok,
        )
        return response

    raise requests.TooManyRedirects(f"Exceeded {max_redirects} redirects.")


def _compute_backoff_seconds(response, consecutive_hits, max_wait=20):
    """Compute bounded cooldown duration from Retry-After or exponential backoff."""
    retry_raw = (response.headers.get("Retry-After") or "").strip()
    if retry_raw.isdigit():
        return max(1, min(int(retry_raw), max_wait))
    return min(2 * (2 ** max(0, consecutive_hits - 1)), max_wait)


def _handle_rate_limit(provider, response, consecutive_hits, stop_threshold=3):
    """Handle HTTP 429/403/503 with bounded backoff and circuit-breaker decision."""
    wait_sec = _compute_backoff_seconds(response, consecutive_hits)
    should_stop = consecutive_hits >= stop_threshold
    if should_stop:
        logging.info(
            "%s rate limited (HTTP %s, streak=%d); cooling down %ds then stopping %s scan.",
            provider, response.status_code, consecutive_hits, wait_sec, provider,
        )
    else:
        logging.info(
            "%s rate limited (HTTP %s, streak=%d); cooling down %ds before next query.",
            provider, response.status_code, consecutive_hits, wait_sec,
        )
    time.sleep(wait_sec)
    return should_stop


def _extract_configparser_settings(cfg_parser):
    """Convert legacy ConfigParser Discovery options into a settings dict."""
    merged = {}
    if cfg_parser.has_section("Discovery"):
        sec = cfg_parser["Discovery"]
        output_dir = sec.get("output_dir", "").strip()
        if output_dir:
            merged["output_dir"] = output_dir
        if "verify_ssl" in sec:
            merged["verify_ssl"] = sec.getboolean("verify_ssl")
        if "max_checks_per_run" in sec:
            merged["max_checks_per_run"] = sec.getint("max_checks_per_run")
        if "recheck_hours" in sec:
            merged["recheck_hours"] = sec.getint("recheck_hours")
        if "verify_streams" in sec:
            merged["verify_streams"] = sec.getboolean("verify_streams")
        if "deep_verify_child" in sec:
            merged["deep_verify_child"] = sec.getboolean("deep_verify_child")
        if "verify_workers" in sec:
            merged["verify_workers"] = sec.getint("verify_workers")
        if "backup_count" in sec:
            merged["backup_count"] = sec.getint("backup_count")
        if "prune_days" in sec:
            merged["prune_days"] = sec.getint("prune_days")
        if "merge_into_imported" in sec:
            merged["merge_into_imported"] = sec.getboolean("merge_into_imported")
    return merged


class Discovery:
    def __init__(self, root, settings=None, no_verify=False):
        if isinstance(root, configparser.ConfigParser):
            cfg_parser = root
            root_arg = settings
            merged_settings = _extract_configparser_settings(cfg_parser)
            if isinstance(root_arg, configparser.ConfigParser):
                root_arg = Path.cwd()
            root = root_arg
            settings = merged_settings
        elif isinstance(settings, configparser.ConfigParser):
            settings = _extract_configparser_settings(settings)

        if root is None:
            raise ValueError("Discovery root must not be None.")

        root_path = Path(root).resolve()
        if _is_tests_path(root_path):
            raise ValueError("Discovery root must not point inside the tests directory.")
        self.root = root_path

        cfg = dict(SETTINGS)
        if isinstance(settings, dict):
            cfg.update(settings)
        self.settings = cfg

        out_rel = str(cfg["output_dir"]).strip() or "data"
        if _is_tests_path(out_rel):
            raise ValueError("Discovery output_dir must not point inside the tests directory.")
        self.out = (self.root / out_rel).resolve()
        if _is_tests_path(self.out):
            raise ValueError("Resolved output_dir must not point inside the tests directory.")
        self.out.mkdir(parents=True, exist_ok=True)

        self.timeout = max(1, int(cfg["request_timeout"]))
        self.ssl = bool(cfg["verify_ssl"])
        self.do_verify = bool(cfg["verify_streams"]) and not no_verify
        self.deep_verify = bool(cfg["deep_verify_child"])
        self.verify_workers = max(1, int(cfg["verify_workers"]))
        self.recheck_hours = max(1, int(cfg["recheck_hours"]))
        self.max_checks_per_run = max(0, int(cfg["max_checks_per_run"]))
        self.max_repos = max(1, int(cfg["max_repositories_per_provider"]))
        self.max_files = max(1, int(cfg["max_files_per_repository"]))
        self.max_per_domain = max(1, int(cfg["max_candidates_per_domain"]))
        self.max_pages = max(1, int(cfg["max_search_pages"]))
        self.backup_count = max(0, int(cfg["backup_count"]))
        self.prune_days = max(0, int(cfg.get("prune_days", 30)))

        self.s = requests.Session()
        self.s.headers.update({
            "User-Agent": f"UniversalCDNDiscovery/{VERSION}",
            "Accept": "*/*",
        })
        self.channels = {}
        self.sources = []
        self.stats = Counter()
        self.db_path = self.out / "cloudfront_learning.db"
        self.db = sqlite3.connect(str(self.db_path), timeout=30)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA busy_timeout=30000")
        self.init_db()

    def init_db(self):
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS discoveries(
                url TEXT PRIMARY KEY,
                name TEXT,
                cdn TEXT,
                source TEXT,
                status TEXT,
                first_seen TEXT,
                last_seen TEXT
            )
        """)
        existing = {row["name"] for row in self.db.execute("PRAGMA table_info(discoveries)")}
        for column, definition in DB_COLUMNS.items():
            if column not in existing:
                self.db.execute(f"ALTER TABLE discoveries ADD COLUMN {column} {definition}")
        self.db.execute("CREATE INDEX IF NOT EXISTS idx_discoveries_status ON discoveries(status)")
        self.db.execute("CREATE INDEX IF NOT EXISTS idx_discoveries_cdn ON discoveries(cdn)")
        self.db.execute("CREATE INDEX IF NOT EXISTS idx_discoveries_norm_key ON discoveries(norm_key)")
        self.db.commit()

    def prune_stale_history(self):
        """Remove long-dead failed entries to keep cloudfront_learning.db compact."""
        if self.prune_days <= 0:
            return 0
        cutoff = (datetime.now(timezone.utc) - timedelta(days=self.prune_days)).isoformat(timespec="seconds")
        with self.db:
            cur = self.db.execute(
                """
                DELETE FROM discoveries
                WHERE status IN ('failed', 'restricted')
                  AND successes = 0
                  AND failures >= 3
                  AND last_seen < ?
                """,
                (cutoff,),
            )
            deleted = cur.rowcount or 0
        if deleted > 0:
            logging.info("Pruned %d stale dead entries older than %d days from DB.", deleted, self.prune_days)
            try:
                self.db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                if deleted >= 500:
                    self.db.execute("VACUUM")
            except sqlite3.Error as exc:
                logging.debug("DB checkpoint/vacuum skipped: %s", exc)
        self.stats["pruned_stale_entries"] += deleted
        return deleted

    def get(self, url, **kwargs):
        allow_redirects = kwargs.pop("allow_redirects", True)
        if allow_redirects:
            headers = dict(self.s.headers)
            headers.update(kwargs.pop("headers", {}) or {})
            params = kwargs.pop("params", None)
            if params:
                prep = requests.Request("GET", url, headers=headers, params=params).prepare()
                target_url = prep.url
            else:
                target_url = url
            return _fetch_safe_redirects(
                self.s, target_url, headers, self.timeout, self.ssl
            )
        return self.s.get(
            url, timeout=self.timeout, verify=self.ssl,
            allow_redirects=False, **kwargs
        )

    def _add_candidate(self, row):
        norm = normalize_url_key(row.get("url", ""))
        if not norm:
            return
        if norm not in self.channels:
            row["norm_key"] = norm
            self.channels[norm] = row

    def add(self, text, source, base=""):
        rows = parse_playlist(text, base or source)
        if rows:
            for row in rows:
                self._add_candidate(row)
            return

        text = text.replace("\\/", "/").replace("&amp;", "&")
        json_items = extract_json_urls(text, base or source)
        for key, url in json_items:
            name = str(key or urlparse(url).path.rsplit("/", 1)[-1] or "Unknown")
            self._add_candidate({
                "name": name[:200], "url": url, "group": infer_group(name, url),
                "country": "", "logo": "", "cdn": cdn_name(url), "source": source,
            })

        for item in URL_RE.findall(text):
            url = clean_url(item, base)
            if url and is_candidate(url):
                name = urlparse(url).path.rsplit("/", 1)[-1] or "Unknown"
                self._add_candidate({
                    "name": name[:200], "url": url, "group": infer_group(name, url),
                    "country": "", "logo": "", "cdn": cdn_name(url), "source": source,
                })

    def indexes(self):
        for url in self.settings.get("public_index_urls", ()):
            url = str(url).strip()
            if not url or url.startswith("#"):
                continue
            try:
                response = self.get(url)
                try:
                    if response.ok and len(response.content) <= MAX_RESPONSE_BYTES:
                        self.add(response.text, url, url)
                        self.sources.append({
                            "provider": "configured_public_index",
                            "url": url, "http": response.status_code,
                        })
                    else:
                        self.stats["provider_errors"] += 1
                finally:
                    response.close()
            except (requests.RequestException, ValueError) as exc:
                self.stats["errors"] += 1
                logging.warning("Index failed %s: %s", url, exc)

    def github(self):
        if not self.settings.get("enable_github", True):
            return
        headers = {"Accept": "application/vnd.github+json"}
        token = os.getenv("GITHUB_TOKEN", "").strip()
        if token:
            headers["Authorization"] = "Bearer " + token

        rate_streak = 0
        for query in QUERIES:
            for page in range(1, self.max_pages + 1):
                try:
                    response = self.get(
                        "https://api.github.com/search/repositories",
                        params={
                            "q": query, "sort": "updated",
                            "per_page": min(self.max_repos, 30), "page": page,
                        },
                        headers=headers,
                    )
                    try:
                        status = response.status_code
                        if status in (403, 429, 503):
                            self.stats["rate_limited"] += 1
                            rate_streak += 1
                            if not token and status == 403:
                                self.stats["provider_rate_limited_stops"] += 1
                                return
                            if _handle_rate_limit("GitHub", response, rate_streak, stop_threshold=2):
                                self.stats["provider_rate_limited_stops"] += 1
                                return
                            break
                        if not response.ok:
                            self.stats["provider_errors"] += 1
                            logging.info("GitHub search HTTP %s for %s", status, query)
                            break
                        rate_streak = 0
                        repos = response.json().get("items", [])
                    finally:
                        response.close()

                    if not repos:
                        break
                    for repo in repos:
                        self.stats["repositories_seen"] += 1
                        full = repo.get("full_name", "")
                        branch = repo.get("default_branch") or "main"
                        try:
                            tree = self.get(
                                f"https://api.github.com/repos/{full}/git/trees/"
                                f"{quote(branch, safe='')}?recursive=1",
                                headers=headers,
                            )
                            try:
                                if tree.status_code in (403, 429, 503):
                                    self.stats["rate_limited"] += 1
                                    rate_streak += 1
                                    if _handle_rate_limit("GitHub", tree, rate_streak, stop_threshold=2):
                                        self.stats["provider_rate_limited_stops"] += 1
                                        return
                                    break
                                if not tree.ok:
                                    self.stats["provider_errors"] += 1
                                    continue
                                rate_streak = 0
                                paths = [
                                    item["path"] for item in tree.json().get("tree", [])
                                    if item.get("type") == "blob"
                                    and item.get("path", "").lower().endswith(
                                        (".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")
                                    )
                                ]
                            finally:
                                tree.close()

                            for path in paths[:self.max_files]:
                                raw = (
                                    f"https://raw.githubusercontent.com/{full}/{branch}/"
                                    f"{quote(path, safe='/')}"
                                )
                                try:
                                    file_response = self.get(raw)
                                    try:
                                        if file_response.ok and len(file_response.content) <= MAX_RESPONSE_BYTES:
                                            self.stats["files_checked"] += 1
                                            self.add(file_response.text, raw, raw)
                                    finally:
                                        file_response.close()
                                except (requests.RequestException, ValueError):
                                    self.stats["errors"] += 1
                            self.sources.append({
                                "provider": "github", "repository": full,
                                "url": repo.get("html_url", ""),
                            })
                        except (requests.RequestException, ValueError) as exc:
                            self.stats["errors"] += 1
                            logging.debug("GitHub repository failed %s: %s", full, exc)
                    if len(repos) < min(self.max_repos, 30):
                        break
                except (requests.RequestException, ValueError) as exc:
                    self.stats["errors"] += 1
                    logging.warning("GitHub error: %s", exc)
                    break

    def gitlab(self):
        if not self.settings.get("enable_gitlab", True):
            return
        token = os.getenv("GITLAB_TOKEN", "").strip()
        headers = {"PRIVATE-TOKEN": token} if token else {}
        rate_streak = 0
        for query in QUERIES[:5]:
            for page in range(1, self.max_pages + 1):
                try:
                    response = self.get(
                        "https://gitlab.com/api/v4/projects",
                        params={
                            "search": query, "simple": "true",
                            "per_page": min(self.max_repos, 20), "page": page,
                        },
                        headers=headers,
                    )
                    try:
                        status = response.status_code
                        if status in (403, 429, 503):
                            self.stats["rate_limited"] += 1
                            rate_streak += 1
                            if _handle_rate_limit("GitLab", response, rate_streak, stop_threshold=2):
                                self.stats["provider_rate_limited_stops"] += 1
                                return
                            break
                        if not response.ok:
                            self.stats["provider_errors"] += 1
                            break
                        rate_streak = 0
                        repos = response.json()
                    finally:
                        response.close()

                    if not repos:
                        break
                    for repo in repos:
                        self.stats["repositories_seen"] += 1
                        pid, branch = repo.get("id"), repo.get("default_branch") or "main"
                        try:
                            tree = self.get(
                                f"https://gitlab.com/api/v4/projects/{pid}/repository/tree",
                                params={"ref": branch, "recursive": "true", "per_page": 100, "page": 1},
                                headers=headers,
                            )
                            try:
                                if tree.status_code in (403, 429, 503):
                                    self.stats["rate_limited"] += 1
                                    rate_streak += 1
                                    if _handle_rate_limit("GitLab", tree, rate_streak, stop_threshold=2):
                                        self.stats["provider_rate_limited_stops"] += 1
                                        return
                                    break
                                if not tree.ok:
                                    self.stats["provider_errors"] += 1
                                    continue
                                rate_streak = 0
                                paths = [
                                    item["path"] for item in tree.json()
                                    if item.get("type") == "blob"
                                    and item.get("path", "").lower().endswith(
                                        (".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")
                                    )
                                ]
                            finally:
                                tree.close()

                            for path in paths[:self.max_files]:
                                raw = (
                                    f"https://gitlab.com/api/v4/projects/{pid}/repository/files/"
                                    f"{quote(path, safe='')}/raw"
                                )
                                try:
                                    file_response = self.get(raw, params={"ref": branch}, headers=headers)
                                    try:
                                        if file_response.ok and len(file_response.content) <= MAX_RESPONSE_BYTES:
                                            self.stats["files_checked"] += 1
                                            self.add(file_response.text, raw, repo.get("web_url", ""))
                                    finally:
                                        file_response.close()
                                except (requests.RequestException, ValueError):
                                    self.stats["errors"] += 1
                            self.sources.append({
                                "provider": "gitlab",
                                "repository": repo.get("path_with_namespace"),
                                "url": repo.get("web_url", ""),
                            })
                        except (requests.RequestException, ValueError) as exc:
                            self.stats["errors"] += 1
                            logging.debug("GitLab repository failed: %s", exc)
                    if len(repos) < min(self.max_repos, 20):
                        break
                except (requests.RequestException, ValueError) as exc:
                    self.stats["errors"] += 1
                    logging.warning("GitLab error: %s", exc)
                    break

    def codeberg(self):
        if not self.settings.get("enable_codeberg", True):
            return
        rate_streak = 0
        for query in QUERIES[:5]:
            for page in range(1, self.max_pages + 1):
                try:
                    response = self.get(
                        "https://codeberg.org/api/v1/repos/search",
                        params={"q": query, "limit": self.max_repos, "page": page},
                    )
                    try:
                        status = response.status_code
                        if status in (403, 429, 503):
                            self.stats["rate_limited"] += 1
                            rate_streak += 1
                            if _handle_rate_limit("Codeberg", response, rate_streak, stop_threshold=2):
                                self.stats["provider_rate_limited_stops"] += 1
                                return
                            break
                        if not response.ok:
                            self.stats["provider_errors"] += 1
                            break
                        rate_streak = 0
                        repos = response.json().get("data", [])
                    finally:
                        response.close()

                    if not repos:
                        break
                    for repo in repos[:self.max_repos]:
                        full = repo.get("full_name", "")
                        branch = repo.get("default_branch") or "main"
                        try:
                            tree = self.get(
                                f"https://codeberg.org/api/v1/repos/{full}/git/trees/{quote(branch, safe='')}",
                                params={"recursive": "true"},
                            )
                            try:
                                if tree.status_code in (403, 429, 503):
                                    self.stats["rate_limited"] += 1
                                    rate_streak += 1
                                    if _handle_rate_limit("Codeberg", tree, rate_streak, stop_threshold=2):
                                        self.stats["provider_rate_limited_stops"] += 1
                                        return
                                    break
                                if not tree.ok:
                                    self.stats["provider_errors"] += 1
                                    continue
                                rate_streak = 0
                                paths = [
                                    item["path"] for item in tree.json().get("tree", [])
                                    if item.get("type") == "blob"
                                    and item.get("path", "").lower().endswith(
                                        (".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")
                                    )
                                ]
                            finally:
                                tree.close()

                            for path in paths[:self.max_files]:
                                raw = (
                                    f"https://codeberg.org/{full}/raw/branch/{branch}/"
                                    f"{quote(path, safe='/')}"
                                )
                                try:
                                    file_response = self.get(raw)
                                    try:
                                        if file_response.ok and len(file_response.content) <= MAX_RESPONSE_BYTES:
                                            self.stats["files_checked"] += 1
                                            self.add(file_response.text, raw, raw)
                                    finally:
                                        file_response.close()
                                except (requests.RequestException, ValueError):
                                    self.stats["errors"] += 1
                            self.sources.append({
                                "provider": "codeberg", "repository": full,
                                "url": repo.get("html_url", ""),
                            })
                            self.stats["repositories_seen"] += 1
                        except (requests.RequestException, ValueError) as exc:
                            self.stats["errors"] += 1
                            logging.debug("Codeberg repository failed: %s", exc)
                    if len(repos) < self.max_repos:
                        break
                except (requests.RequestException, ValueError) as exc:
                    self.stats["errors"] += 1
                    logging.warning("Codeberg error: %s", exc)
                    break

    @staticmethod
    def parse_time(value):
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            return None

    def due_for_check(self, db_row):
        if not self.do_verify:
            return False
        last_value = db_row.get("last_checked") or ""
        if not last_value and db_row.get("source") == "existing_playlist_import":
            last_value = db_row.get("first_seen") or ""
        last = self.parse_time(last_value)
        if last is None:
            return True

        failures = int(db_row.get("failures") or 0)
        successes = int(db_row.get("successes") or 0)
        base_hours = max(1, self.recheck_hours)
        if failures >= 5 and successes == 0:
            required_hours = min(base_hours * 7, 168)
        elif failures >= 3:
            required_hours = min(base_hours * 3, 72)
        else:
            required_hours = base_hours

        age = (datetime.now(timezone.utc) - last.astimezone(timezone.utc)).total_seconds()
        return age >= required_hours * 3600

    def _verify_worker(self, row):
        """Two-stage verification executed inside a worker thread with SSRF-safe redirects."""
        result = row.copy()
        result.update({
            "checked_at": now(),
            "http_status": 0,
            "status": "not_checked",
            "note": "",
            "_did_check": False,
        })
        if not self.do_verify:
            return result

        url = result.get("url", "")
        if not clean_url(url):
            result.update(status="failed", note="Blocked by URL safety guard.", _did_check=True)
            return result

        headers = {"User-Agent": f"UniversalCDNDiscovery/{VERSION}", "Range": "bytes=0-65535"}
        if result.get("user_agent"):
            headers["User-Agent"] = result["user_agent"]
        if result.get("referer"):
            headers["Referer"] = result["referer"]

        try:
            with requests.Session() as probe_session:
                response = _fetch_safe_redirects(
                    probe_session, url, headers, self.timeout, self.ssl,
                    max_bytes=65536, partial_ok=True,
                )
                with response:
                    final_host = (urlparse(response.url).hostname or "").lower()
                    if not is_safe_public_host(final_host):
                        result.update(
                            http_status=response.status_code,
                            status="failed",
                            note="Redirected to unsafe host; blocked.",
                        )
                    elif response.status_code in (401, 403):
                        result.update(
                            http_status=response.status_code,
                            status="restricted",
                            note="Access denied; no bypass attempted.",
                        )
                    elif not response.ok:
                        result.update(
                            http_status=response.status_code,
                            status="failed",
                            note=f"HTTP {response.status_code}",
                        )
                    else:
                        body = response.content[:65536]
                        content_type = response.headers.get("Content-Type", "").lower()
                        result["http_status"] = response.status_code

                        if b"#EXTM3U" in body or "mpegurl" in content_type:
                            if self.deep_verify:
                                text = body.decode("utf-8", errors="ignore")
                                child_url = extract_first_child_url(text, response.url)
                                if child_url:
                                    try:
                                        child_resp = _fetch_safe_redirects(
                                            probe_session,
                                            child_url,
                                            {
                                                "User-Agent": headers["User-Agent"],
                                                "Range": "bytes=0-16383",
                                            },
                                            min(self.timeout, 10),
                                            self.ssl,
                                            max_bytes=16384,
                                            partial_ok=True,
                                        )
                                        with child_resp:
                                            if child_resp.ok:
                                                result.update(
                                                    status="verified_manifest",
                                                    note="HLS manifest + child probe OK.",
                                                )
                                            elif child_resp.status_code in (401, 403):
                                                result.update(
                                                    status="restricted",
                                                    note=f"Manifest OK, child restricted (HTTP {child_resp.status_code}).",
                                                )
                                            else:
                                                result.update(
                                                    status="unconfirmed",
                                                    note=f"Manifest OK, child HTTP {child_resp.status_code}.",
                                                )
                                    except (requests.RequestException, ValueError) as exc:
                                        result.update(
                                            status="unconfirmed",
                                            note=f"Manifest OK, child probe failed: {str(exc)[:100]}",
                                        )
                                else:
                                    result.update(
                                        status="verified_manifest",
                                        note="HLS manifest detected; no child URL found.",
                                    )
                            else:
                                result.update(
                                    status="verified_manifest",
                                    note="HLS manifest detected; playback not guaranteed.",
                                )
                        elif ".mpd" in url.lower() and (b"<MPD" in body or "dash+xml" in content_type):
                            result.update(
                                status="verified_manifest",
                                note="DASH manifest detected; playback not guaranteed.",
                            )
                        else:
                            result.update(
                                status="unconfirmed",
                                note="Response received; manifest signature not detected.",
                            )
        except (requests.RequestException, ValueError) as exc:
            result.update(status="failed", note=str(exc)[:180])

        result["_did_check"] = True
        return result

    def seed_existing_playlist(self):
        """Import existing M3U entries into SQLite without probing thousands at once."""
        playlist = self.root / "playlists" / "source_discovery.m3u"
        if not playlist.exists():
            return 0

        stamp = now()
        added = 0
        name, group, logo, country = "", "", "", ""
        with playlist.open("r", encoding="utf-8", errors="ignore") as handle, self.db:
            for raw in handle:
                line = raw.strip()
                if not line:
                    continue
                if line.upper().startswith("#EXTINF"):
                    attrs = {key.upper(): value for key, value in ATTR_RE.findall(line)}
                    group = attrs.get("GROUP-TITLE", "")
                    logo = attrs.get("TVG-LOGO", "")
                    country = attrs.get("TVC-COUNTRY", attrs.get("COUNTRY", ""))
                    name = line.split(",", 1)[1].strip() if "," in line else attrs.get("TVG-NAME", "Unknown")
                    continue
                if line.startswith("#"):
                    continue

                url = clean_url(line)
                if not url:
                    name = ""
                    continue

                norm = normalize_url_key(url)
                channel_name = name or (urlparse(url).path.rsplit("/", 1)[-1] or "Unknown")
                channel_group = (
                    group if group and group.lower() != "uncategorized"
                    else infer_group(channel_name, url)
                )
                cursor = self.db.execute("""
                    INSERT OR IGNORE INTO discoveries
                    (url,name,cdn,source,status,first_seen,last_seen,group_name,country,logo,
                     attempts,successes,failures,last_checked,last_http_status,last_note,norm_key)
                    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """, (
                    url, channel_name[:200], cdn_name(url), "existing_playlist_import",
                    "not_checked", stamp, stamp, channel_group, country, logo,
                    0, 0, 0, "", 0, "Imported from existing playlist; pending scheduled verification.",
                    norm,
                ))
                added += cursor.rowcount
                name = ""

        if added:
            logging.info("Seeded %d existing playlist URLs into learning database.", added)
        self.stats["existing_playlist_seeded"] += added
        return added

    def load_history(self):
        """Load DB rows deduplicated by canonical normalized URL key."""
        history = {}
        for record in self.db.execute("SELECT * FROM discoveries"):
            data = dict(record)
            norm = data.get("norm_key") or normalize_url_key(data["url"])
            if not norm:
                norm = data["url"]
            data["norm_key"] = norm
            if norm not in history:
                history[norm] = data
            else:
                prev = history[norm]
                if (int(data.get("successes") or 0), data.get("last_checked") or "") > (
                    int(prev.get("successes") or 0), prev.get("last_checked") or ""
                ):
                    history[norm] = data
        return history

    def save_database_row(self, row, previous=None):
        stamp = now()
        if previous:
            first_seen = previous.get("first_seen") or stamp
            attempts = int(previous.get("attempts") or 0)
            successes = int(previous.get("successes") or 0)
            failures = int(previous.get("failures") or 0)
        else:
            first_seen = stamp
            attempts = successes = failures = 0

        checked = bool(row.get("_did_check"))
        if checked:
            attempts += 1
            if row["status"] == "verified_manifest":
                successes += 1
            else:
                failures += 1
        last_checked = row.get("checked_at") if checked else (
            previous.get("last_checked", "") if previous else ""
        )
        http_status = row.get("http_status", 0) if checked else (
            previous.get("last_http_status", 0) if previous else 0
        )
        note = row.get("note", "") if checked else (
            previous.get("last_note", "") if previous else ""
        )
        norm = row.get("norm_key") or normalize_url_key(row["url"])

        self.db.execute("""
            INSERT INTO discoveries
            (url,name,cdn,source,status,first_seen,last_seen,group_name,country,logo,
             attempts,successes,failures,last_checked,last_http_status,last_note,norm_key)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(url) DO UPDATE SET
                name=excluded.name,
                cdn=excluded.cdn,
                source=excluded.source,
                status=excluded.status,
                last_seen=excluded.last_seen,
                group_name=excluded.group_name,
                country=excluded.country,
                logo=excluded.logo,
                attempts=excluded.attempts,
                successes=excluded.successes,
                failures=excluded.failures,
                last_checked=excluded.last_checked,
                last_http_status=excluded.last_http_status,
                last_note=excluded.last_note,
                norm_key=excluded.norm_key
        """, (
            row["url"], row.get("name", "Unknown"), row.get("cdn", "other"),
            row.get("source", ""), row.get("status", "not_checked"),
            first_seen, stamp, row.get("group", "General"), row.get("country", ""),
            row.get("logo", ""), attempts, successes, failures, last_checked,
            http_status, note, norm,
        ))

    def backup_outputs(self):
        """Create consistent backups before replacing generated output files."""
        if self.backup_count <= 0:
            return
        backup_dir = self.out / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

        filenames = (
            "cloudfront_channels.json", "cloudfront_working.json",
            "cloudfront_channels.m3u", "cloudfront_stats.json",
            "cloudfront_domains.json", "cloudfront_failed.json",
        )
        for filename in filenames:
            source = self.out / filename
            if source.exists() and source.stat().st_size:
                target = backup_dir / f"{source.stem}_{stamp}{source.suffix}"
                shutil.copy2(source, target)

        imported = self.root / "playlists" / "source_discovery.m3u"
        if imported.exists() and imported.stat().st_size:
            target = backup_dir / f"discovered_imported_{stamp}.m3u"
            shutil.copy2(imported, target)

        if self.db_path.exists():
            self.db.commit()
            db_backup = backup_dir / f"cloudfront_learning_{stamp}.db"
            target_db = sqlite3.connect(str(db_backup))
            try:
                self.db.backup(target_db)
            finally:
                target_db.close()

        all_prefixes = (
            "cloudfront_channels", "cloudfront_working", "cloudfront_stats",
            "cloudfront_domains", "cloudfront_failed", "discovered_imported",
            "cloudfront_learning",
        )
        for prefix in all_prefixes:
            matching = sorted(
                (
                    item for item in backup_dir.iterdir()
                    if item.is_file() and item.name.startswith(prefix + "_")
                ),
                key=lambda item: item.stat().st_mtime,
                reverse=True,
            )
            for old in matching[self.backup_count:]:
                try:
                    old.unlink()
                except OSError:
                    logging.warning("Could not remove old backup: %s", old)

    def save(self):
        history = self.load_history()
        current_keys = set(self.channels)
        rows_by_key = {}

        for norm, old in history.items():
            row = {
                "name": old.get("name") or "Unknown",
                "url": old["url"],
                "norm_key": norm,
                "group": old.get("group_name") or infer_group(old.get("name", ""), old["url"]),
                "country": old.get("country") or "",
                "logo": old.get("logo") or "",
                "cdn": old.get("cdn") or cdn_name(old["url"]),
                "source": old.get("source") or "database_history",
            }
            if norm in current_keys:
                fresh = self.channels[norm]
                for key in ("name", "group", "country", "logo", "cdn", "source"):
                    if fresh.get(key):
                        row[key] = fresh[key]
            rows_by_key[norm] = row

        for norm, row in self.channels.items():
            rows_by_key.setdefault(norm, row.copy())

        export_items, per_domain = {}, Counter()
        ordered_keys = sorted(
            rows_by_key.keys(),
            key=lambda k: (k not in current_keys, k),
        )
        for norm in ordered_keys:
            row = rows_by_key[norm]
            host = (urlparse(row["url"]).hostname or "unknown").lower()
            if per_domain[host] >= self.max_per_domain:
                self.stats["domain_cap_skipped"] += 1
                continue
            per_domain[host] += 1
            export_items[norm] = row

        to_verify = []
        final_rows = {}
        checks_budget = self.max_checks_per_run if self.do_verify else 0

        for norm in ordered_keys:
            row = rows_by_key[norm]
            previous = history.get(norm)
            is_new = previous is None
            rediscovered = norm in current_keys
            if rediscovered:
                self.stats["rediscovered"] += 1

            due = is_new or self.due_for_check(previous or {})
            if self.do_verify and due and len(to_verify) < checks_budget:
                to_verify.append((norm, row, previous))
            elif self.do_verify and due:
                deferred = row.copy()
                deferred.update({
                    "status": (previous or {}).get("status") or "not_checked",
                    "checked_at": (previous or {}).get("last_checked") or "",
                    "http_status": (previous or {}).get("last_http_status") or 0,
                    "note": "Verification deferred by max_checks_per_run.",
                    "_did_check": False,
                })
                self.stats["verification_deferred"] += 1
                final_rows[norm] = (deferred, previous)
            elif previous:
                retained = row.copy()
                retained.update({
                    "status": previous.get("status") or "not_checked",
                    "checked_at": previous.get("last_checked") or "",
                    "http_status": previous.get("last_http_status") or 0,
                    "note": previous.get("last_note") or "Retained from discovery history.",
                    "_did_check": False,
                })
                self.stats["retained_without_recheck"] += 1
                final_rows[norm] = (retained, previous)
            else:
                disabled = row.copy()
                disabled.update({
                    "status": "not_checked", "checked_at": "",
                    "http_status": 0, "note": "Verification disabled.",
                    "_did_check": False,
                })
                final_rows[norm] = (disabled, previous)

        checks_done = 0
        if to_verify:
            logging.info(
                "Verifying %d candidates with %d worker(s) (deep_verify=%s)...",
                len(to_verify), self.verify_workers, self.deep_verify,
            )
            with ThreadPoolExecutor(max_workers=self.verify_workers) as pool:
                future_map = {
                    pool.submit(self._verify_worker, row): (norm, previous)
                    for norm, row, previous in to_verify
                }
                for future in as_completed(future_map):
                    norm, previous = future_map[future]
                    try:
                        checked_row = future.result()
                    except Exception as exc:
                        checked_row = rows_by_key[norm].copy()
                        checked_row.update({
                            "checked_at": now(),
                            "http_status": 0,
                            "status": "failed",
                            "note": str(exc)[:180],
                            "_did_check": True,
                        })
                    checks_done += 1
                    self.stats[checked_row["status"]] += 1
                    final_rows[norm] = (checked_row, previous)

        self.backup_outputs()
        export_rows = []
        with self.db:
            for norm in ordered_keys:
                checked_row, previous = final_rows[norm]
                self.save_database_row(checked_row, previous)
                checked_row.pop("_did_check", None)
                if norm in export_items:
                    export_rows.append(checked_row)
        self.db.commit()

        # Optional stale DB cleanup to prevent unbounded growth in CI artifacts
        self.prune_stale_history()

        export_rows.sort(key=lambda item: (
            item.get("status") != "verified_manifest",
            item.get("group", "General"),
            item.get("name", "").lower(),
        ))

        def dump(filename, data):
            content = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
            atomic_write(self.out / filename, content)

        dump("cloudfront_channels.json", export_rows)
        dump("cloudfront_sources.json", self.sources)
        dump("cloudfront_working.json", [
            item for item in export_rows if item["status"] == "verified_manifest"
        ])
        dump("cloudfront_failed.json", [
            item for item in export_rows
            if item["status"] in ("failed", "restricted", "unconfirmed")
        ])

        domains = {}
        db_rows = self.db.execute("SELECT url,cdn,status,attempts,successes FROM discoveries")
        for db_row in db_rows:
            host = urlparse(db_row["url"]).hostname or "unknown"
            item = domains.setdefault(host, {
                "cdn": db_row["cdn"], "total": 0, "verified_manifest": 0,
                "failed": 0, "attempts": 0, "successes": 0,
            })
            item["total"] += 1
            item["verified_manifest"] += int(db_row["status"] == "verified_manifest")
            item["failed"] += int(db_row["status"] in ("failed", "restricted", "unconfirmed"))
            item["attempts"] += int(db_row["attempts"] or 0)
            item["successes"] += int(db_row["successes"] or 0)
        dump("cloudfront_domains.json", domains)

        playlist = ["#EXTM3U"]
        for row in export_rows:
            if row["status"] == "verified_manifest":
                name = str(row.get("name", "Unknown")).replace("\r", " ").replace("\n", " ")
                group = str(row.get("group", "General")).replace('"', "'")
                logo = str(row.get("logo", "")).replace('"', "'")
                playlist.extend([
                    f'#EXTINF:-1 tvg-logo="{logo}" group-title="{group}",{name}',
                    row["url"],
                ])
        atomic_write(self.root / "playlists" / "cdn_discovery.m3u", "\n".join(playlist) + "\n")

        db_total = self.db.execute("SELECT COUNT(*) FROM discoveries").fetchone()[0]
        db_status_counts = {
            row["status"] or "not_checked": row["count"]
            for row in self.db.execute(
                "SELECT status, COUNT(*) AS count FROM discoveries GROUP BY status"
            )
        }
        db_category_counts = {
            row["group_name"] or "General": row["count"]
            for row in self.db.execute(
                "SELECT group_name, COUNT(*) AS count FROM discoveries GROUP BY group_name"
            )
        }
        exported_status_counts = dict(Counter(item["status"] for item in export_rows))
        dump("cloudfront_stats.json", {
            "version": VERSION,
            "updated_at": now(),
            "new_candidates_this_run": len(current_keys - set(history)),
            "rediscovered_this_run": len(current_keys & set(history)),
            "total_unique_candidates_in_database": db_total,
            "exported_candidates": len(export_rows),
            "domain_cap_skipped_from_export": len(rows_by_key) - len(export_items),
            "unique_domains_in_database": len(domains),
            "status_counts": db_status_counts,
            "category_counts": db_category_counts,
            "exported_status_counts": exported_status_counts,
            "database": str(self.db_path),
            "max_checks_per_run": self.max_checks_per_run,
            "verify_workers": self.verify_workers,
            "deep_verify_child": self.deep_verify,
            "prune_days": self.prune_days,
            "verification_checks_this_run": checks_done,
            **dict(self.stats),
        })

    def run(self):
        logging.info(
            "Universal CDN Discovery v%s (standalone) | SSL verify=%s | stream verify=%s | deep=%s | workers=%d | queries=%d",
            VERSION, self.ssl, self.do_verify, self.deep_verify, self.verify_workers, len(QUERIES),
        )
        try:
            self.indexes()
            self.github()
            self.gitlab()
            self.codeberg()
            self.save()
            logging.info(
                "New candidates=%d | total history=%d | verified this run=%d | DB=%s",
                len(self.channels),
                self.db.execute("SELECT COUNT(*) FROM discoveries").fetchone()[0],
                self.stats["verified_manifest"],
                self.db_path.resolve(),
            )
        finally:
            self.db.close()
            self.s.close()


def main():
    parser = argparse.ArgumentParser(
        description="Discover public CDN IPTV manifests and retain discovery history (no config.ini needed)."
    )
    parser.add_argument("--no-verify", action="store_true",
                        help="Skip stream verification checks.")
    parser.add_argument("--no-deep-verify", action="store_true",
                        help="Skip probing the first child variant/segment URL.")
    parser.add_argument("--workers", type=int, default=SETTINGS["verify_workers"],
                        help="Number of concurrent verification workers (default: 8).")
    parser.add_argument("--max-checks", type=int, default=SETTINGS["max_checks_per_run"],
                        help="Maximum verification checks per run (default: 300).")
    parser.add_argument("--prune-days", type=int, default=SETTINGS["prune_days"],
                        help="Remove stale failed entries older than N days (default: 30, 0 to disable).")
    parser.add_argument("--no-prune", action="store_true",
                        help="Disable stale dead-entry DB pruning.")
    parser.add_argument("--output-dir", default=SETTINGS["output_dir"],
                        help="Output directory (default: data).")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
    )

    runtime_settings = dict(SETTINGS)
    runtime_settings["deep_verify_child"] = not args.no_deep_verify
    runtime_settings["verify_workers"] = max(1, args.workers)
    runtime_settings["max_checks_per_run"] = max(0, args.max_checks)
    runtime_settings["prune_days"] = 0 if args.no_prune else max(0, args.prune_days)
    runtime_settings["output_dir"] = args.output_dir

    try:
        Discovery(Path.cwd(), settings=runtime_settings, no_verify=args.no_verify).run()
    except KeyboardInterrupt:
        logging.warning("Interrupted by user.")
        raise SystemExit(130)
    except Exception:
        logging.exception("Discovery failed.")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
