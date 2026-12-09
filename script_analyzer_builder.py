"""
Script-Only Harvester & Autonomous Scraper Builder (V5 — Bounded Multi-Platform Harvester +
Historical Endpoint Memory + Endpoint Change Detection + Performance Ranking + Dead Revival +
Separated 3-Tier Metrics + Strict End-to-End Verification)
- Collects scraper scripts (.py, .js, .sh, .php, .ts) from GitHub, GitLab, Codeberg, and discovered repos
- Ignores `.m3u` / `.m3u8` playlist files completely (does not harvest links from others' playlists)
- Extracts scraping patterns: HTTP headers/User-Agents, JSON/API/web endpoints, and parsing hints
- Tracks Source/Endpoint History, Content Hash Change Detection, Performance Scoring, and Dead Endpoint Revival
- Separates 3 core counts: (1) Sources/Endpoints Discovered, (2) Stream/Channel URLs Extracted, (3) Verified Playable Streams
- Generates a standalone runnable Python collector script `synthesized_channel_scraper.py` with:
  * Multi-format extraction (M3U8, TS, MPD, JSON/API, Base64/Escaped JS, Nested M3U8, M3U #EXTINF)
  * Smart Auto Categorization & Language/Region detection
  * Strict End-to-End Stream Verification (HLS Master -> Media Playlist -> Media Segment & DASH Manifest -> Media Segment)
- Saves analysis details to `analyzed_scripts_report.json` and 3-tier telemetry to `endpoint_intelligence_db.sqlite`
"""
import hashlib
import json
import os
import random
import re
import sqlite3
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from pathlib import Path

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ENABLE_GITHUB_API = os.getenv("ENABLE_GITHUB_API", "1").strip().lower() in ("1", "true", "yes")

OUT_REPORT_JSON = Path("analyzed_scripts_report.json")
OUT_SCRAPER_PY = Path("synthesized_channel_scraper.py")
DISCOVERED_JSON = Path("discovered_sources.json")
SLOT_STATE_JSON = Path("script_builder_slot_state.json")
LEGACY_SLOT_STATE_JSON = Path("search_slot_state.json")
ENDPOINT_DB_PATH = Path("endpoint_intelligence_db.sqlite")
TOTAL_SLOTS = 6
MAX_HTTP_REQUESTS = max(20, min(500, int(os.getenv("SCRIPT_BUILDER_MAX_REQUESTS", "150"))))
MAX_REPOS_PER_PLATFORM = max(1, min(12, int(os.getenv("SCRIPT_BUILDER_MAX_REPOS", "6"))))
MAX_SCRIPTS_PER_RUN = max(1, min(40, int(os.getenv("SCRIPT_BUILDER_MAX_SCRIPTS", "18"))))
REQUEST_CACHE_FILE = Path("script_builder_http_cache.json")
REQUEST_CACHE_TTL = max(3600, min(7 * 86400, int(os.getenv("SCRIPT_BUILDER_CACHE_TTL", "43200"))))
REQUEST_LOCK = threading.Lock()
REQUEST_CACHE = {}
HOST_PAUSES = {}
REQUEST_STATS = {"network_requests": 0, "cache_hits": 0, "budget_skips": 0, "http_errors": 0}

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

SCRIPT_QUERIES = [
    "iptv scraper python",
    "m3u8 scraper python",
    "iptv m3u python",
    "bdix iptv python",
    "bangla tv m3u8",
    "live tv scraper",
    "m3u playlist generator python",
    "ott stream python",
    "xtream iptv python",
    "hls m3u8 parser python",
    "iptv checker python",
    "bangladesh live tv m3u8",
    "somoy tv jamuna tv ekattor tv m3u8",
    "channel 24 independent tv rtv deepto tv m3u8",
]

SCRIPT_FILENAMES = (
    "main.py",
    "scraper.py",
    "scrape.py",
    "iptv.py",
    "collector.py",
    "fetch.py",
    "update.py",
    "bot.py",
    "app.py",
    "tv.py",
    "m3u.py",
    "playlist.py",
    "run.py",
    "discover.py",
    "harvest.py",
    "index.js",
    "scraper.js",
    "server.js",
    "app.js",
)

URL_RE = re.compile(
    r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~:/?#\[\]@!$&'()*+,;=-]*)?"
)

EXCLUDED_DOMAINS = (
    "github.com",
    "api.github.com",
    "raw.githubusercontent.com",
    "gitlab.com",
    "codeberg.org",
    "pypi.org",
    "npmjs.com",
    "stackoverflow.com",
    "youtube.com",
    "youtu.be",
    "t.me",
    "telegram.me",
    "discord.com",
    "discord.gg",
    "example.com",
    "localhost",
    "127.0.0.1",
    "w3.org",
    "schema.org",
    "epgshare.online",
    "xmltv",
)

NON_STREAM_ENDPOINT_RE = re.compile(
    r"(?:/epg(?:/|$|[-_])|/xmltv(?:/|$|[-_])|/guides?\.json|/channels?\.json|\.xml(?:\.gz)?(?:\?|$)|/docs?/|/wiki/|/privacy|/terms)",
    re.I,
)

PLAYLIST_LIKE_SUFFIXES = (".m3u", ".m3u8", ".pls", ".xspf")


