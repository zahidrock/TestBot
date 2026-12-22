#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Universal CDN IPTV Discovery v1.3

Discovers publicly available playlist/manifest URLs and maintains a persistent
SQLite history. It does not bypass DRM, authentication, paywalls, signed-URL
expiry, geo restrictions, or access controls.

Important:
- "verified_manifest" means a manifest signature was detected, not that playback
  is guaranteed.
- Previous discoveries are retained in SQLite and exported on later runs.
- Existing SSL behavior is preserved: verify_ssl defaults to False.
"""

import argparse
import configparser
import json
import logging
import os
import re
import shutil
import sqlite3
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, urljoin, urlparse

try:
    import requests
except ImportError:
    print("Missing dependency. Install with: python -m pip install requests")
    raise SystemExit(2)


VERSION = "1.3.2"
CDNS = (
    "cloudfront.net", "akamaized.net", "akamaihd.net", "fastly.net",
    "cloudflarestream.com", "googlevideo.com", "b-cdn.net", "cdn77.org",
    "gcorelabs.com", "edgecastcdn.net", "llnwd.net", "azureedge.net",
)
URL_RE = re.compile(r"""(?i)(?:https?:)?//[^\s"'<>\\]+""")
MANIFEST_RE = re.compile(r"(?i)\.(?:m3u8?|mpd)(?:[?#].*)?$")
ATTR_RE = re.compile(r'([A-Z0-9_-]+)="([^"]*)"', re.I)
QUERIES = (
    "iptv m3u playlist", "public tv m3u8 playlist", "live tv m3u8 github",
    "cloudfront m3u8 playlist", "cloudfront iptv playlist",
    "akamaized m3u8 live tv", "fastly m3u8 live stream", "b-cdn m3u8 tv",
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
}


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def atomic_write(path, content, binary=False):
    """Write to a temporary file first, then atomically replace the target."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    mode = "wb" if binary else "w"
    kwargs = {} if binary else {"encoding": "utf-8", "newline": "\n"}
    with open(temp, mode, **kwargs) as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temp, path)


def clean_url(raw, base=""):
    raw = str(raw).strip().strip("`'\"<>[](){};,")
    if raw.startswith("//"):
        raw = "https:" + raw
    if base:
        raw = urljoin(base, raw)
    try:
        parsed = urlparse(raw)
        host = (parsed.hostname or "").lower()
        if parsed.scheme not in ("http", "https") or not host:
            return ""
        if host in ("localhost", "127.0.0.1", "0.0.0.0") or host.endswith(".local"):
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
        netloc = f"{host}:{port}" if port and not (
            (scheme == "https" and port == 443) or (scheme == "http" and port == 80)
        ) else host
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
        ("Bangladesh", ("bangla", "bangladesh", "jamuna", "somoy", "ekattor",
                        "channel i", "ntv", "atn", "gazi", "gtv", "maasranga", "bijoy", "deepto", "boishakhi", "desh tv", "nagorik", "dbc", "news 24", "channel 24")),
        ("Sports", ("sport", "cricket", "football", "soccer", "tennis", "bein",
                    "espn", "match", "odi", "ipl", "racing", "formula", "t sports", "tsports", "gtv")),
        ("Kids", ("kids", "children", "cartoon", "nickelodeon", "disney junior", "pogo")),
        ("Movies", ("movie", "cinema", "film", "hbo", "cinemax", "star movies", "zee cinema")),
        ("Music", ("music", "mtv", "vh1", "9xm", "b4u music", "radio")),
        ("News", ("news", "cnn", "bbc", "dw", "wion", "euronews", "bloomberg",
                  "cnbc", "al jazeera", "france 24")),
        ("Documentary", ("documentary", "discovery", "animal planet", "nat geo",
                         "national geographic", "history", "nature")),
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


class Discovery:
    def __init__(self, cfg, root, no_verify=False):
        self.cfg, self.root = cfg, Path(root)
        self.out = self.root / cfg.get("discovery", "output_dir",
                                       fallback="cloudfront_discovery")
        self.out.mkdir(parents=True, exist_ok=True)
        self.timeout = cfg.getint("discovery", "request_timeout", fallback=15)
        # Preserve the previous behavior unless config.ini explicitly enables SSL verification.
        self.ssl = cfg.getboolean("discovery", "verify_ssl", fallback=False)
        self.do_verify = cfg.getboolean("discovery", "verify_streams", fallback=True) and not no_verify
        self.recheck_hours = cfg.getint("discovery", "recheck_hours", fallback=24)
        self.max_checks_per_run = cfg.getint("discovery", "max_checks_per_run", fallback=300)
        self.max_repos = cfg.getint("discovery", "max_repositories_per_provider", fallback=15)
        self.max_files = cfg.getint("discovery", "max_files_per_repository", fallback=25)
        self.max_per_domain = cfg.getint("discovery", "max_candidates_per_domain", fallback=500)
        self.max_pages = cfg.getint("discovery", "max_search_pages", fallback=2)
        self.backup_count = cfg.getint("discovery", "backup_count", fallback=5)
        self.s = requests.Session()
        self.s.headers.update({
            "User-Agent": f"UniversalCDNDiscovery/{VERSION}",
            "Accept": "*/*",
        })
        self.channels = {}
        self.sources = []
        self.stats = Counter()
        self.db_path = self.out / "cloudfront_learning.db"
        self.db = sqlite3.connect(self.db_path, timeout=30)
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
        self.db.commit()

    def get(self, url, **kwargs):
        return self.s.get(
            url, timeout=self.timeout, verify=self.ssl,
            allow_redirects=True, **kwargs
        )

    def add(self, text, source, base=""):
        rows = parse_playlist(text, base or source)
        if rows:
            for row in rows:
                self.channels.setdefault(row["url"], row)
            return

        text = text.replace("\\\\/", "/").replace("&amp;", "&")
        json_items = extract_json_urls(text, base or source)
        for key, url in json_items:
            name = str(key or urlparse(url).path.rsplit("/", 1)[-1] or "Unknown")
            self.channels.setdefault(url, {
                "name": name[:200], "url": url, "group": infer_group(name, url),
                "country": "", "logo": "", "cdn": cdn_name(url), "source": source,
            })

        for item in URL_RE.findall(text):
            url = clean_url(item, base)
            if url and is_candidate(url):
                name = urlparse(url).path.rsplit("/", 1)[-1] or "Unknown"
                self.channels.setdefault(url, {
                    "name": name[:200], "url": url, "group": infer_group(name, url),
                    "country": "", "logo": "", "cdn": cdn_name(url), "source": source,
                })

    def indexes(self):
        for url in self.cfg.get("public_indexes", "urls", fallback="").splitlines():
            url = url.strip()
            if not url or url.startswith("#"):
                continue
            try:
                response = self.get(url)
                if response.ok:
                    self.add(response.text, url, url)
                    self.sources.append({
                        "provider": "configured_public_index",
                        "url": url, "http": response.status_code,
                    })
                else:
                    self.stats["provider_errors"] += 1
            except requests.RequestException as exc:
                self.stats["errors"] += 1
                logging.warning("Index failed %s: %s", url, exc)

    def github(self):
        if not self.cfg.getboolean("github", "enabled", fallback=True):
            return
        headers = {"Accept": "application/vnd.github+json"}
        token = os.getenv("GITHUB_TOKEN") or self.cfg.get("github", "token", fallback="")
        if token.strip():
            headers["Authorization"] = "Bearer " + token.strip()

        for query in QUERIES:
            for page in range(1, self.max_pages + 1):
                try:
                    response = self.get(
                        "https://api.github.com/search/repositories",
                        params={"q": query, "sort": "updated",
                                "per_page": self.max_repos, "page": page},
                        headers=headers,
                    )
                    if not response.ok:
                        self.stats["provider_errors"] += 1
                        logging.info("GitHub search HTTP %s for %s", response.status_code, query)
                        break
                    repos = response.json().get("items", [])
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
                            if not tree.ok:
                                self.stats["provider_errors"] += 1
                                continue
                            paths = [
                                item["path"] for item in tree.json().get("tree", [])
                                if item.get("type") == "blob"
                                and item.get("path", "").lower().endswith(
                                    (".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")
                                )
                            ]
                            for path in paths[:self.max_files]:
                                raw = (
                                    f"https://raw.githubusercontent.com/{full}/{branch}/"
                                    f"{quote(path, safe='/')}"
                                )
                                try:
                                    file_response = self.get(raw)
                                    if file_response.ok and len(file_response.content) <= 2_000_000:
                                        self.stats["files_checked"] += 1
                                        self.add(file_response.text, raw, raw)
                                except requests.RequestException:
                                    self.stats["errors"] += 1
                            self.sources.append({
                                "provider": "github", "repository": full,
                                "url": repo.get("html_url", ""),
                            })
                        except (requests.RequestException, ValueError) as exc:
                            self.stats["errors"] += 1
                            logging.debug("GitHub repository failed %s: %s", full, exc)
                    if len(repos) < self.max_repos:
                        break
                except (requests.RequestException, ValueError) as exc:
                    self.stats["errors"] += 1
                    logging.warning("GitHub error: %s", exc)
                    break

    def gitlab(self):
        if not self.cfg.getboolean("gitlab", "enabled", fallback=True):
            return
        token = self.cfg.get("gitlab", "token", fallback="").strip()
        headers = {"PRIVATE-TOKEN": token} if token else {}
        for query in QUERIES[:5]:
            for page in range(1, self.max_pages + 1):
                try:
                    response = self.get(
                        "https://gitlab.com/api/v4/projects",
                        params={"search": query, "simple": "true",
                                "per_page": min(self.max_repos, 20), "page": page},
                        headers=headers,
                    )
                    if not response.ok:
                        self.stats["provider_errors"] += 1
                        break
                    repos = response.json()
                    if not repos:
                        break
                    for repo in repos:
                        self.stats["repositories_seen"] += 1
                        pid, branch = repo.get("id"), repo.get("default_branch") or "main"
                        try:
                            tree = self.get(
                                f"https://gitlab.com/api/v4/projects/{pid}/repository/tree",
                                params={"ref": branch, "recursive": "true",
                                        "per_page": 100, "page": 1},
                                headers=headers,
                            )
                            if not tree.ok:
                                self.stats["provider_errors"] += 1
                                continue
                            paths = [
                                item["path"] for item in tree.json()
                                if item.get("type") == "blob"
                                and item.get("path", "").lower().endswith(
                                    (".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")
                                )
                            ]
                            for path in paths[:self.max_files]:
                                raw = (
                                    f"https://gitlab.com/api/v4/projects/{pid}/repository/files/"
                                    f"{quote(path, safe='')}/raw"
                                )
                                try:
                                    file_response = self.get(raw, params={"ref": branch}, headers=headers)
                                    if file_response.ok and len(file_response.content) <= 2_000_000:
                                        self.stats["files_checked"] += 1
                                        self.add(file_response.text, raw, repo.get("web_url", ""))
                                except requests.RequestException:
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
        if not self.cfg.getboolean("codeberg", "enabled", fallback=True):
            return
        for query in QUERIES[:5]:
            for page in range(1, self.max_pages + 1):
                try:
                    response = self.get(
                        "https://codeberg.org/api/v1/repos/search",
                        params={"q": query, "limit": self.max_repos, "page": page},
                    )
                    if response.status_code == 429:
                        self.stats["rate_limited"] += 1
                        logging.info("Codeberg rate limited; stopping this query.")
                        break
                    if not response.ok:
                        self.stats["provider_errors"] += 1
                        break
                    repos = response.json().get("data", [])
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
                            if not tree.ok:
                                self.stats["provider_errors"] += 1
                                continue
                            paths = [
                                item["path"] for item in tree.json().get("tree", [])
                                if item.get("type") == "blob"
                                and item.get("path", "").lower().endswith(
                                    (".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")
                                )
                            ]
                            for path in paths[:self.max_files]:
                                raw = (
                                    f"https://codeberg.org/{full}/raw/branch/{branch}/"
                                    f"{quote(path, safe='/')}"
                                )
                                try:
                                    file_response = self.get(raw)
                                    if file_response.ok and len(file_response.content) <= 2_000_000:
                                        self.stats["files_checked"] += 1
                                        self.add(file_response.text, raw, raw)
                                except requests.RequestException:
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
        last_value = db_row["last_checked"] or ""
        # Existing playlist entries are seeded as not_checked. Use their fixed
        # first_seen time so last_seen updates do not postpone verification forever.
        if not last_value and db_row.get("source") == "existing_playlist_import":
            last_value = db_row.get("first_seen") or ""
        last = self.parse_time(last_value)
        if last is None:
            return True
        age = (datetime.now(timezone.utc) - last.astimezone(timezone.utc)).total_seconds()
        return age >= max(1, self.recheck_hours) * 3600

    def verify(self, row):
        row.update({
            "checked_at": now(), "http_status": 0,
            "status": "not_checked", "note": "", "_did_check": False,
        })
        if not self.do_verify:
            return row
        try:
            response = self.get(row["url"], headers={"Range": "bytes=0-65535"})
            row["http_status"] = response.status_code
            body = response.content[:65536]
            content_type = response.headers.get("Content-Type", "").lower()
            if response.status_code in (401, 403):
                row.update(status="restricted", note="Access denied; no bypass attempted.")
            elif not response.ok:
                row.update(status="failed", note=f"HTTP {response.status_code}")
            elif b"#EXTM3U" in body or "mpegurl" in content_type:
                row.update(
                    status="verified_manifest",
                    note="HLS manifest detected; playback not guaranteed.",
                )
            elif ".mpd" in row["url"].lower() and (
                b"<MPD" in body or "dash+xml" in content_type
            ):
                row.update(
                    status="verified_manifest",
                    note="DASH manifest detected; playback not guaranteed.",
                )
            else:
                row.update(
                    status="unconfirmed",
                    note="Response received; manifest signature not detected.",
                )
        except requests.RequestException as exc:
            row.update(status="failed", note=str(exc)[:180])
        row["_did_check"] = True
        self.stats[row["status"]] += 1
        return row

    def seed_existing_playlist(self):
        """Import existing M3U entries into SQLite without probing thousands at once."""
        playlist = self.root / "discovered_imported.m3u"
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

                channel_name = name or (urlparse(url).path.rsplit("/", 1)[-1] or "Unknown")
                channel_group = group if group and group.lower() != "uncategorized" else infer_group(channel_name, url)
                cursor = self.db.execute("""
                    INSERT OR IGNORE INTO discoveries
                    (url,name,cdn,source,status,first_seen,last_seen,group_name,country,logo,
                     attempts,successes,failures,last_checked,last_http_status,last_note)
                    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """, (
                    url, channel_name[:200], cdn_name(url), "existing_playlist_import",
                    "not_checked", stamp, stamp, channel_group, country, logo,
                    0, 0, 0, "", 0, "Imported from existing playlist; pending scheduled verification.",
                ))
                added += cursor.rowcount
                name = ""

        if added:
            logging.info("Seeded %d existing playlist URLs into learning database.", added)
        self.stats["existing_playlist_seeded"] += added
        return added

    def load_history(self):
        history = {}
        for record in self.db.execute("SELECT * FROM discoveries"):
            history[record["url"]] = dict(record)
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

        self.db.execute("""
            INSERT INTO discoveries
            (url,name,cdn,source,status,first_seen,last_seen,group_name,country,logo,
             attempts,successes,failures,last_checked,last_http_status,last_note)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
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
                last_note=excluded.last_note
        """, (
            row["url"], row.get("name", "Unknown"), row.get("cdn", "other"),
            row.get("source", ""), row.get("status", "not_checked"),
            first_seen, stamp, row.get("group", "General"), row.get("country", ""),
            row.get("logo", ""), attempts, successes, failures, last_checked,
            http_status, note,
        ))

    def backup_outputs(self):
        """Create consistent backups before replacing generated output files."""
        if self.backup_count <= 0:
            return
        backup_dir = self.out / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

        # Back up generated outputs and the source playlist before any merge.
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

        imported = self.root / "discovered_imported.m3u"
        if imported.exists() and imported.stat().st_size:
            target = backup_dir / f"discovered_imported_{stamp}.m3u"
            shutil.copy2(imported, target)

        # SQLite's backup API safely includes committed WAL content.
        if self.db_path.exists():
            db_backup = backup_dir / f"cloudfront_learning_{stamp}.db"
            target_db = sqlite3.connect(db_backup)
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
                (item for item in backup_dir.iterdir()
                 if item.is_file() and item.name.startswith(prefix + "_")),
                key=lambda item: item.stat().st_mtime,
                reverse=True,
            )
            for old in matching[self.backup_count:]:
                try:
                    old.unlink()
                except OSError:
                    logging.warning("Could not remove old backup: %s", old)

    def save(self):
        # Import old M3U entries first, so the learning DB retains the existing set.
        self.seed_existing_playlist()
        history = self.load_history()
        current_urls = set(self.channels)
        rows_by_url = {}

        # Rehydrate all historical candidates. Do not discard them because of
        # export/domain limits; the database is the complete source of truth.
        for url, old in history.items():
            row = {
                "name": old.get("name") or "Unknown",
                "url": url,
                "group": old.get("group_name") or infer_group(old.get("name", ""), url),
                "country": old.get("country") or "",
                "logo": old.get("logo") or "",
                "cdn": old.get("cdn") or cdn_name(url),
                "source": old.get("source") or "database_history",
            }
            if url in current_urls:
                fresh = self.channels[url]
                for key in ("name", "group", "country", "logo", "cdn", "source"):
                    if fresh.get(key):
                        row[key] = fresh[key]
            rows_by_url[url] = row

        for url, row in self.channels.items():
            rows_by_url.setdefault(url, row.copy())

        # Domain cap controls generated/export files only. Every candidate is
        # still saved to SQLite, preventing the old DB-vs-stats data loss.
        export_items, per_domain = {}, Counter()
        ordered_for_export = sorted(
            rows_by_url.items(),
            key=lambda item: (item[0] not in current_urls, item[0]),
        )
        for url, row in ordered_for_export:
            host = (urlparse(url).hostname or "unknown").lower()
            if per_domain[host] >= self.max_per_domain:
                self.stats["domain_cap_skipped"] += 1
                continue
            per_domain[host] += 1
            export_items[url] = row

        # Verify newly discovered URLs first, then due historical URLs. The
        # verification budget applies globally, not just to exported URLs.
        ordered_for_storage = sorted(
            rows_by_url.items(),
            key=lambda item: (item[0] not in current_urls, item[0]),
        )
        export_rows = []
        checks_done = 0
        self.backup_outputs()

        with self.db:
            for url, row in ordered_for_storage:
                previous = history.get(url)
                is_new = previous is None
                rediscovered = url in current_urls
                due = is_new or self.due_for_check(previous or {})

                if self.do_verify and due and checks_done < self.max_checks_per_run:
                    checked_row = self.verify(row.copy())
                    checks_done += 1
                elif self.do_verify and due:
                    checked_row = row.copy()
                    checked_row.update({
                        "status": (previous or {}).get("status") or "not_checked",
                        "checked_at": (previous or {}).get("last_checked") or "",
                        "http_status": (previous or {}).get("last_http_status") or 0,
                        "note": "Verification deferred by max_checks_per_run.",
                    })
                    self.stats["verification_deferred"] += 1
                elif previous:
                    checked_row = row.copy()
                    checked_row.update({
                        "status": previous.get("status") or "not_checked",
                        "checked_at": previous.get("last_checked") or "",
                        "http_status": previous.get("last_http_status") or 0,
                        "note": previous.get("last_note") or "Retained from discovery history.",
                    })
                    self.stats["retained_without_recheck"] += 1
                else:
                    checked_row = row.copy()
                    checked_row.update({
                        "status": "not_checked", "checked_at": "",
                        "http_status": 0, "note": "Verification disabled.",
                    })

                if rediscovered:
                    self.stats["rediscovered"] += 1
                self.save_database_row(checked_row, previous)
                checked_row.pop("_did_check", None)
                if url in export_items:
                    export_rows.append(checked_row)

        self.db.commit()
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

        # Domain report covers the full persistent database, not only the
        # domain-capped export subset.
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
        atomic_write(self.out / "cloudfront_channels.m3u", "\n".join(playlist) + "\n")

        if self.cfg.getboolean("discovery", "merge_into_imported", fallback=True):
            self.merge(export_rows)

        # Stats are queried from SQLite after writes. They now report actual
        # database totals separately from the domain-capped exported subset.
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
            "new_candidates_this_run": len(current_urls - set(history)),
            "rediscovered_this_run": len(current_urls & set(history)),
            "total_unique_candidates_in_database": db_total,
            "exported_candidates": len(export_rows),
            "domain_cap_skipped_from_export": len(rows_by_url) - len(export_items),
            "unique_domains_in_database": len(domains),
            "status_counts": db_status_counts,
            "category_counts": db_category_counts,
            "exported_status_counts": exported_status_counts,
            "database": str(self.db_path),
            "max_checks_per_run": self.max_checks_per_run,
            "verification_checks_this_run": checks_done,
            **dict(self.stats),
        })

    def merge(self, rows):
        target = self.root / "discovered_imported.m3u"
        old = (
            target.read_text(encoding="utf-8", errors="ignore").splitlines()
            if target.exists() else ["#EXTM3U"]
        )
        known = {
            normalize_url_key(line) for line in old
            if line.strip() and not line.lstrip().startswith("#")
        }
        known.discard("")
        extra = []
        added_count = 0
        for row in rows:
            if row["status"] != "verified_manifest":
                continue
            norm_u = normalize_url_key(row["url"])
            if not norm_u or norm_u in known:
                continue
            known.add(norm_u)
            name = str(row.get("name", "Unknown")).replace("\r", " ").replace("\n", " ")
            group = str(row.get("group", "General")).replace('"', "'")
            extra.append(f'#EXTINF:-1 group-title="{group}",{name}')
            ref = str(row.get("referer") or "").replace("\r", "").replace("\n", "").strip()
            ua = str(row.get("user_agent") or "").replace("\r", "").replace("\n", "").strip()
            if ref:
                extra.append(f"#EXTVLCOPT:http-referrer={ref}")
            if ua:
                extra.append(f"#EXTVLCOPT:http-user-agent={ua}")
            extra.append(row["url"])
            added_count += 1
        if extra:
            if not any(line.strip().upper() == "#EXTM3U" for line in old):
                old.insert(0, "#EXTM3U")
            atomic_write(target, "\n".join(old + extra) + "\n")
            self.stats["merged_new_channels"] += added_count

    def run(self):
        logging.info(
            "Universal CDN Discovery v%s | SSL verify=%s | stream verify=%s",
            VERSION, self.ssl, self.do_verify,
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
        description="Discover public CDN IPTV manifests and retain discovery history."
    )
    parser.add_argument("--config", default="config.ini")
    parser.add_argument("--no-verify", action="store_true")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
    )
    cfg = configparser.ConfigParser()
    cfg.read(args.config, encoding="utf-8")
    for section in ("discovery", "github", "gitlab", "codeberg", "public_indexes"):
        if not cfg.has_section(section):
            cfg.add_section(section)

    try:
        Discovery(cfg, Path.cwd(), args.no_verify).run()
    except KeyboardInterrupt:
        logging.warning("Interrupted by user.")
        raise SystemExit(130)
    except Exception:
        logging.exception("Discovery failed.")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