class EndpointIntelligenceStore:
    """
    SQLite store for:
    1. Historical Source/Endpoint Database (never loses previously learned endpoints)
    2. Endpoint Change Detection (SHA-256 content hash)
    3. Endpoint Performance Ranking (dynamic score based on working stream ratio & reliability)
    4. Dead Endpoint Revival (periodically re-checks DEAD endpoints and revives working ones)
    5. Separated 3-Tier Telemetry (Sources Discovered vs Stream URLs Extracted vs Verified Playable Streams)
    """

    def __init__(self, db_path=ENDPOINT_DB_PATH):
        self.db_path = Path(db_path)
        self.lock = threading.Lock()
        self.conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS learned_endpoints (
                    url TEXT PRIMARY KEY,
                    domain TEXT,
                    content_hash TEXT,
                    status TEXT DEFAULT 'ACTIVE',
                    score REAL DEFAULT 50.0,
                    last_raw_urls_count INTEGER DEFAULT 0,
                    last_verified_count INTEGER DEFAULT 0,
                    consecutive_failures INTEGER DEFAULT 0,
                    discovered_at TEXT,
                    last_checked_at TEXT,
                    last_alive_at TEXT
                )
                """
            )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS telemetry_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    recorded_at TEXT,
                    sources_discovered INTEGER,
                    stream_urls_extracted INTEGER,
                    verified_playable_streams INTEGER,
                    revived_endpoints INTEGER
                )
                """
            )
            self.conn.commit()

    def register_endpoints(self, urls):
        now = datetime.now(timezone.utc).isoformat()
        added = 0
        with self.lock:
            cur = self.conn.cursor()
            for u in urls:
                if not u:
                    continue
                domain = urllib.parse.urlparse(u).netloc.lower()
                cur.execute("SELECT 1 FROM learned_endpoints WHERE url = ?", (u,))
                if not cur.fetchone():
                    cur.execute(
                        """
                        INSERT INTO learned_endpoints (
                            url, domain, status, score, discovered_at, last_checked_at
                        ) VALUES (?, ?, 'ACTIVE', 50.0, ?, ?)
                        """,
                        (u, domain, now, now),
                    )
                    added += 1
            self.conn.commit()
        return added

    def select_ranked_endpoints(self, limit=60, revival_hours=24):
        """
        Returns prioritized endpoints:
        - ACTIVE and REVIVED endpoints ranked by highest score & verified stream count
        - DEAD endpoints older than `revival_hours` eligible for revival check
        """
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=revival_hours)).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            cur.execute(
                """
                SELECT url, status, score, last_verified_count, consecutive_failures
                FROM learned_endpoints
                WHERE status IN ('ACTIVE', 'REVIVED')
                   OR (status = 'DEAD' AND (last_checked_at IS NULL OR last_checked_at < ?))
                ORDER BY
                    CASE status WHEN 'REVIVED' THEN 1 WHEN 'ACTIVE' THEN 2 ELSE 3 END,
                    score DESC,
                    last_verified_count DESC
                LIMIT ?
                """,
                (cutoff, limit),
            )
            rows = [dict(r) for r in cur.fetchall()]
        return [r["url"] for r in rows]

    def get_all_historical_endpoints(self, limit=120):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute(
                """
                SELECT url FROM learned_endpoints
                ORDER BY
                    CASE status WHEN 'ACTIVE' THEN 1 WHEN 'REVIVED' THEN 2 ELSE 3 END,
                    score DESC
                LIMIT ?
                """,
                (limit,),
            )
            return [r["url"] for r in cur.fetchall()]

    def record_telemetry(self, sources_discovered, stream_urls_extracted, verified_playable_streams, revived_endpoints):
        now = datetime.now(timezone.utc).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            cur.execute(
                """
                INSERT INTO telemetry_runs (
                    recorded_at, sources_discovered, stream_urls_extracted,
                    verified_playable_streams, revived_endpoints
                ) VALUES (?, ?, ?, ?, ?)
                """,
                (now, sources_discovered, stream_urls_extracted, verified_playable_streams, revived_endpoints),
            )
            self.conn.commit()

    def get_counts_summary(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints")
            total_sources = int(cur.fetchone()["c"])
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints WHERE status IN ('ACTIVE', 'REVIVED')")
            healthy_sources = int(cur.fetchone()["c"])
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints WHERE status = 'DEAD'")
            dead_sources = int(cur.fetchone()["c"])
            cur.execute("SELECT COALESCE(SUM(last_raw_urls_count), 0) AS s FROM learned_endpoints")
            total_stream_urls = int(cur.fetchone()["s"])
            cur.execute("SELECT COALESCE(SUM(last_verified_count), 0) AS s FROM learned_endpoints")
            total_verified_streams = int(cur.fetchone()["s"])
        return {
            "sources_discovered_total": total_sources,
            "healthy_sources_count": healthy_sources,
            "dead_sources_count": dead_sources,
            "stream_urls_extracted_latest": total_stream_urls,
            "verified_playable_streams_latest": total_verified_streams,
        }


def load_request_cache():
    global REQUEST_CACHE
    if not REQUEST_CACHE_FILE.exists():
        return
    try:
        data = json.loads(REQUEST_CACHE_FILE.read_text(encoding="utf-8"))
        now = time.time()
        REQUEST_CACHE = {
            k: v
            for k, v in data.items()
            if isinstance(v, dict)
            and now - float(v.get("ts", 0)) < REQUEST_CACHE_TTL
            and isinstance(v.get("body"), str)
        }
    except Exception:
        REQUEST_CACHE = {}


def save_request_cache():
    try:
        with REQUEST_LOCK:
            items = sorted(REQUEST_CACHE.items(), key=lambda kv: float(kv[1].get("ts", 0)), reverse=True)[:300]
            tmp = REQUEST_CACHE_FILE.with_suffix(".tmp")
            tmp.write_text(json.dumps(dict(items), ensure_ascii=False), encoding="utf-8")
            tmp.replace(REQUEST_CACHE_FILE)
    except Exception as exc:
        log(f"[Cache] Save failed: {type(exc).__name__}")


def log(msg):
    print(msg, flush=True)


def get_current_slot_idx():
    target_path = (
        SLOT_STATE_JSON
        if SLOT_STATE_JSON.exists()
        else (LEGACY_SLOT_STATE_JSON if LEGACY_SLOT_STATE_JSON.exists() else None)
    )
    if not target_path:
        return 0
    try:
        st = json.loads(target_path.read_text(encoding="utf-8"))
        if "next_slot" in st and st["next_slot"] is not None:
            return int(st["next_slot"]) % TOTAL_SLOTS
        if "last_ran_slot" in st and st["last_ran_slot"] is not None:
            return (int(st["last_ran_slot"]) + 1) % TOTAL_SLOTS
        return 0
    except Exception:
        return 0


def advance_and_save_slot_state(current_slot_idx):
    next_slot = (int(current_slot_idx) + 1) % TOTAL_SLOTS
    payload = {
        "last_ran_slot": int(current_slot_idx),
        "next_slot": int(next_slot),
        "total_slots": TOTAL_SLOTS,
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
    }
    tmp_p = SLOT_STATE_JSON.with_suffix(".tmp")
    tmp_p.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp_p.replace(SLOT_STATE_JSON)
    log(
        f"[SlotState] Completed slot {int(current_slot_idx) + 1}/{TOTAL_SLOTS}; "
        f"next run will use slot {next_slot + 1}/{TOTAL_SLOTS}."
    )


def slot_window(items, slot_idx, slots=TOTAL_SLOTS, window_size=3):
    if not items:
        return []
    total = len(items)
    if total <= window_size:
        return list(items)
    start = (slot_idx * max(1, total // slots)) % total
    out = []
    for i in range(window_size):
        out.append(items[(start + i) % total])
    return out


def http_get_text(url, headers=None, timeout=12, max_bytes=1_200_000, pause_tracker=None):
    if not url:
        return ""
    cache_key = hashlib.sha256(url.encode("utf-8", errors="ignore")).hexdigest()
    now = time.time()
    host = urllib.parse.urlparse(url).netloc.lower()
    with REQUEST_LOCK:
        if now < HOST_PAUSES.get(host, 0.0):
            return ""
        cached = REQUEST_CACHE.get(cache_key)
        if cached and now - float(cached.get("ts", 0)) < REQUEST_CACHE_TTL:
            REQUEST_STATS["cache_hits"] += 1
            return cached.get("body", "")
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS:
            REQUEST_STATS["budget_skips"] += 1
            return ""
        if pause_tracker and now < pause_tracker.get("until", 0.0):
            return ""
        REQUEST_STATS["network_requests"] += 1
    try:
        time.sleep(random.uniform(0.15, 0.35))
        req = urllib.request.Request(url, headers=headers or {"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            body = resp.read(max_bytes).decode("utf-8", errors="ignore")
        if body:
            with REQUEST_LOCK:
                REQUEST_CACHE[cache_key] = {"ts": time.time(), "body": body}
        return body
    except urllib.error.HTTPError as e:
        with REQUEST_LOCK:
            REQUEST_STATS["http_errors"] += 1
            if e.code in (403, 429):
                try:
                    retry_after = int(e.headers.get("Retry-After", 0) or 0)
                except Exception:
                    retry_after = 0
                HOST_PAUSES[host] = time.time() + min(max(retry_after, 30) if retry_after else 45, 180)
        if pause_tracker and e.code in (403, 429):
            pause_tracker["streak"] = pause_tracker.get("streak", 0) + 1
            try:
                retry_after = int(e.headers.get("Retry-After", 0) or 0)
            except Exception:
                retry_after = 0
            cooldown = min(max(retry_after, 30) if retry_after else 45, 180)
            pause_tracker["until"] = time.time() + cooldown
            log(f"[Safe-Pause {e.code}] cooldown {cooldown}s")
        return ""
    except Exception:
        return ""


def is_script_source_endpoint(url):
    if not url or not url.startswith(("http://", "https://")):
        return False
    cleaned = url.strip().rstrip(".,;'\")]}>")
    low = cleaned.lower()
    path_only = low.split("?")[0]
    if path_only.endswith(PLAYLIST_LIKE_SUFFIXES):
        return False
    if any(dom in low for dom in EXCLUDED_DOMAINS):
        return False
    if NON_STREAM_ENDPOINT_RE.search(cleaned):
        return False
    if any(
        path_only.endswith(ext)
        for ext in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".css", ".html", ".md", ".zip", ".exe", ".apk")
    ):
        return False
    return True


def looks_like_scraper_script(code_txt):
    if not code_txt or len(code_txt.strip()) < 40:
        return False
    low = code_txt.lower()
    if "#extm3u" in low and "def " not in low and "function " not in low:
        return False
    markers = (
        "def ",
        "function ",
        "requests",
        "urllib",
        "httpx",
        "aiohttp",
        "fetch(",
        "axios",
        "re.findall",
        "re.search",
        "beautifulsoup",
        "m3u8",
        "extinf",
        "extm3u",
        "json.loads",
    )
    return any(m in low for m in markers)


def _probe_single_raw_url(repo_label, fname, raw_url, timeout=7):
    txt = http_get_text(raw_url, headers={"User-Agent": UA}, timeout=timeout)
    if looks_like_scraper_script(txt):
        return {
            "repo": repo_label,
            "file": fname,
            "url": raw_url,
            "code": txt,
        }
    return None


def fetch_github_script_from_repo(full_name, default_branch="main", gh_pause=None):
    if gh_pause and time.time() < gh_pause.get("until", 0.0):
        return []
    branches = []
    for b in (default_branch, "main", "master"):
        if b and b not in branches:
            branches.append(b)

    candidate_urls = []
    for br in branches[:1]:
        for fname in SCRIPT_FILENAMES[:8]:
            if fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                continue
            candidate_urls.append((fname, f"https://raw.githubusercontent.com/{full_name}/{br}/{fname}"))

    found = []
    seen_u = set()
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(_probe_single_raw_url, full_name, fn, ru): (fn, ru) for fn, ru in candidate_urls}
        for fut in as_completed(futs):
            res = fut.result()
            if res and res["url"] not in seen_u:
                seen_u.add(res["url"])
                found.append(res)
                if len(found) >= 2:
                    break
    return found


def collect_scripts_from_github(slot_idx, gh_pause):
    if not ENABLE_GITHUB_API:
        log("[Zero-GH-API] GitHub API skipped in script_analyzer_builder to avoid GitHub API limits.")
        return []
    scripts = []
    seen_repos = set()

    active_queries = slot_window(SCRIPT_QUERIES, slot_idx, slots=TOTAL_SLOTS, window_size=3)
    log(f"[Script-Slot {slot_idx + 1}/{TOTAL_SLOTS}] GitHub script queries: {active_queries}")

    for q in active_queries:
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN:
            break
        if time.time() < gh_pause.get("until", 0.0):
            break
        search_url = (
            f"https://api.github.com/search/repositories"
            f"?q={urllib.parse.quote(q)}&sort=updated&per_page=20&page=1"
        )
        raw = http_get_text(search_url, headers=GH_HEADERS, timeout=15, pause_tracker=gh_pause)
        if not raw:
            continue
        try:
            data = json.loads(raw)
        except Exception:
            continue

        items = data.get("items", [])[:MAX_REPOS_PER_PLATFORM]
        for repo in items:
            full_name = repo.get("full_name", "")
            branch = repo.get("default_branch", "main")
            if not full_name or full_name in seen_repos:
                continue
            seen_repos.add(full_name)
            found_list = fetch_github_script_from_repo(full_name, branch, gh_pause)
            for sc in found_list:
                if len(scripts) < MAX_SCRIPTS_PER_RUN:
                    scripts.append(sc)
        time.sleep(2.5)

    return scripts


def collect_scripts_from_discovered_repos(slot_idx, gh_pause):
    if not DISCOVERED_JSON.exists():
        return []
    scripts = []
    seen_repos = set()
    try:
        data = json.loads(DISCOVERED_JSON.read_text(encoding="utf-8"))
        candidate_repos = []

        for b in data.get("bots", []):
            if (
                isinstance(b, dict)
                and b.get("platform", "github") == "github"
                and (b.get("repo") or "").strip()
            ):
                candidate_repos.append((b["repo"].strip(), b.get("branch") or "main"))

        for u in (data.get("all_bot_playlists", []) + data.get("all_upstream_sources", [])):
            if not isinstance(u, str):
                continue
            m = re.match(r"https?://raw\.githubusercontent\.com/([^/]+/[^/]+)/([^/]+)/", u.strip())
            if m:
                candidate_repos.append((m.group(1), m.group(2)))

        unique_repos = []
        seen_pairs = set()
        for r_name, r_br in candidate_repos:
            key = r_name.lower()
            if key not in seen_pairs:
                seen_pairs.add(key)
                unique_repos.append((r_name, r_br))

        slot_repos = slot_window(unique_repos, slot_idx, slots=TOTAL_SLOTS, window_size=8)
        for repo_name, br in slot_repos:
            if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN:
                break
            if time.time() < gh_pause.get("until", 0.0):
                break
            if repo_name in seen_repos:
                continue
            seen_repos.add(repo_name)
            found_list = fetch_github_script_from_repo(repo_name, br, gh_pause)
            scripts.extend(found_list)
    except Exception as e:
        log(f"[DiscoveredRepos] script harvest info: {e}")
    return scripts


def collect_scripts_from_gitlab_and_codeberg(slot_idx):
    scripts = []
    seen_ns = set()
    keywords = ["iptv", "m3u8", "bangla tv", "bdix", "live tv", "xtream"]
    active_kw = slot_window(keywords, slot_idx, slots=TOTAL_SLOTS, window_size=2)

    for kw in active_kw:
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN:
            break
        gl_url = (
            f"https://gitlab.com/api/v4/projects"
            f"?search={urllib.parse.quote(kw)}&order_by=last_activity_at&per_page=15&page=1"
        )
        raw_gl = http_get_text(gl_url, timeout=12)
        if raw_gl:
            try:
                projects = json.loads(raw_gl)
                for p in projects[:MAX_REPOS_PER_PLATFORM]:
                    ns = p.get("path_with_namespace", "")
                    if not ns or ns in seen_ns:
                        continue
                    seen_ns.add(ns)
                    branches = [b for b in (p.get("default_branch"),) if b]
                    for br in dict.fromkeys(branches):
                        matched = False
                        for fname in SCRIPT_FILENAMES[:6]:
                            if fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                                continue
                            r_url = f"https://gitlab.com/{ns}/-/raw/{br}/{fname}"
                            txt = http_get_text(r_url, timeout=8)
                            if looks_like_scraper_script(txt):
                                scripts.append({"repo": f"gitlab:{ns}", "file": fname, "url": r_url, "code": txt})
                                matched = True
                                break
                        if matched:
                            break
            except Exception:
                pass
        time.sleep(1.2)

    cb_kw = slot_window(["iptv", "m3u8", "tv", "bdix", "stream"], slot_idx, slots=TOTAL_SLOTS, window_size=2)
    for kw in cb_kw:
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN:
            break
        cb_url = f"https://codeberg.org/api/v1/repos/search?q={urllib.parse.quote(kw)}&sort=updated&limit=15"
        raw_cb = http_get_text(cb_url, timeout=12)
        if raw_cb:
            try:
                res = json.loads(raw_cb)
                for item in res.get("data", [])[:MAX_REPOS_PER_PLATFORM]:
                    fn = item.get("full_name", "")
                    key = f"codeberg:{fn}"
                    if not fn or key in seen_ns:
                        continue
                    seen_ns.add(key)
                    branches = [b for b in (item.get("default_branch"),) if b]
                    for br in dict.fromkeys(branches):
                        matched = False
                        for fname in SCRIPT_FILENAMES[:6]:
                            if fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                                continue
                            r_url = f"https://codeberg.org/{fn}/raw/branch/{br}/{fname}"
                            txt = http_get_text(r_url, timeout=8)
                            if looks_like_scraper_script(txt):
                                scripts.append({"repo": key, "file": fname, "url": r_url, "code": txt})
                                matched = True
                                break
                        if matched:
                            break
            except Exception:
                pass
        time.sleep(1.2)

    return scripts


def extract_raw_playlists_from_alt_repos(slot_idx):
    """Extracts direct raw playlist URLs from GitLab & Codeberg repositories into discovered_sources.json."""
    raw_playlists = []
    seen_ns = set()
    playlist_names = ("playlist.m3u", "playlist.m3u8", "index.m3u", "index.m3u8", "tv.m3u", "bd.m3u", "bangla.m3u", "in.m3u")

    for kw in slot_window(["iptv", "m3u8", "bangla", "bdix", "live tv"], slot_idx, slots=TOTAL_SLOTS, window_size=2):
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS:
            break
        gl_url = (
            f"https://gitlab.com/api/v4/projects"
            f"?search={urllib.parse.quote(kw)}&order_by=last_activity_at&per_page=10&page=1"
        )
        raw_gl = http_get_text(gl_url, timeout=10)
        if raw_gl:
            try:
                for p in json.loads(raw_gl)[:5]:
                    ns = (p.get("path_with_namespace") or "").strip()
                    if not ns or ns in seen_ns:
                        continue
                    seen_ns.add(ns)
                    br = (p.get("default_branch") or "main").strip()
                    for pn in playlist_names[:4]:
                        raw_playlists.append(f"https://gitlab.com/{ns}/-/raw/{br}/{pn}")
            except Exception:
                pass
        time.sleep(1.0)

    for kw in slot_window(["iptv", "m3u8", "tv", "bdix"], slot_idx, slots=TOTAL_SLOTS, window_size=2):
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS:
            break
        cb_url = f"https://codeberg.org/api/v1/repos/search?q={urllib.parse.quote(kw)}&sort=updated&limit=10"
        raw_cb = http_get_text(cb_url, timeout=10)
        if raw_cb:
            try:
                for item in json.loads(raw_cb).get("data", [])[:5]:
                    fn = (item.get("full_name") or "").strip()
                    key = f"codeberg:{fn}"
                    if not fn or key in seen_ns:
                        continue
                    seen_ns.add(key)
                    br = (item.get("default_branch") or "main").strip()
                    for pn in playlist_names[:4]:
                        raw_playlists.append(f"https://codeberg.org/{fn}/raw/branch/{br}/{pn}")
            except Exception:
                pass
        time.sleep(1.0)

    return list(dict.fromkeys(raw_playlists))


def analyze_scripts(scripts):
    endpoint_counter = Counter()
    technique_counter = Counter()
    user_agents = set()
    analyzed_meta = []
    ua_pattern = re.compile(r"(?:User-Agent|user_agent)\s*[:=]\s*['\"]([^'\"]{12,140})['\"]")

    for s in scripts:
        code = s["code"]
        low_code = code.lower()

        techs = []
        quality_score = sum(
            points
            for marker, points in (
                ("m3u8", 2),
                ("extinf", 2),
                ("requests", 1),
                ("urllib", 1),
                ("json.loads", 1),
                ("beautifulsoup", 1),
                ("threadpoolexecutor", 1),
                ("aiohttp", 1),
                ("hls", 1),
                ("stream", 1),
            )
            if marker in low_code
        )
        if "re.findall" in code or "re.search" in code:
            techs.append("regex_extraction")
            technique_counter["regex_extraction"] += 1
        if "json.loads" in code or ".json()" in code:
            techs.append("json_api_parsing")
            technique_counter["json_api_parsing"] += 1
        if "beautifulsoup" in low_code or "html.parser" in low_code or "<a" in low_code or "<iframe" in low_code:
            techs.append("html_dom_parsing")
            technique_counter["html_dom_parsing"] += 1
        if "threadpoolexecutor" in low_code or "asyncio" in low_code:
            techs.append("concurrent_fetching")
            technique_counter["concurrent_fetching"] += 1

        for ua_match in ua_pattern.findall(code):
            user_agents.add(ua_match.strip())

        found_endpoints = []
        for match in URL_RE.findall(code):
            clean_u = match.strip().rstrip(".,;'\")]}>")
            if is_script_source_endpoint(clean_u):
                endpoint_counter[clean_u] += 1
                found_endpoints.append(clean_u)

        analyzed_meta.append(
            {
                "repo": s["repo"],
                "file": s["file"],
                "source_url": s["url"],
                "techniques": techs,
                "quality_score": quality_score,
                "extracted_endpoints_count": len(found_endpoints),
            }
        )

    top_endpoints = [ep for ep, _cnt in endpoint_counter.most_common(60)]
    return analyzed_meta, top_endpoints, dict(technique_counter), sorted(user_agents)[:10]


def build_synthesized_scraper(top_endpoints, techniques, user_agents):
    default_ua = user_agents[0] if user_agents else UA
    ep_str = json.dumps(top_endpoints, indent=2)
    ua_str = json.dumps(default_ua)
    q = chr(34)
    tq = q * 3
    nl = chr(10)
    bs = chr(92)
    lines = [
        tq,
        "Autonomous Synthesized Channel Scraper (V9 — Bounded Multi-Format Discovery + Endpoint Intelligence + Strict End-to-End Segment Verification)",
        "- Multi-format extraction: M3U8, TS, MPD, JSON/API fields, Base64/Escaped JS, Nested M3U8, M3U #EXTINF",
        "- Auto Categorization & Language/Region detection",
        "- Strict Verification: Direct TS binary check | HLS Master -> Media Playlist -> Segment check | DASH MPD -> Segment check",
        tq,
        "import base64",
        "import hashlib",
        "import json",
        "import re",
        "import sqlite3",
        "import ssl",
        "import time",
        "import urllib.error",
        "import urllib.parse",
        "import urllib.request",
        "import xml.etree.ElementTree as ET",
        "from collections import Counter",
        "from concurrent.futures import ThreadPoolExecutor, as_completed",
        "from datetime import datetime, timezone",
        "from pathlib import Path",
        "",
        f"OUT_SYNTH_M3U = Path({q}synthesized_channels.m3u{q})",
        f"OUT_SYNTH_JSON = Path({q}synthesized_channels.json{q})",
        f"ENDPOINT_DB_PATH = Path({q}endpoint_intelligence_db.sqlite{q})",
        "",
        "SSL_CTX = ssl.create_default_context()",
        "SSL_CTX.check_hostname = False",
        "SSL_CTX.verify_mode = ssl.CERT_NONE",
        "",
        f"DEFAULT_UA = {ua_str}",
        f"LEARNED_SCRAPE_ENDPOINTS = {ep_str}",
        "",
        f"STREAM_URL_RE = re.compile(r{q}https?://[^\\s\\x27\\\\\\\"<>`\\)]+(?:\\.m3u8|\\.ts|\\.mpd|\\.m3u)(?:\\?[^\\s\\x27\\\\\\\"<>`\\)]*)?|https?://[^\\s\\x27\\\\\\\"<>`\\)]*(?:/live/|/hls/|/stream/)[^\\s\\x27\\\\\\\"<>`\\)]*{q}, re.I)",
        f"ESCAPED_STREAM_RE = re.compile(r{q}https?:(?:\\\\/|/)+[^\\s\\x27\\\\\\\"<>`\\)]+(?:\\.m3u8|\\.ts|\\.mpd|\\.m3u)(?:\\\\?[^\\s\\x27\\\\\\\"<>`\\)]*)?{q}, re.I)",
        f"JSON_STREAM_RE = re.compile(r{q}(?:stream_url|hls|m3u8|play_url|playback_url|manifest|mpd|url|file|source)\\s*[:=]\\s*[\\x27\\\"]([^\\x27\\\"]+)[\\x27\\\"]{q}, re.I)",
        f"DROP_LANG_RE = re.compile(r{q}\\b(tamil|telugu|malayalam|kannada|marathi|punjabi|gujarati|odia|assamese|bhojpuri|urdu|arabic|nepali|spanish|french|german|russian|portuguese|thai|polish)\\b{q}, re.I)",
        f"SPORTS_RE = re.compile(r{q}\\b(sport|sports|cricket|football|soccer|espn|willow|eurosport|bein|ten sports|star sports|t sports)\\b{q}, re.I)",
        f"KIDS_RE = re.compile(r{q}\\b(kids|cartoon|animation|anime|nick|disney|pogo|sonic yay|hungama|duronto|rongeen|boomerang|cbeebies)\\b{q}, re.I)",
        f"INFO_RE = re.compile(r{q}\\b(discovery|animal planet|national geographic|nat geo|history|bbc earth|science|documentary|nasa|dw)\\b{q}, re.I)",
        f"KOLKATA_MOVIE_RE = re.compile(r{q}\\b(jalsha movies|zee bangla cinema|colors bangla cinema|bangla cinema|bengali cinema|kolkata movie)\\b{q}, re.I)",
        f"INDIA_BANGLA_RE = re.compile(r{q}\\b(star jalsha|jalsha|zee bangla|sony aath|colors bangla|sun bangla|akash aath|dd bangla|abp ananda|news18 bangla|zee 24 ghanta|kolkata tv|calcutta news)\\b{q}, re.I)",
        f"BD_RE = re.compile(r{q}\\b(bangladesh|bangladeshi|somoy|jamuna|ekattor|channel 24|dbc|independent|atn bangla|atn news|channel i|banglavision|maasranga|deepto|boishakhi|desh tv|nagorik|gtv|satv|mohona|bijoy|ekhon|global tv|ntv|rtv|btv)\\b{q}, re.I)",
        f"HINDI_MOVIE_RE = re.compile(r{q}\\b(star gold|sony max|sony wah|zee cinema|zee classic|zee action|zee bollywood|colors cineplex|and pictures|&pictures|b4u movies|goldmines|manoranjan)\\b{q}, re.I)",
        f"HINDI_RE = re.compile(r{q}\\b(hindi|bollywood|star plus|star bharat|sony sab|sab tv|sony tv|colors tv|zee tv|aaj tak|abp news|ndtv|india tv|news18|republic bharat|dd national|dd news)\\b{q}, re.I)",
        f"ENG_MOVIE_RE = re.compile(r{q}\\b(star movies|hbo|sony pix|zee cafe|and priv|&priv|movies now|mnx|romedy now|warner|paramount|amc|cinemax|showtime)\\b{q}, re.I)",
        f"ENG_MUSIC_RE = re.compile(r{q}\\b(mtv|vh1|vevo|4music|trace urban|trace tv|clubland|magic music|box hits|now music|q music|music choice|stingray music|deluxe music)\\b{q}, re.I)",
        "",
        "def log(msg):",
        "    print(msg, flush=True)",
        "",
        "def _update_endpoint_db(ep_url, body_txt, raw_cnt, verified_cnt, ok):",
        "    try:",
        "        conn = sqlite3.connect(str(ENDPOINT_DB_PATH))",
        "        cur = conn.cursor()",
        f"        cur.execute({q}CREATE TABLE IF NOT EXISTS learned_endpoints (url TEXT PRIMARY KEY, domain TEXT, content_hash TEXT, status TEXT DEFAULT {q}ACTIVE{q}, score REAL DEFAULT 50.0, last_raw_urls_count INTEGER DEFAULT 0, last_verified_count INTEGER DEFAULT 0, consecutive_failures INTEGER DEFAULT 0, discovered_at TEXT, last_checked_at TEXT, last_alive_at TEXT){q})",
        f"        cur.execute({q}CREATE TABLE IF NOT EXISTS telemetry_runs (id INTEGER PRIMARY KEY AUTOINCREMENT, recorded_at TEXT, sources_discovered INTEGER, stream_urls_extracted INTEGER, verified_playable_streams INTEGER, revived_endpoints INTEGER){q})",
        "        now = datetime.now(timezone.utc).isoformat()",
        f"        h = hashlib.sha256((body_txt or {q}{q}).encode({q}utf-8{q}, errors={q}ignore{q})).hexdigest()",
        f"        dom = urllib.parse.urlparse(ep_url).netloc.lower()",
        f"        cur.execute({q}SELECT status, score, consecutive_failures FROM learned_endpoints WHERE url = ?{q}, (ep_url,))",
        "        row = cur.fetchone()",
        "        revived = 0",
        "        if not row:",
        f"            st = {q}ACTIVE{q} if (ok and raw_cnt > 0) else {q}DEAD{q}",
        "            sc = 65.0 if (ok and verified_cnt > 0) else 35.0",
        f"            cur.execute({q}INSERT INTO learned_endpoints (url, domain, content_hash, status, score, last_raw_urls_count, last_verified_count, consecutive_failures, discovered_at, last_checked_at, last_alive_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?){q}, (ep_url, dom, h, st, sc, raw_cnt, verified_cnt, 0 if ok else 1, now, now, now if ok else None))",
        "        else:",
        "            old_st, old_sc, fails = row[0], float(row[1] or 50.0), int(row[2] or 0)",
        "            if ok and raw_cnt > 0:",
        "                ratio = verified_cnt / max(raw_cnt, 1)",
        "                new_sc = min(100.0, (old_sc * 0.65) + (ratio * 35.0) + min(verified_cnt * 0.5, 15.0))",
        f"                new_st = {q}REVIVED{q} if old_st == {q}DEAD{q} else {q}ACTIVE{q}",
        f"                if old_st == {q}DEAD{q}: revived = 1",
        f"                cur.execute({q}UPDATE learned_endpoints SET content_hash=?, status=?, score=?, last_raw_urls_count=?, last_verified_count=?, consecutive_failures=0, last_checked_at=?, last_alive_at=? WHERE url=?{q}, (h, new_st, round(new_sc, 2), raw_cnt, verified_cnt, now, now, ep_url))",
        "            else:",
        "                fails += 1",
        "                new_sc = max(0.0, old_sc - 12.0)",
        f"                new_st = {q}DEAD{q} if fails >= 3 else old_st",
        f"                cur.execute({q}UPDATE learned_endpoints SET content_hash=?, status=?, score=?, last_raw_urls_count=?, last_verified_count=0, consecutive_failures=?, last_checked_at=? WHERE url=?{q}, (h, new_st, round(new_sc, 2), raw_cnt, fails, now, ep_url))",
        "        conn.commit()",
        "        conn.close()",
        "        return revived",
        "    except Exception:",
        "        return 0",
        "",
        f"def clean_and_resolve_url(raw_u, base_url={q}{q}):",
        "    if not raw_u or not isinstance(raw_u, str):",
        f"        return {q}{q}",
        f"    u = raw_u.replace({q}{bs}{bs}/{q}, {q}/{q}).replace({q}{bs}{bs}u002f{q}, {q}/{q}).replace({q}{bs}{bs}u002F{q}, {q}/{q}).strip()",
        f"    u = u.rstrip({q}.,;\\x27\\\\\\\")]}}> {q})",
        f"    if u.startswith(({q}http://{q}, {q}https://{q})):",
        "        return u",
        f"    if base_url and u and not u.startswith(({q}#{q}, {q}javascript:{q}, {q}data:{q})):",
        "        return urllib.parse.urljoin(base_url, u)",
        f"    return {q}{q}",
        "",
        "def looks_like_stream_url(u):",
        f"    if not u or not u.startswith(({q}http://{q}, {q}https://{q})):",
        "        return False",
        "    low = u.lower()",
        f"    path_only = low.split({q}?{q})[0]",
        f"    if any(path_only.endswith(ext) for ext in ({q}.m3u8{q}, {q}.ts{q}, {q}.mpd{q}, {q}.m3u{q})):",
        "        return True",
        f"    return any(seg in low for seg in ({q}/live/{q}, {q}/hls/{q}, {q}/stream/{q}, {q}.m3u8?{q}, {q}.ts?{q}))",
        "",
        f"def extract_from_json_node(node, base_url={q}{q}, out=None):",
        "    if out is None:",
        "        out = set()",
        "    if isinstance(node, dict):",
        "        host_hint = base_url",
        f"        for hk in ({q}base_url{q}, {q}baseUrl{q}, {q}server{q}, {q}cdn{q}, {q}host{q}, {q}domain{q}):",
        "            hv = node.get(hk)",
        f"            if isinstance(hv, str) and hv.startswith(({q}http://{q}, {q}https://{q})):",
        f"                host_hint = hv.rstrip({q}/{q}) + {q}/{q}",
        "                break",
        "        for k, v in node.items():",
        "            kl = str(k).lower()",
        "            if isinstance(v, str):",
        "                cand = clean_and_resolve_url(v, host_hint)",
        f"                if cand and (looks_like_stream_url(cand) or kl in ({q}stream_url{q}, {q}hls{q}, {q}m3u8{q}, {q}play_url{q}, {q}playback_url{q}, {q}manifest{q}, {q}mpd{q})):",
        "                    out.add(cand)",
        "                else:",
        "                    for m in STREAM_URL_RE.findall(v):",
        "                        rc = clean_and_resolve_url(m, host_hint)",
        "                        if rc:",
        "                            out.add(rc)",
        "            elif isinstance(v, (dict, list)):",
        "                extract_from_json_node(v, host_hint, out)",
        "    elif isinstance(node, list):",
        "        for item in node:",
        "            extract_from_json_node(item, base_url, out)",
        "    return out",
        "",
        f"def extract_base64_urls(text, base_url={q}{q}):",
        "    found = set()",
        f"    for b64 in re.findall(r{q}[A-Za-z0-9+/=]{{24,}}{q}, text):",
        "        try:",
        f"            padded = b64 + ({q}={q} * ((4 - len(b64) % 4) % 4))",
        f"            dec = base64.b64decode(padded, validate=False).decode({q}utf-8{q}, errors={q}ignore{q})",
        f"            if {q}http{q} in dec or {q}.m3u8{q} in dec or {q}.ts{q} in dec:",
        "                for m in STREAM_URL_RE.findall(dec):",
        "                    rc = clean_and_resolve_url(m, base_url)",
        "                    if rc:",
        "                        found.add(rc)",
        "        except Exception:",
        "            continue",
        "    return found",
        "",
        "def resolve_nested_m3u8_links(m3u8_url, max_depth=2, max_children=12):",
        "    nested = []",
        "    visited = {m3u8_url}",
        "    queue = [(m3u8_url, 0)]",
        "    while queue and len(nested) < max_children:",
        "        cur_url, depth = queue.pop(0)",
        "        if depth >= max_depth:",
        "            continue",
        "        try:",
        f"            req = urllib.request.Request(cur_url, headers={{{q}User-Agent{q}: DEFAULT_UA, {q}Accept{q}: {q}*/*{q}}})",
        "            with urllib.request.urlopen(req, timeout=6, context=SSL_CTX) as resp:",
        f"                txt = resp.read(262_144).decode({q}utf-8{q}, errors={q}ignore{q})",
        "        except Exception:",
        "            continue",
        "        for line in txt.splitlines():",
        "            s_line = line.strip()",
        f"            if not s_line or s_line.startswith({q}#{q}):",
        "                continue",
        "            resolved = clean_and_resolve_url(s_line, cur_url)",
        "            if not resolved or resolved in visited:",
        "                continue",
        "            visited.add(resolved)",
        "            if looks_like_stream_url(resolved):",
        "                nested.append(resolved)",
        "                if len(nested) >= max_children:",
        "                    break",
        f"                if {q}.m3u8{q} in resolved.lower().split({q}?{q})[0] and depth + 1 < max_depth:",
        "                    queue.append((resolved, depth + 1))",
        "    return nested",
        "",
        f"def auto_categorize(name, url={q}{q}):",
        f"    t = f{q}{{name}} {{url}}{q}.lower()",
        "    if DROP_LANG_RE.search(t):",
        "        return None",
        f"    path_low = url.lower().split({q}?{q})[0]",
        f"    if {q}.m3u{q} in path_low and not path_low.endswith(({q}.m3u8{q}, {q}.ts{q}, {q}.mpd{q})):",
        "        return None",
        f"    is_music = bool(re.search(r{q}\\b(music|song|gaan|mtv|vevo|sangeet|9xm|zing|vh1|4music|trace urban|clubland|box hits)\\b{q}, t))",
        f"    if SPORTS_RE.search(t): return {q}Sports{q}",
        f"    if KIDS_RE.search(t): return {q}Kids & Animation{q}",
        f"    if INFO_RE.search(t): return {q}Informative{q}",
        f"    if KOLKATA_MOVIE_RE.search(t): return {q}Kolkata Movies{q}",
        f"    if INDIA_BANGLA_RE.search(t): return {q}Bangla Music{q} if is_music else {q}Bangla (India){q}",
        f"    if BD_RE.search(t) or {q}jagobd{q} in t or {q}aynaott{q} in t: return {q}Bangla Music{q} if is_music else {q}Bangladesh{q}",
        f"    if HINDI_MOVIE_RE.search(t): return {q}Hindi Movies{q}",
        f"    if HINDI_RE.search(t): return {q}Hindi Music{q} if is_music else {q}India{q}",
        f"    if ENG_MOVIE_RE.search(t): return {q}English Movies{q}",
        f"    if ENG_MUSIC_RE.search(t): return {q}English Music{q}",
        f"    if re.search(r{q}\\b(bbc|cnn|cnbc|bloomberg|al jazeera|france 24|nhk|cgtn|cbs|nbc|abc|fox|itv|sky|comedy central|tlc|mtv|vh1)\\b{q}, t):",
        f"        return {q}English Music{q} if is_music else {q}English Entertainment{q}",
        f"    return {q}Unknown{q}",
        "",
        "def infer_channel_name(stream_url, fallback_idx):",
        "    try:",
        f"        path_parts = [p for p in urllib.parse.urlparse(stream_url).path.split({q}/{q}) if p]",
        "        for part in reversed(path_parts):",
        "            low = part.lower()",
        f"            if low in ({q}index.m3u8{q}, {q}playlist.m3u8{q}, {q}master.m3u8{q}, {q}live.m3u8{q}, {q}hls{q}, {q}live{q}, {q}stream{q}, {q}chunklist.m3u8{q}, {q}manifest.mpd{q}):",
        "                continue",
        f"            cleaned = re.sub(r{q}\\.(m3u8?|ts|mpd)${q}, {q}{q}, part, flags=re.I)",
        f"            cleaned = re.sub(r{q}([a-z])([A-Z]){q}, r{q}\\1 \\2{q}, cleaned)",
        f"            cleaned = re.sub(r{q}[-_]+{q}, {q} {q}, cleaned).strip()",
        "            if len(cleaned) >= 2 and not cleaned.isdigit():",
        "                return cleaned.title()",
        "    except Exception:",
        "        pass",
        f"    return f{q}Channel {{fallback_idx}}{q}",
        "",
        "def _open_stream_url(target_url, timeout=6.0, retries=1):",
        f"    headers = {{{q}User-Agent{q}: DEFAULT_UA, {q}Accept{q}: {q}*/*{q}}}",
        "    for attempt in range(retries + 1):",
        "        try:",
        "            req = urllib.request.Request(target_url, headers=headers)",
        "            resp = urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX)",
        f"            status = getattr(resp, {q}status{q}, None) or resp.getcode()",
        "            if status in (200, 206):",
        "                return resp",
        "            resp.close()",
        "        except urllib.error.HTTPError as e:",
        "            if e.code in (429, 500, 502, 503, 504) and attempt < retries:",
        "                time.sleep(0.6 * (attempt + 1))",
        "                continue",
        "            return None",
        "        except Exception:",
        "            if attempt < retries:",
        "                time.sleep(0.5 * (attempt + 1))",
        "                continue",
        "            return None",
        "    return None",
        "",
        "def _is_valid_media_chunk(chunk):",
        "    if not chunk or len(chunk) < 16:",
        "        return False",
        "    head_str = chunk[:256].lstrip().lower()",
        f"    if head_str.startswith((b{q}<!doctype{q}, b{q}<html{q}, b{q}<?xml{q}, b{q}<error{q}, b{q}{{{q})):",
        "        return False",
        "    if chunk[0] == 0x47:",
        "        return True",
        f"    if len(chunk) >= 8 and chunk[4:8] in (b{q}ftyp{q}, b{q}styp{q}, b{q}sidx{q}, b{q}moof{q}, b{q}moov{q}, b{q}mdat{q}):",
        "        return True",
        "    if chunk[0] == 0xFF and (chunk[1] & 0xF0) == 0xF0:",
        "        return True",
        f"    if chunk[:3] == b{q}ID3{q}:",
        "        return True",
        "    non_ascii = sum(1 for b in chunk[:512] if b >= 0x80 or b < 0x09)",
        "    return non_ascii >= 8",
        "",
        "def _check_segment_available(seg_url, timeout=4.0):",
        f"    if not seg_url or not seg_url.startswith(({q}http://{q}, {q}https://{q})):",
        "        return False",
        "    resp = _open_stream_url(seg_url, timeout=timeout, retries=1)",
        "    if not resp:",
        "        return False",
        "    try:",
        "        chunk = resp.read(4096)",
        "        return _is_valid_media_chunk(chunk)",
        "    except Exception:",
        "        return False",
        "    finally:",
        "        try:",
        "            resp.close()",
        "        except Exception:",
        "            pass",
        "",
        "def _extract_hls_entries(playlist_text, playlist_url):",
        "    variant_urls = []",
        "    segment_urls = []",
        "    lines = [ln.strip() for ln in playlist_text.splitlines() if ln.strip()]",
        "    expect_variant = False",
        "    expect_segment = False",
        "    for ln in lines:",
        f"        if ln.startswith({q}#{q}):",
        "            up = ln.upper()",
        f"            if up.startswith({q}#EXT-X-STREAM-INF{q}):",
        "                expect_variant = True",
        "                expect_segment = False",
        f"            elif up.startswith({q}#EXTINF{q}):",
        "                expect_segment = True",
        "                expect_variant = False",
        f"            elif up.startswith({q}#EXT-X-MAP:{q}):",
        f"                m_uri = re.search(r{q}URI=\\\"([^\\\"]+)\\\"{q}, ln, re.I)",
        "                if m_uri:",
        "                    init_u = clean_and_resolve_url(m_uri.group(1), playlist_url)",
        "                    if init_u and init_u not in segment_urls:",
        "                        segment_urls.append(init_u)",
        "            continue",
        "        resolved = clean_and_resolve_url(ln, playlist_url)",
        "        if not resolved:",
        "            expect_variant = False",
        "            expect_segment = False",
        "            continue",
        f"        path_low = resolved.lower().split({q}?{q})[0]",
        f"        if expect_variant or path_low.endswith({q}.m3u8{q}):",
        "            if resolved not in variant_urls:",
        "                variant_urls.append(resolved)",
        f"        elif expect_segment or not path_low.endswith({q}.m3u{q}):",
        "            if resolved not in segment_urls:",
        "                segment_urls.append(resolved)",
        "        expect_variant = False",
        "        expect_segment = False",
        "    return variant_urls, segment_urls",
        "",
        f"def _resolve_dash_template(template, rep_id={q}{q}, number=1, time_val=0, bandwidth={q}{q}):",
        f"    out = template.replace({q}$RepresentationID${q}, rep_id)",
        f"    out = out.replace({q}$Bandwidth${q}, str(bandwidth or {q}1000000{q}))",
        "    def _fmt_sub(match):",
        "        var_name = match.group(1)",
        "        width = int(match.group(2) or 1)",
        f"        val = number if var_name == {q}Number{q} else time_val",
        f"        return f{q}{{val:0{{width}}d}}{q}",
        f"    out = re.sub(r{q}\\$(Number|Time)(?:%0(\\d+)d)?\\${q}, _fmt_sub, out)",
        f"    out = out.replace({q}$${q}, {q}${q})",
        "    return out",
        "",
        "def _extract_dash_probe_segments(mpd_text, mpd_url):",
        "    probe_urls = []",
        "    try:",
        f"        xml_clean = re.sub(r{q}\\sxmlns(?:[:a-zA-Z0-9_-]+)?=\\\"[^\\\"]+\\\"{q}, {q}{q}, mpd_text, count=10)",
        "        root = ET.fromstring(xml_clean)",
        "    except Exception:",
        "        return probe_urls",
        "    mpd_base = mpd_url",
        f"    top_base_el = root.find({q}BaseURL{q})",
        f"    if top_base_el is not None and (top_base_el.text or {q}{q}).strip():",
        "        mpd_base = clean_and_resolve_url(top_base_el.text.strip(), mpd_url) or mpd_url",
        f"    for period in root.findall({q}.//Period{q}):",
        "        p_base = mpd_base",
        f"        p_base_el = period.find({q}BaseURL{q})",
        f"        if p_base_el is not None and (p_base_el.text or {q}{q}).strip():",
        "            p_base = clean_and_resolve_url(p_base_el.text.strip(), p_base) or p_base",
        f"        for aset in period.findall({q}.//AdaptationSet{q}):",
        "            a_base = p_base",
        f"            a_base_el = aset.find({q}BaseURL{q})",
        f"            if a_base_el is not None and (a_base_el.text or {q}{q}).strip():",
        "                a_base = clean_and_resolve_url(a_base_el.text.strip(), a_base) or a_base",
        f"            aset_tmpl = aset.find({q}SegmentTemplate{q})",
        f"            aset_slist = aset.find({q}SegmentList{q})",
        f"            for rep in aset.findall({q}.//Representation{q}):",
        f"                rep_id = (rep.attrib.get({q}id{q}) or {q}1{q}).strip()",
        f"                bw = (rep.attrib.get({q}bandwidth{q}) or {q}1000000{q}).strip()",
        "                r_base = a_base",
        f"                r_base_el = rep.find({q}BaseURL{q})",
        f"                if r_base_el is not None and (r_base_el.text or {q}{q}).strip():",
        "                    cand_r_base = clean_and_resolve_url(r_base_el.text.strip(), a_base)",
        "                    if cand_r_base:",
        "                        r_base = cand_r_base",
        f"                        if any(r_base.lower().split({q}?{q})[0].endswith(ext) for ext in ({q}.mp4{q}, {q}.m4s{q}, {q}.webm{q}, {q}.ts{q})):",
        "                            if r_base not in probe_urls:",
        "                                probe_urls.append(r_base)",
        f"                tmpl = rep.find({q}SegmentTemplate{q})",
        "                if tmpl is None:",
        "                    tmpl = aset_tmpl",
        "                if tmpl is not None:",
        f"                    start_num = int(tmpl.attrib.get({q}startNumber{q}) or 1)",
        "                    first_time = 0",
        f"                    s_node = tmpl.find({q}.//SegmentTimeline/S{q})",
        f"                    if s_node is not None and s_node.attrib.get({q}t{q}):",
        "                        first_time = int(s_node.attrib[\"t\"])",
        f"                    init_attr = (tmpl.attrib.get({q}initialization{q}) or {q}{q}).strip()",
        f"                    media_attr = (tmpl.attrib.get({q}media{q}) or {q}{q}).strip()",
        "                    if init_attr:",
        "                        init_rel = _resolve_dash_template(init_attr, rep_id=rep_id, number=start_num, time_val=first_time, bandwidth=bw)",
        "                        u_init = clean_and_resolve_url(init_rel, r_base)",
        "                        if u_init and u_init not in probe_urls:",
        "                            probe_urls.append(u_init)",
        "                    if media_attr:",
        "                        media_rel = _resolve_dash_template(media_attr, rep_id=rep_id, number=start_num, time_val=first_time, bandwidth=bw)",
        "                        u_media = clean_and_resolve_url(media_rel, r_base)",
        "                        if u_media and u_media not in probe_urls:",
        "                            probe_urls.append(u_media)",
        f"                slist = rep.find({q}SegmentList{q})",
        "                if slist is None:",
        "                    slist = aset_slist",
        "                if slist is not None:",
        f"                    init_el = slist.find({q}Initialization{q})",
        "                    if init_el is not None and init_el.attrib.get(\"sourceURL\"):",
        "                        u_init = clean_and_resolve_url(init_el.attrib[\"sourceURL\"], r_base)",
        "                        if u_init and u_init not in probe_urls:",
        "                            probe_urls.append(u_init)",
        f"                    for seg_el in slist.findall({q}SegmentURL{q})[:2]:",
        "                        if seg_el.attrib.get(\"media\"):",
        "                            u_seg = clean_and_resolve_url(seg_el.attrib[\"media\"], r_base)",
        "                            if u_seg and u_seg not in probe_urls:",
        "                                probe_urls.append(u_seg)",
        "                if len(probe_urls) >= 4:",
        "                    return probe_urls[:4]",
        "    return probe_urls[:4]",
        "",
        "def verify_stream_3step(stream_url, timeout=6.0):",
        f"    if not stream_url or not stream_url.startswith(({q}http://{q}, {q}https://{q})):",
        f"        return False, {q}invalid_url{q}",
        "    resp = _open_stream_url(stream_url, timeout=timeout, retries=1)",
        "    if not resp:",
        f"        return False, {q}http_unreachable{q}",
        "    try:",
        "        sample = resp.read(131072)",
        "    except Exception:",
        f"        return False, {q}read_error{q}",
        "    finally:",
        "        try:",
        "            resp.close()",
        "        except Exception:",
        "            pass",
        "    if not sample:",
        f"        return False, {q}empty_response{q}",
        "    if sample[0] == 0x47 and _is_valid_media_chunk(sample):",
        f"        return True, {q}verified_direct_ts{q}",
        f"    txt = sample.decode({q}utf-8{q}, errors={q}ignore{q})",
        "    low = txt.lower()",
        f"    if any(k in low for k in ({q}sample-aes{q}, {q}widevine{q}, {q}playready{q}, {q}cenc:default_kid{q})):",
        f"        return False, {q}drm_protected{q}",
        f"    if {q}<mpd{q} in low:",
        f"        if {q}type=\\\"static\\\"{q} in low or {q}type=\x27static\x27{q} in low:",
        f"            return False, {q}dash_static_vod{q}",
        "        dash_segments = _extract_dash_probe_segments(txt, stream_url)",
        "        if not dash_segments:",
        f"            return False, {q}dash_no_segment_url{q}",
        "        for seg_u in dash_segments[:3]:",
        "            if _check_segment_available(seg_u, timeout=4.0):",
        f"                return True, {q}verified_dash_segment{q}",
        f"        return False, {q}dash_segment_unavailable{q}",
        f"    if {q}#extm3u{q} in low:",
        f"        if {q}#ext-x-endlist{q} in low:",
        f"            return False, {q}hls_vod_endlist{q}",
        "        variant_urls, seg_urls = _extract_hls_entries(txt, stream_url)",
        "        if variant_urls and not seg_urls:",
        f"            last_variant_err = {q}hls_variant_unreachable{q}",
        "            for var_u in variant_urls[:2]:",
        "                v_resp = _open_stream_url(var_u, timeout=timeout, retries=1)",
        "                if not v_resp:",
        "                    continue",
        "                try:",
        "                    v_sample = v_resp.read(131072)",
        "                except Exception:",
        f"                    last_variant_err = {q}hls_variant_read_error{q}",
        "                    continue",
        "                finally:",
        "                    try:",
        "                        v_resp.close()",
        "                    except Exception:",
        "                        pass",
        f"                v_txt = v_sample.decode({q}utf-8{q}, errors={q}ignore{q})",
        "                v_low = v_txt.lower()",
        f"                if {q}#extm3u{q} not in v_low:",
        f"                    last_variant_err = {q}hls_variant_not_m3u8{q}",
        "                    continue",
        f"                if {q}#ext-x-endlist{q} in v_low:",
        f"                    last_variant_err = {q}hls_variant_vod{q}",
        "                    continue",
        f"                if any(k in v_low for k in ({q}sample-aes{q}, {q}widevine{q}, {q}playready{q})):",
        f"                    last_variant_err = {q}hls_variant_drm{q}",
        "                    continue",
        "                _, v_segs = _extract_hls_entries(v_txt, var_u)",
        "                if not v_segs:",
        f"                    last_variant_err = {q}hls_media_playlist_no_segments{q}",
        "                    continue",
        "                for s_u in v_segs[:2]:",
        "                    if _check_segment_available(s_u, timeout=4.0):",
        f"                        return True, {q}verified_hls_master_to_segment{q}",
        f"                last_variant_err = {q}hls_variant_segment_unavailable{q}",
        "            return False, last_variant_err",
        "        if seg_urls:",
        "            for s_u in seg_urls[:2]:",
        "                if _check_segment_available(s_u, timeout=4.0):",
        f"                    return True, {q}verified_hls_media_segment{q}",
        f"            return False, {q}hls_segment_unavailable{q}",
        f"        return False, {q}hls_no_playable_segments{q}",
        f"    return False, {q}not_valid_stream{q}",
        "",
        "def is_stream_playable_hls(stream_url, timeout=6.0):",
        "    ok, _reason = verify_stream_3step(stream_url, timeout=timeout)",
        "    return ok",
        "",
        "def extract_channels_from_endpoint(ep_url):",
        "    results = []",
        f"    body = {q}{q}",
        "    try:",
        f"        headers = {{{q}User-Agent{q}: DEFAULT_UA, {q}Accept{q}: {q}*/*{q}}}",
        "        req = urllib.request.Request(ep_url, headers=headers)",
        "        with urllib.request.urlopen(req, timeout=9, context=SSL_CTX) as resp:",
        f"            body = resp.read(1_500_000).decode({q}utf-8{q}, errors={q}ignore{q})",
        "    except urllib.error.HTTPError as e:",
        f"        return [], f{q}HTTP {{e.code}}{q}, body",
        "    except urllib.error.URLError as e:",
        f"        return [], f{q}net:{{str(e.reason)[:25]}}{q}, body",
        "    except Exception as e:",
        f"        return [], f{q}err:{{type(e).__name__}}{q}, body",
        f"    if not body: return [], {q}empty{q}, body",
        "    collected_urls = set()",
        "    extinf_meta = {}",
        f"    for ext_line, s_url in re.findall(r{q}(#EXTINF[^\\r\\n]+)[\\r\\n]+([^\\s\\r\\n]+){q}, body, re.I):",
        "        resolved_s = clean_and_resolve_url(s_url, ep_url)",
        "        if resolved_s and looks_like_stream_url(resolved_s):",
        "            collected_urls.add(resolved_s)",
        f"            ch_title = ext_line.rsplit({q},{q}, 1)[-1].strip() if {q},{q} in ext_line else {q}{q}",
        f"            gm = re.search(r{q}group-title=\\\"([^\\\"]*)\\\"{q}, ext_line, re.I)",
        f"            raw_grp = gm.group(1).strip() if gm else {q}{q}",
        "            extinf_meta[resolved_s] = (ch_title, raw_grp)",
        "    stripped = body.strip()",
        f"    if stripped.startswith(({q}{{{q}, {q}[{q})):",
        "        try:",
        "            parsed = json.loads(stripped)",
        "            extract_from_json_node(parsed, ep_url, collected_urls)",
        f"            blob = json.dumps(parsed).replace({q}{bs}{bs}/{q}, {q}/{q})",
        "            for m_url in STREAM_URL_RE.findall(blob) + ESCAPED_STREAM_RE.findall(blob):",
        "                rc = clean_and_resolve_url(m_url, ep_url)",
        "                if rc and looks_like_stream_url(rc):",
        "                    collected_urls.add(rc)",
        "            for j_val in JSON_STREAM_RE.findall(blob):",
        "                rc = clean_and_resolve_url(j_val, ep_url)",
        "                if rc and looks_like_stream_url(rc):",
        "                    collected_urls.add(rc)",
        "        except Exception:",
        "            pass",
        "    for m_url in STREAM_URL_RE.findall(body) + ESCAPED_STREAM_RE.findall(body):",
        "        rc = clean_and_resolve_url(m_url, ep_url)",
        "        if rc and looks_like_stream_url(rc):",
        "            collected_urls.add(rc)",
        "    collected_urls.update(extract_base64_urls(body, ep_url))",
        f"    nested_seeds = [u for u in list(collected_urls) if {q}.m3u8{q} in u.lower().split({q}?{q})[0]][:5]",
        "    for n_seed in nested_seeds:",
        "        for child_u in resolve_nested_m3u8_links(n_seed):",
        "            collected_urls.add(child_u)",
        "    for idx, u_val in enumerate(sorted(collected_urls), 1):",
        f"        ch_title, raw_grp = extinf_meta.get(u_val, ({q}{q}, {q}{q}))",
        "        nm = ch_title or infer_channel_name(u_val, idx)",
        f"        grp = auto_categorize(f{q}{{nm}} {{raw_grp}}{q}, u_val)",
        "        if grp:",
        f"            results.append({{{q}name{q}: nm, {q}url{q}: u_val, {q}group{q}: grp, {q}source_endpoint{q}: ep_url}})",
        f"    if not results: return [], {q}no_stream_found{q}, body",
        "    return results, None, body",
        "",
        "def main():",
        f"    log(f{q}[SynthScraper V9] Collecting channels from {{len(LEARNED_SCRAPE_ENDPOINTS)}} learned endpoints...{q})",
        "    raw_candidates = []",
        "    seen_u = set()",
        "    err_counter = Counter()",
        "    working_endpoints = 0",
        "    ep_raw_counts = Counter()",
        "    ep_bodies = {}",
        "    with ThreadPoolExecutor(max_workers=8) as pool:",
        "        futures = {pool.submit(extract_channels_from_endpoint, ep): ep for ep in LEARNED_SCRAPE_ENDPOINTS}",
        "        for fut in as_completed(futures):",
        "            ep = futures[fut]",
        "            try:",
        "                items, err_reason, body_txt = fut.result()",
        "            except Exception as exc:",
        "                err_counter[type(exc).__name__] += 1",
        f"                _update_endpoint_db(ep, {q}{q}, 0, 0, False)",
        "                continue",
        "            ep_bodies[ep] = body_txt",
        "            if err_reason:",
        "                err_counter[err_reason] += 1",
        "                _update_endpoint_db(ep, body_txt, 0, 0, False)",
        "            elif items:",
        "                working_endpoints += 1",
        "                ep_raw_counts[ep] = len(items)",
        "                for item in items:",
        f"                    u = item[{q}url{q}]",
        "                    if u not in seen_u:",
        "                        seen_u.add(u)",
        "                        raw_candidates.append(item)",
        "    verified_channels = []",
        "    unverified_channels = []",
        "    verify_stats = Counter()",
        "    ep_verified_counts = Counter()",
        "    batch_sz = 400",
        "    for b_idx in range(0, len(raw_candidates), batch_sz):",
        "        batch_slice = raw_candidates[b_idx:b_idx + batch_sz]",
        "        with ThreadPoolExecutor(max_workers=12) as vpool:",
        f"            vfut = {{vpool.submit(verify_stream_3step, ch[{q}url{q}]): ch for ch in batch_slice}}",
        "            for fut in as_completed(vfut):",
        "                ch_rec = dict(vfut[fut])",
        "                try:",
        "                    ok, v_reason = fut.result()",
        "                except Exception as exc:",
        "                    ok, v_reason = False, f'worker_error:{type(exc).__name__}'",
        "                verify_stats[v_reason] += 1",
        f"                src_ep = ch_rec.get({q}source_endpoint{q}, {q}{q})",
        "                if ok:",
        f"                    ch_rec[{q}verification_status{q}] = {q}VERIFIED{q}",
        f"                    ch_rec[{q}verification_detail{q}] = v_reason",
        "                    verified_channels.append(ch_rec)",
        "                    if src_ep:",
        "                        ep_verified_counts[src_ep] += 1",
        "                else:",
        f"                    ch_rec[{q}verification_status{q}] = {q}UNVERIFIED{q}",
        f"                    ch_rec[{q}verification_detail{q}] = v_reason",
        "                    unverified_channels.append(ch_rec)",
        "    revived_cnt = 0",
        "    for ep in LEARNED_SCRAPE_ENDPOINTS:",
        "        if ep in ep_raw_counts:",
        f"            revived_cnt += _update_endpoint_db(ep, ep_bodies.get(ep, {q}{q}), ep_raw_counts[ep], ep_verified_counts[ep], True)",
        "    final_list = verified_channels",
        "    metrics_3tier = {",
        f"        {q}1_sources_or_endpoints_discovered{q}: len(LEARNED_SCRAPE_ENDPOINTS),",
        f"        {q}2_stream_urls_extracted{q}: len(raw_candidates),",
        f"        {q}3_verified_playable_streams{q}: len(verified_channels),",
        "    }",
        "    OUT_SYNTH_JSON.write_text(",
        "        json.dumps(",
        "            {",
        f"                {q}updated_at{q}: time.strftime({q}%Y-%m-%d %H:%M:%S UTC{q}, time.gmtime()),",
        f"                {q}metrics_3tier{q}: metrics_3tier,",
        f"                {q}working_endpoints{q}: working_endpoints,",
        f"                {q}total_endpoints{q}: len(LEARNED_SCRAPE_ENDPOINTS),",
        f"                {q}raw_urls_extracted{q}: len(raw_candidates),",
        f"                {q}verified_playable{q}: len(verified_channels),",
        f"                {q}revived_endpoints{q}: revived_cnt,",
        f"                {q}unverified_count{q}: len(unverified_channels),",
        f"                {q}verification_breakdown{q}: dict(verify_stats.most_common()),",
        f"                {q}total{q}: len(final_list),",
        f"                {q}errors{q}: dict(err_counter.most_common(6)),",
        f"                {q}channels{q}: final_list,",
        f"                {q}unverified_channels{q}: unverified_channels[:1500],",
        "            },",
        "            indent=2,",
        "        ),",
        f"        encoding={q}utf-8{q},",
        "    )",
        f"    m3u_lines = [{q}#EXTM3U{q}]",
        "    for ch in final_list:",
        f"        safe_name = ch[{q}name{q}].replace({q}{bs}n{q}, {q} {q}).replace({q},{q}, {q} {q}).strip()",
        f"        grp_name = ch.get({q}group{q}) or {q}English Entertainment{q}",
        f"        m3u_lines.append(f{q}#EXTINF:-1 tvg-name=\\\"{{safe_name}}\\\" group-title=\\\"{{grp_name}}\\\",{{safe_name}}{q})",
        f"        m3u_lines.append(ch[{q}url{q}])",
        f"    OUT_SYNTH_M3U.write_text({q}{bs}n{q}.join(m3u_lines) + {q}{bs}n{q}, encoding={q}utf-8{q})",
        f"    err_summary = {q}, {q}.join(f{q}{{k}}:{{v}}{q} for k, v in err_counter.most_common(5)) or {q}none{q}",
        "    log(",
        f"        f{q}[SynthScraper V9] 1.Endpoints={{len(LEARNED_SCRAPE_ENDPOINTS)}} (Working={{working_endpoints}}, Revived={{revived_cnt}}) | {q}",
        f"        f{q}2.StreamURLs={{len(raw_candidates)}} | 3.PlayableVerified={{len(verified_channels)}} | {q}",
        f"        f{q}Saved {{len(final_list)}} categorized channels to {{OUT_SYNTH_M3U}} | Errors: {{err_summary}}{q}",
        "    )",
        f"if __name__ == {q}__main__{q}:",
        "    main()",
        "",
    ]
    synth_code = nl.join(lines)
    compile(synth_code, "synthesized_channel_scraper.py", "exec")
    OUT_SCRAPER_PY.write_text(synth_code, encoding="utf-8")
    return synth_code


def load_previous_learnings(store):
    prev_endpoints = store.get_all_historical_endpoints(limit=120)
    prev_techniques = {}
    prev_scripts = []
    if OUT_REPORT_JSON.exists():
        try:
            old_rep = json.loads(OUT_REPORT_JSON.read_text(encoding="utf-8"))
            for ep in old_rep.get("learned_endpoints", []):
                if is_script_source_endpoint(ep) and ep not in prev_endpoints:
                    prev_endpoints.append(ep)
            prev_techniques = old_rep.get("learned_techniques") or {}
            prev_scripts = old_rep.get("scripts") or []
        except Exception:
            pass
    return prev_endpoints, prev_techniques, prev_scripts


def main():
    load_request_cache()
    store = EndpointIntelligenceStore(ENDPOINT_DB_PATH)
    slot_idx = get_current_slot_idx()
    gh_pause = {"until": 0.0, "streak": 0}
    log(
        f"[ScriptBuilder V5 Slot {slot_idx + 1}/{TOTAL_SLOTS}] "
        "Collecting scraper scripts from GitHub, GitLab, Codeberg, and discovered repos..."
    )

    gh_scripts = collect_scripts_from_github(slot_idx, gh_pause)
    alt_scripts = collect_scripts_from_gitlab_and_codeberg(slot_idx)
    disc_scripts = collect_scripts_from_discovered_repos(slot_idx, gh_pause)

    seen_urls = set()
    all_scripts = []
    for sc in gh_scripts + alt_scripts + disc_scripts:
        if sc["url"] not in seen_urls:
            seen_urls.add(sc["url"])
            all_scripts.append(sc)

    analyzed_meta, fresh_endpoints, fresh_techniques, user_agents = analyze_scripts(all_scripts)
    newly_registered = store.register_endpoints(fresh_endpoints)

    prev_endpoints, prev_techniques, prev_scripts = load_previous_learnings(store)
    ranked_endpoints = store.select_ranked_endpoints(limit=60, revival_hours=24)

    merged_endpoints = list(dict.fromkeys(ranked_endpoints + fresh_endpoints + prev_endpoints))[:60]
    store.register_endpoints(merged_endpoints)

    merged_techniques = Counter(prev_techniques)
    merged_techniques.update(fresh_techniques)

    final_scripts_meta = analyzed_meta if analyzed_meta else prev_scripts
    synth_code = build_synthesized_scraper(merged_endpoints, dict(merged_techniques), user_agents)

    alt_raw_playlists = extract_raw_playlists_from_alt_repos(slot_idx)
    if alt_raw_playlists and DISCOVERED_JSON.exists():
        try:
            d_obj = json.loads(DISCOVERED_JSON.read_text(encoding="utf-8"))
            prev_up = d_obj.get("all_upstream_sources") or []
            d_obj["all_upstream_sources"] = list(dict.fromkeys(alt_raw_playlists + prev_up))[-5000:]
            DISCOVERED_JSON.write_text(json.dumps(d_obj, indent=2), encoding="utf-8")
            log(f"[AltRawPlaylists] Added {len(alt_raw_playlists)} GitLab/Codeberg raw playlist candidates.")
        except Exception:
            pass

    save_request_cache()
    summary_counts = store.get_counts_summary()
    store.record_telemetry(
        sources_discovered=summary_counts["sources_discovered_total"],
        stream_urls_extracted=summary_counts["stream_urls_extracted_latest"],
        verified_playable_streams=summary_counts["verified_playable_streams_latest"],
        revived_endpoints=0,
    )

    metrics_3tier = {
        "1_sources_or_endpoints_discovered": summary_counts["sources_discovered_total"],
        "2_stream_urls_extracted": summary_counts["stream_urls_extracted_latest"],
        "3_verified_playable_streams": summary_counts["verified_playable_streams_latest"],
    }

    report = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "slot": f"{slot_idx + 1}/{TOTAL_SLOTS}",
        "fresh_scripts_this_run": len(all_scripts),
        "newly_registered_endpoints": newly_registered,
        "metrics_3tier": metrics_3tier,
        "endpoint_health_summary": summary_counts,
        "request_budget": MAX_HTTP_REQUESTS,
        "request_stats": dict(REQUEST_STATS),
        "cache_entries": len(REQUEST_CACHE),
        "total_scripts_analyzed": len(final_scripts_meta),
        "learned_techniques": dict(merged_techniques),
        "learned_endpoints_count": len(merged_endpoints),
        "learned_endpoints": merged_endpoints,
        "scripts": final_scripts_meta,
    }
    OUT_REPORT_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")

    Path("synthesized_channel_scraper_full.txt").write_text(synth_code, encoding="utf-8")
    advance_and_save_slot_state(slot_idx)
    log(
        "[RequestStats] network={}/{} cache_hits={} budget_skips={} http_errors={}".format(
            REQUEST_STATS["network_requests"],
            MAX_HTTP_REQUESTS,
            REQUEST_STATS["cache_hits"],
            REQUEST_STATS["budget_skips"],
            REQUEST_STATS["http_errors"],
        )
    )
    log(
        f"[ScriptBuilder V5] 1.Endpoints={metrics_3tier['1_sources_or_endpoints_discovered']} "
        f"(+{newly_registered} new, Healthy={summary_counts['healthy_sources_count']}, Dead={summary_counts['dead_sources_count']}) | "
        f"2.StreamURLs={metrics_3tier['2_stream_urls_extracted']} | "
        f"3.PlayableVerified={metrics_3tier['3_verified_playable_streams']}"
    )


if __name__ == "__main__":
    main()
