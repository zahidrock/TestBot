"""
Script-Only Harvester & Autonomous Scraper Builder (V5.4 - Validated M3U & Run-ID Sync)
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
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from pathlib import Path

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ENABLE_GITHUB_API = os.getenv("ENABLE_GITHUB_API", "1").strip().lower() in ("1", "true", "yes")

OUT_REPORT_JSON = Path("analyzed_scripts_report.json")
OUT_SCRAPER_PY = Path("synthesized_channel_scraper.py")
OUT_M3U_PATH = Path("synthesized_channels.m3u")
OUT_META_JSON = Path("synthesized_channels_meta.json")
OUT_ALT_META_JSON = Path("synthesized_channels.json")
OUT_BACKUP_M3U = Path("synthesized_channels.last_good.m3u")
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
    "iptv api json scraper python", "ott live tv api m3u8 python", "bangla tv m3u8 api python",
    "bdix iptv api scraper python", "xtream iptv api python", "m3u8 scraper python",
    "iptv m3u python", "live tv scraper api", "m3u playlist generator python",
    "hls m3u8 parser python", "iptv checker python", "bangladesh live tv m3u8",
    "somoy tv jamuna tv ekattor tv m3u8", "channel 24 independent tv rtv deepto tv m3u8",
]

SCRIPT_FILENAMES = (
    "main.py", "scraper.py", "scrape.py", "iptv.py", "collector.py",
    "fetch.py", "update.py", "bot.py", "app.py", "tv.py", "m3u.py",
    "playlist.py", "run.py", "discover.py", "harvest.py", "index.js",
    "scraper.js", "server.js", "app.js",
)

EXCLUDED_DOMAINS = (
    "github.com", "api.github.com", "raw.githubusercontent.com",
    "gitlab.com", "codeberg.org", "pypi.org", "npmjs.com",
    "stackoverflow.com", "youtube.com", "youtu.be", "t.me",
    "telegram.me", "discord.com", "discord.gg", "example.com",
    "localhost", "127.0.0.1", "w3.org", "schema.org",
    "epgshare.online", "xmltv",
)

PLAYLIST_LIKE_SUFFIXES = (".m3u", ".m3u8", ".pls", ".xspf")

API_OTT_HINTS = (
    "/api/", "/v1/", "/v2/", "/v3/", "json", "ott", "channel",
    "channels", "live", "stream", "streams", "m3u8", "xtream",
    "ayna", "jago", "bdix", "bangla",
)


def log(msg):
    print(msg, flush=True)


def resolve_synth_run_id():
    for env_key in ("SYNTH_RUN_ID", "PIPELINE_RUN_ID"):
        val = (os.getenv(env_key) or "").strip()
        if val:
            return val
    gh_run = (os.getenv("GITHUB_RUN_ID") or "").strip()
    gh_att = (os.getenv("GITHUB_RUN_ATTEMPT") or "").strip()
    if gh_run:
        return f"{gh_run}_{gh_att}" if gh_att else gh_run
    return f"synth_{int(time.time())}"


def atomic_write_text(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(path)


SYNTH_SCRAPER_TEMPLATE = '''import hashlib
import json
import os
import re
import sqlite3
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from pathlib import Path

DEFAULT_UA = __DEFAULT_UA_JSON__
LEARNED_SCRAPE_ENDPOINTS = __ENDPOINTS_JSON__
ENDPOINT_DB_PATH = Path("endpoint_intelligence_db.sqlite")
OUT_M3U_PATH = Path("synthesized_channels.m3u")
OUT_META_JSON = Path("synthesized_channels_meta.json")
OUT_ALT_META_JSON = Path("synthesized_channels.json")
OUT_BACKUP_M3U = Path("synthesized_channels.last_good.m3u")
OUT_STREAMS_TXT = Path("synthesized_verified_streams.txt")

MAX_WORKERS = max(4, min(20, int(os.getenv("SCRAPER_MAX_WORKERS", "12"))))
REQUEST_TIMEOUT = max(5, min(20, int(os.getenv("SCRAPER_TIMEOUT", "10"))))
REVIVAL_COOLDOWN_HOURS = max(6, min(168, int(os.getenv("SCRAPER_REVIVAL_HOURS", "24"))))

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

BLOCKED_DOMAINS = (
    "github.com", "api.github.com", "raw.githubusercontent.com",
    "gitlab.com", "codeberg.org", "pypi.org", "npmjs.com",
    "example.com", "localhost", "127.0.0.1", "w3.org", "schema.org",
)
STREAM_URL_RE = re.compile(r"https?://[a-zA-Z0-9._~:/?#\\[\\]@!$&\\\'()*+,;=-]+")


def log(msg):
    print(msg, flush=True)


def resolve_run_id():
    for k in ("SYNTH_RUN_ID", "PIPELINE_RUN_ID"):
        v = (os.getenv(k) or "").strip()
        if v:
            return v
    gh_r = (os.getenv("GITHUB_RUN_ID") or "").strip()
    gh_a = (os.getenv("GITHUB_RUN_ATTEMPT") or "").strip()
    if gh_r:
        return f"{gh_r}_{gh_a}" if gh_a else gh_r
    return f"synth_{int(time.time())}"


def atomic_write(path, content):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(path)


class EndpointDB:
    def __init__(self, db_path=ENDPOINT_DB_PATH):
        self.db_path = Path(db_path)
        self.lock = threading.Lock()
        self.conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init_db()

    def _init_db(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS learned_endpoints (url TEXT PRIMARY KEY, domain TEXT, content_hash TEXT, status TEXT DEFAULT 'ACTIVE', score REAL DEFAULT 50.0, last_raw_urls_count INTEGER DEFAULT 0, last_verified_count INTEGER DEFAULT 0, consecutive_failures INTEGER DEFAULT 0, discovered_at TEXT, last_checked_at TEXT, last_alive_at TEXT)")
            cur.execute("CREATE TABLE IF NOT EXISTS telemetry_runs (id INTEGER PRIMARY KEY AUTOINCREMENT, recorded_at TEXT, sources_discovered INTEGER, stream_urls_extracted INTEGER, verified_playable_streams INTEGER, revived_endpoints INTEGER)")
            self.conn.commit()

    def seed_endpoints(self, urls):
        now = datetime.now(timezone.utc).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            for u in urls:
                if not u:
                    continue
                dom = urllib.parse.urlparse(u).netloc.lower()
                cur.execute("INSERT OR IGNORE INTO learned_endpoints (url, domain, status, score, discovered_at, last_checked_at) VALUES (?, ?, 'ACTIVE', 50.0, ?, ?)", (u, dom, now, now))
            self.conn.commit()

    def get_candidates(self, limit=60):
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=REVIVAL_COOLDOWN_HOURS)).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("SELECT url, status, consecutive_failures FROM learned_endpoints WHERE status IN ('ACTIVE', 'REVIVED') OR (status = 'DEAD' AND (last_checked_at IS NULL OR last_checked_at < ?)) ORDER BY CASE status WHEN 'REVIVED' THEN 1 WHEN 'ACTIVE' THEN 2 ELSE 3 END, score DESC, last_verified_count DESC LIMIT ?", (cutoff, limit))
            return [dict(r) for r in cur.fetchall()]

    def update_result(self, url, raw_count, verified_count, content_hash, was_dead):
        now = datetime.now(timezone.utc).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("SELECT status, score, consecutive_failures FROM learned_endpoints WHERE url = ?", (url,))
            row = cur.fetchone()
            prev_score = float(row["score"]) if row and row["score"] is not None else 50.0
            prev_fails = int(row["consecutive_failures"]) if row and row["consecutive_failures"] is not None else 0
            revived = False
            if verified_count > 0 or raw_count > 0:
                new_score = min(100.0, prev_score + min(25.0, 5.0 + verified_count * 2.0 + raw_count * 0.5))
                new_status = "REVIVED" if was_dead else "ACTIVE"
                if was_dead:
                    revived = True
                cur.execute("UPDATE learned_endpoints SET content_hash = ?, status = ?, score = ?, last_raw_urls_count = ?, last_verified_count = ?, consecutive_failures = 0, last_checked_at = ?, last_alive_at = ? WHERE url = ?", (content_hash, new_status, new_score, raw_count, verified_count, now, now, url))
            else:
                new_fails = prev_fails + 1
                new_score = max(0.0, prev_score - 12.0)
                new_status = "DEAD" if (new_fails >= 2 or new_score <= 15.0) else "ACTIVE"
                cur.execute("UPDATE learned_endpoints SET status = ?, score = ?, last_raw_urls_count = 0, last_verified_count = 0, consecutive_failures = ?, last_checked_at = ? WHERE url = ?", (new_status, new_score, new_fails, now, url))
            self.conn.commit()
            return revived

    def record_run(self, discovered_total, raw_total, verified_total, revived_total):
        now = datetime.now(timezone.utc).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("INSERT INTO telemetry_runs (recorded_at, sources_discovered, stream_urls_extracted, verified_playable_streams, revived_endpoints) VALUES (?, ?, ?, ?, ?)", (now, discovered_total, raw_total, verified_total, revived_total))
            self.conn.commit()

    def summary(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints")
            total_src = int(cur.fetchone()["c"])
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints WHERE status IN ('ACTIVE', 'REVIVED')")
            healthy_src = int(cur.fetchone()["c"])
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints WHERE status = 'DEAD'")
            dead_src = int(cur.fetchone()["c"])
            cur.execute("SELECT COALESCE(SUM(last_raw_urls_count), 0) AS s FROM learned_endpoints")
            raw_sum = int(cur.fetchone()["s"])
            cur.execute("SELECT COALESCE(SUM(last_verified_count), 0) AS s FROM learned_endpoints")
            ver_sum = int(cur.fetchone()["s"])
        return {"sources_discovered_total": total_src, "healthy_sources_count": healthy_src, "dead_sources_count": dead_src, "stream_urls_extracted_latest": raw_sum, "verified_playable_streams_latest": ver_sum}

    def close(self):
        with self.lock:
            self.conn.close()


def fetch_text(url, timeout=REQUEST_TIMEOUT):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": DEFAULT_UA})
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            return resp.read(1_000_000).decode("utf-8", errors="ignore")
    except Exception:
        return ""


def _infer_category(name_or_url):
    low = (name_or_url or "").lower()
    if any(k in low for k in ("bangla", "bd", "somoy", "jamuna", "ekattor", "channel 24", "rtv", "deepto", "atn", "ntv", "jalsha", "zee bangla")):
        return "Bangla"
    if any(k in low for k in ("sport", "cricket", "football", "t sports", "espn")):
        return "Sports"
    if any(k in low for k in ("news", "24", "tv")):
        return "News & TV"
    return "General"


def _clean_channel_name(url, idx):
    parsed = urllib.parse.urlparse(url)
    path_parts = [p for p in parsed.path.split("/") if p and not p.endswith((".m3u8", ".ts", ".m3u"))]
    raw_label = path_parts[-1] if path_parts else (parsed.netloc or f"Channel {idx}")
    cleaned = re.sub(r"[-_+]+", " ", urllib.parse.unquote(raw_label)).strip()
    return cleaned.title() if cleaned else f"Synthesized Channel {idx}"


def _collect_json_entries(obj, out, fallback_name=""):
    if isinstance(obj, str):
        if obj.startswith(("http://", "https://")):
            out.append({"name": fallback_name, "url": obj})
    elif isinstance(obj, dict):
        name_val = str(obj.get("name") or obj.get("title") or obj.get("channel_name") or fallback_name or "").strip()
        for k, v in obj.items():
            if isinstance(v, str) and v.startswith(("http://", "https://")) and any(h in k.lower() for h in ("url", "stream", "link", "m3u", "play", "src")):
                out.append({"name": name_val, "url": v})
            else:
                _collect_json_entries(v, out, fallback_name=name_val)
    elif isinstance(obj, list):
        for item in obj:
            _collect_json_entries(item, out, fallback_name=fallback_name)


def extract_stream_entries(text, source_url):
    if not text:
        return []
    entries = []
    m3u_name_map = {}
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith("#EXTINF:"):
            ch_title = ln.split(",", 1)[1].strip() if "," in ln else ""
            for nxt in lines[i + 1 : i + 4]:
                nxt_s = nxt.strip()
                if nxt_s.startswith(("http://", "https://")):
                    m3u_name_map[nxt_s] = ch_title
                    break
    raw_items = [{"name": m3u_name_map.get(m, ""), "url": m} for m in STREAM_URL_RE.findall(text)]
    stripped = text.strip()
    if stripped.startswith(("{", "[")):
        try:
            parsed = json.loads(stripped)
            _collect_json_entries(parsed, raw_items)
        except Exception:
            pass
    seen = set()
    for item in raw_items:
        u = (item.get("url") or "").strip().rstrip('.,;"\')]}> ')
        low = u.lower()
        if not u.startswith(("http://", "https://")):
            continue
        if any(b in low for b in BLOCKED_DOMAINS):
            continue
        if (".m3u8" in low or ".ts" in low or "/live/" in low or "/hls/" in low or "stream" in low) and u not in seen:
            seen.add(u)
            ch_idx = len(entries) + 1
            ch_name = (item.get("name") or "").strip() or _clean_channel_name(u, ch_idx)
            entries.append({"name": ch_name, "url": u, "category": _infer_category(f"{ch_name} {u}"), "source": source_url})
    return entries


def probe_stream(url, timeout=5):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": DEFAULT_UA})
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            head = resp.read(512).decode("utf-8", errors="ignore")
            return resp.status in (200, 206) and ("#extm3u" in head.lower() or len(head) > 0)
    except Exception:
        return False


def process_endpoint(db, item):
    url = item["url"]
    was_dead = (item.get("status") == "DEAD")
    txt = fetch_text(url)
    c_hash = hashlib.sha256(txt.encode("utf-8", errors="ignore")).hexdigest()[:16] if txt else ""
    raw_entries = extract_stream_entries(txt, url)
    verified_entries = []
    for ent in raw_entries[:8]:
        if probe_stream(ent["url"]):
            verified_entries.append(ent)
    revived = db.update_result(url, len(raw_entries), len(verified_entries), c_hash, was_dead)
    return {"endpoint": url, "raw_count": len(raw_entries), "verified_count": len(verified_entries), "revived": revived, "verified_entries": verified_entries}


def build_m3u_content(entries, synth_run_id, generated_ts):
    out_lines = [
        "#EXTM3U",
        f"#EXT-X-RUN-ID:{synth_run_id}",
        f"#SYNTH_RUN_ID:{synth_run_id}",
        f"#GENERATED_TS:{generated_ts}",
    ]
    for e in entries:
        safe_name = e["name"].replace('"', "").replace("\r", " ").replace("\n", " ").strip() or "Stream"
        safe_cat = e["category"].replace('"', "").replace("\r", " ").replace("\n", " ").strip() or "General"
        safe_src = e["source"].replace('"', "").replace("\r", " ").replace("\n", " ").strip()
        out_lines.append(f'#EXTINF:-1 tvg-name="{safe_name}" group-title="{safe_cat}" source="{safe_src}",{safe_name}')
        out_lines.append(e["url"])
    return "\n".join(out_lines) + "\n"


def validate_m3u_output(m3u_text, expected_run_id):
    if not m3u_text or not isinstance(m3u_text, str):
        return False, "empty_m3u_text"
    lines = [ln.strip() for ln in m3u_text.splitlines() if ln.strip()]
    if not lines or lines[0] != "#EXTM3U":
        return False, "missing_extm3u_header"
    if f"#SYNTH_RUN_ID:{expected_run_id}" not in lines and f"#EXT-X-RUN-ID:{expected_run_id}" not in lines:
        return False, "run_id_mismatch"
    stream_urls = [ln for ln in lines if ln.startswith(("http://", "https://"))]
    if not stream_urls:
        return False, "no_verified_stream_urls"
    return True, "ok"


def write_validated_outputs(verified_entries, synth_run_id, generated_ts):
    if not verified_entries:
        return False, "no_verified_entries"
    m3u_content = build_m3u_content(verified_entries, synth_run_id, generated_ts)
    is_valid, reason = validate_m3u_output(m3u_content, synth_run_id)
    if not is_valid:
        return False, reason
    atomic_write(OUT_M3U_PATH, m3u_content)
    atomic_write(OUT_BACKUP_M3U, m3u_content)
    atomic_write(OUT_STREAMS_TXT, "\n".join(e["url"] for e in verified_entries) + "\n")
    meta_payload = {
        "run_id": synth_run_id,
        "synth_run_id": synth_run_id,
        "generated_ts": generated_ts,
        "generated_at_utc": datetime.fromtimestamp(generated_ts, tz=timezone.utc).isoformat(),
        "output_m3u": str(OUT_M3U_PATH),
        "verified_count": len(verified_entries),
        "channel_count": len(verified_entries),
        "valid": True,
        "channels": verified_entries,
    }
    serialized = json.dumps(meta_payload, indent=2, ensure_ascii=False)
    atomic_write(OUT_META_JSON, serialized)
    atomic_write(OUT_ALT_META_JSON, serialized)
    return True, "ok"


def main():
    synth_run_id = resolve_run_id()
    generated_ts = round(time.time(), 3)
    db = EndpointDB(ENDPOINT_DB_PATH)
    try:
        db.seed_endpoints(LEARNED_SCRAPE_ENDPOINTS)
        candidates = db.get_candidates(limit=60)
        all_verified = []
        seen_urls = set()
        revived_count = 0
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futs = [pool.submit(process_endpoint, db, c) for c in candidates]
            for fut in as_completed(futs):
                res = fut.result()
                if res["revived"]:
                    revived_count += 1
                for ent in res["verified_entries"]:
                    if ent["url"] not in seen_urls:
                        seen_urls.add(ent["url"])
                        all_verified.append(ent)
        summ = db.summary()
        db.record_run(summ["sources_discovered_total"], summ["stream_urls_extracted_latest"], len(all_verified), revived_count)
        ok, reason = write_validated_outputs(all_verified, synth_run_id, generated_ts)
        if not ok:
            if OUT_BACKUP_M3U.exists() and not OUT_M3U_PATH.exists():
                atomic_write(OUT_M3U_PATH, OUT_BACKUP_M3U.read_text(encoding="utf-8"))
            fail_meta = {
                "run_id": synth_run_id,
                "synth_run_id": synth_run_id,
                "generated_ts": generated_ts,
                "generated_at_utc": datetime.fromtimestamp(generated_ts, tz=timezone.utc).isoformat(),
                "output_m3u": str(OUT_M3U_PATH),
                "verified_count": 0,
                "channel_count": 0,
                "valid": False,
                "reason": reason,
                "preserved_existing_m3u": OUT_M3U_PATH.exists(),
            }
            serialized_fail = json.dumps(fail_meta, indent=2)
            atomic_write(OUT_META_JSON, serialized_fail)
            atomic_write(OUT_ALT_META_JSON, serialized_fail)
            ex_m3u = OUT_M3U_PATH.exists()
            log(f"[SynthesizedScraper] Run={synth_run_id} | Skipped/Preserved ({reason}) | ExistingM3U={ex_m3u}")
            return
        ver_cnt = len(all_verified)
        h_cnt = summ["healthy_sources_count"]
        t_cnt = summ["sources_discovered_total"]
        log(f"[SynthesizedScraper] Run={synth_run_id} | M3U={OUT_M3U_PATH} | Verified={ver_cnt} | Revived={revived_count} | Healthy={h_cnt}/{t_cnt}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
'''


class EndpointIntelligenceStore:
    def __init__(self, db_path=ENDPOINT_DB_PATH):
        self.db_path = Path(db_path)
        self.lock = threading.Lock()
        self.conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS learned_endpoints (url TEXT PRIMARY KEY, domain TEXT, content_hash TEXT, status TEXT DEFAULT 'ACTIVE', score REAL DEFAULT 50.0, last_raw_urls_count INTEGER DEFAULT 0, last_verified_count INTEGER DEFAULT 0, consecutive_failures INTEGER DEFAULT 0, discovered_at TEXT, last_checked_at TEXT, last_alive_at TEXT)")
            cur.execute("CREATE TABLE IF NOT EXISTS telemetry_runs (id INTEGER PRIMARY KEY AUTOINCREMENT, recorded_at TEXT, sources_discovered INTEGER, stream_urls_extracted INTEGER, verified_playable_streams INTEGER, revived_endpoints INTEGER)")
            self.conn.commit()

    def register_endpoints(self, urls, initial_score=50.0):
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
                    cur.execute("INSERT INTO learned_endpoints (url, domain, status, score, discovered_at, last_checked_at) VALUES (?, ?, 'ACTIVE', ?, ?, ?)", (u, domain, float(initial_score), now, now))
                    added += 1
            self.conn.commit()
        return added

    def select_ranked_endpoints(self, limit=60, revival_hours=24):
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=revival_hours)).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("SELECT url FROM learned_endpoints WHERE status IN ('ACTIVE', 'REVIVED') OR (status = 'DEAD' AND (last_checked_at IS NULL OR last_checked_at < ?)) ORDER BY CASE status WHEN 'REVIVED' THEN 1 WHEN 'ACTIVE' THEN 2 ELSE 3 END, score DESC, last_verified_count DESC LIMIT ?", (cutoff, limit))
            return [r["url"] for r in cur.fetchall()]

    def get_all_historical_endpoints(self, limit=120):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("SELECT url FROM learned_endpoints ORDER BY CASE status WHEN 'ACTIVE' THEN 1 WHEN 'REVIVED' THEN 2 ELSE 3 END, score DESC LIMIT ?", (limit,))
            return [r["url"] for r in cur.fetchall()]

    def record_telemetry(self, sources_discovered, stream_urls_extracted, verified_playable_streams, revived_endpoints):
        now = datetime.now(timezone.utc).isoformat()
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("INSERT INTO telemetry_runs (recorded_at, sources_discovered, stream_urls_extracted, verified_playable_streams, revived_endpoints) VALUES (?, ?, ?, ?, ?)", (now, sources_discovered, stream_urls_extracted, verified_playable_streams, revived_endpoints))
            self.conn.commit()

    def get_counts_summary(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints")
            total_src = int(cur.fetchone()["c"])
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints WHERE status IN ('ACTIVE', 'REVIVED')")
            healthy_src = int(cur.fetchone()["c"])
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints WHERE status = 'DEAD'")
            dead_src = int(cur.fetchone()["c"])
            cur.execute("SELECT COALESCE(SUM(last_raw_urls_count), 0) AS s FROM learned_endpoints")
            raw_sum = int(cur.fetchone()["s"])
            cur.execute("SELECT COALESCE(SUM(last_verified_count), 0) AS s FROM learned_endpoints")
            ver_sum = int(cur.fetchone()["s"])
        return {"sources_discovered_total": total_src, "healthy_sources_count": healthy_src, "dead_sources_count": dead_src, "stream_urls_extracted_latest": raw_sum, "verified_playable_streams_latest": ver_sum}

    def close(self):
        with self.lock:
            self.conn.close()


def load_request_cache():
    global REQUEST_CACHE
    if not REQUEST_CACHE_FILE.exists():
        return
    try:
        data = json.loads(REQUEST_CACHE_FILE.read_text(encoding="utf-8"))
        now = time.time()
        REQUEST_CACHE = {k: v for k, v in data.items() if isinstance(v, dict) and now - float(v.get("ts", 0)) < REQUEST_CACHE_TTL and isinstance(v.get("body"), str)}
    except Exception:
        REQUEST_CACHE = {}


def save_request_cache():
    try:
        with REQUEST_LOCK:
            items = sorted(REQUEST_CACHE.items(), key=lambda kv: float(kv[1].get("ts", 0)), reverse=True)[:300]
            atomic_write_text(REQUEST_CACHE_FILE, json.dumps(dict(items), ensure_ascii=False))
    except Exception as exc:
        log(f"[Cache] Save failed: {type(exc).__name__}")


def get_current_slot_idx():
    target_path = SLOT_STATE_JSON if SLOT_STATE_JSON.exists() else (LEGACY_SLOT_STATE_JSON if LEGACY_SLOT_STATE_JSON.exists() else None)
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
    payload = {"last_ran_slot": int(current_slot_idx), "next_slot": int(next_slot), "total_slots": TOTAL_SLOTS, "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())}
    atomic_write_text(SLOT_STATE_JSON, json.dumps(payload, indent=2))
    log(f"[SlotState] Completed slot {int(current_slot_idx) + 1}/{TOTAL_SLOTS}; next run will use slot {next_slot + 1}/{TOTAL_SLOTS}.")


def slot_window(items, slot_idx, slots=TOTAL_SLOTS, window_size=3):
    if not items:
        return []
    total = len(items)
    if total <= window_size:
        return list(items)
    start = (slot_idx * max(1, total // slots)) % total
    return [items[(start + i) % total] for i in range(window_size)]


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
                HOST_PAUSES[host] = time.time() + 45
        if pause_tracker and e.code in (403, 429):
            pause_tracker["until"] = time.time() + 45
        return ""
    except Exception:
        return ""


def is_script_source_endpoint(url):
    if not url or not url.startswith(("http://", "https://")):
        return False
    cleaned = url.strip().rstrip('.,;"\')]}> ')
    low = cleaned.lower()
    path_only = low.split("?")[0]
    if path_only.endswith(PLAYLIST_LIKE_SUFFIXES) or any(dom in low for dom in EXCLUDED_DOMAINS):
        return False
    if any(path_only.endswith(ext) for ext in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".css", ".html", ".md", ".zip", ".exe", ".apk")):
        return False
    return True


def is_api_or_ott_endpoint(url):
    low = (url or "").lower()
    return any(hint in low for hint in API_OTT_HINTS)


def score_scraper_script(code_txt):
    if not code_txt or len(code_txt.strip()) < 40:
        return 0
    low = code_txt.lower()
    if "#extm3u" in low and "def " not in low and "function " not in low:
        return 0
    markers = ("def ", "function ", "requests", "urllib", "httpx", "aiohttp", "fetch(", "axios", "re.findall", "re.search", "beautifulsoup", "m3u8", "extinf", "extm3u", "json.loads")
    if not any(m in low for m in markers):
        return 0
    score = 1
    for mk, pts in (("json.loads", 3), (".json()", 3), ("/api/", 3), ("ott", 3), ("m3u8", 2), ("extinf", 2), ("channel", 2), ("bdix", 2), ("bangla", 2), ("ayna", 3), ("jago", 3), ("xtream", 2)):
        if mk in low:
            score += pts
    return score


def _probe_single_raw_url(repo_label, fname, raw_url, timeout=7):
    txt = http_get_text(raw_url, headers={"User-Agent": UA}, timeout=timeout)
    sc_val = score_scraper_script(txt)
    if sc_val > 0:
        return {"repo": repo_label, "file": fname, "url": raw_url, "code": txt, "script_priority": sc_val}
    return None


def fetch_github_script_from_repo(full_name, default_branch="main", gh_pause=None):
    if gh_pause and time.time() < gh_pause.get("until", 0.0):
        return []
    br = default_branch or "main"
    candidate_urls = [(fname, f"https://raw.githubusercontent.com/{full_name}/{br}/{fname}") for fname in SCRIPT_FILENAMES[:8] if not fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES)]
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
        log("[Zero-GH-API] GitHub API skipped in script_analyzer_builder.")
        return []
    scripts = []
    seen_repos = set()
    active_queries = slot_window(SCRIPT_QUERIES, slot_idx, slots=TOTAL_SLOTS, window_size=3)
    log(f"[Script-Slot {slot_idx + 1}/{TOTAL_SLOTS}] GitHub script queries: {active_queries}")
    for q in active_queries:
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN or time.time() < gh_pause.get("until", 0.0):
            break
        raw = http_get_text(f"https://api.github.com/search/repositories?q={urllib.parse.quote(q)}&sort=updated&per_page=20&page=1", headers=GH_HEADERS, timeout=15, pause_tracker=gh_pause)
        if raw:
            try:
                for repo in json.loads(raw).get("items", [])[:MAX_REPOS_PER_PLATFORM]:
                    fn = repo.get("full_name", "")
                    if fn and fn not in seen_repos:
                        seen_repos.add(fn)
                        for sc in fetch_github_script_from_repo(fn, repo.get("default_branch", "main"), gh_pause):
                            if len(scripts) < MAX_SCRIPTS_PER_RUN:
                                scripts.append(sc)
            except Exception:
                pass
        time.sleep(2.5)
    return scripts


def collect_scripts_from_discovered_repos(slot_idx, gh_pause):
    if not DISCOVERED_JSON.exists():
        return []
    scripts = []
    seen_repos = set()
    try:
        data = json.loads(DISCOVERED_JSON.read_text(encoding="utf-8"))
        candidate_repos = [(b["repo"].strip(), b.get("branch") or "main") for b in data.get("bots", []) if isinstance(b, dict) and b.get("platform", "github") == "github" and (b.get("repo") or "").strip()]
        for u in (data.get("all_bot_playlists", []) + data.get("all_upstream_sources", [])):
            if isinstance(u, str):
                m = re.match(r"https?://raw\.githubusercontent\.com/([^/]+/[^/]+)/([^/]+)/", u.strip())
                if m:
                    candidate_repos.append((m.group(1), m.group(2)))
        for repo_name, br in slot_window(list(dict.fromkeys(candidate_repos)), slot_idx, slots=TOTAL_SLOTS, window_size=8):
            if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN or time.time() < gh_pause.get("until", 0.0) or repo_name in seen_repos:
                continue
            seen_repos.add(repo_name)
            scripts.extend(fetch_github_script_from_repo(repo_name, br, gh_pause))
    except Exception as e:
        log(f"[DiscoveredRepos] script harvest info: {e}")
    return scripts


def collect_scripts_from_gitlab_and_codeberg(slot_idx):
    scripts = []
    seen_ns = set()
    for kw in slot_window(["iptv api", "m3u8 json", "bangla tv", "bdix", "live tv", "xtream"], slot_idx, slots=TOTAL_SLOTS, window_size=2):
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN:
            break
        raw_gl = http_get_text(f"https://gitlab.com/api/v4/projects?search={urllib.parse.quote(kw)}&order_by=last_activity_at&per_page=15&page=1", timeout=12)
        if raw_gl:
            try:
                for p in json.loads(raw_gl)[:MAX_REPOS_PER_PLATFORM]:
                    ns = p.get("path_with_namespace", "")
                    if ns and ns not in seen_ns:
                        seen_ns.add(ns)
                        br = p.get("default_branch") or "main"
                        for fname in SCRIPT_FILENAMES[:6]:
                            if not fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                                r_url = f"https://gitlab.com/{ns}/-/raw/{br}/{fname}"
                                txt = http_get_text(r_url, timeout=8)
                                sc_val = score_scraper_script(txt)
                                if sc_val > 0:
                                    scripts.append({"repo": f"gitlab:{ns}", "file": fname, "url": r_url, "code": txt, "script_priority": sc_val})
                                    break
            except Exception:
                pass
        time.sleep(2.5)
    for kw in slot_window(["iptv", "m3u8", "tv", "bdix", "stream"], slot_idx, slots=TOTAL_SLOTS, window_size=2):
        if REQUEST_STATS["network_requests"] >= MAX_HTTP_REQUESTS or len(scripts) >= MAX_SCRIPTS_PER_RUN:
            break
        raw_cb = http_get_text(f"https://codeberg.org/api/v1/repos/search?q={urllib.parse.quote(kw)}&sort=updated&limit=15", timeout=12)
        if raw_cb:
            try:
                for item in json.loads(raw_cb).get("data", [])[:MAX_REPOS_PER_PLATFORM]:
                    fn = item.get("full_name", "")
                    key = f"codeberg:{fn}"
                    if fn and key not in seen_ns:
                        seen_ns.add(key)
                        br = item.get("default_branch") or "main"
                        for fname in SCRIPT_FILENAMES[:6]:
                            if not fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                                r_url = f"https://codeberg.org/{fn}/raw/branch/{br}/{fname}"
                                txt = http_get_text(r_url, timeout=8)
                                sc_val = score_scraper_script(txt)
                                if sc_val > 0:
                                    scripts.append({"repo": key, "file": fname, "url": r_url, "code": txt, "script_priority": sc_val})
                                    break
            except Exception:
                pass
        time.sleep(3.0)
    return scripts


def analyze_scripts(scripts):
    endpoint_counter = Counter()
    api_ott_counter = Counter()
    technique_counter = Counter()
    user_agents = set()
    analyzed_meta = []
    url_re = re.compile(r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~:/?#\[\]@!$&'*+,;=-]*)?")
    sorted_scripts = sorted(scripts, key=lambda x: int(x.get("script_priority") or score_scraper_script(x.get("code", ""))), reverse=True)
    for s in sorted_scripts:
        code = s["code"]
        low_code = code.lower()
        techs = []
        quality_score = int(s.get("script_priority") or score_scraper_script(code))
        for t_name, t_markers in (("regex_extraction", ("re.findall", "re.search")), ("json_api_parsing", ("json.loads", ".json()", "/api/")), ("html_dom_parsing", ("beautifulsoup", "html.parser", "<a", "<iframe")), ("concurrent_fetching", ("threadpoolexecutor", "asyncio"))):
            if any(m in code or m in low_code for m in t_markers):
                techs.append(t_name)
                technique_counter[t_name] += 1
        found_endpoints = []
        for match in url_re.findall(code):
            clean_u = match.strip().rstrip('.,;"\')]}> ')
            if is_script_source_endpoint(clean_u):
                weight = 3 if is_api_or_ott_endpoint(clean_u) else 1
                endpoint_counter[clean_u] += weight
                found_endpoints.append(clean_u)
                if is_api_or_ott_endpoint(clean_u):
                    api_ott_counter[clean_u] += weight
        analyzed_meta.append({"repo": s["repo"], "file": s["file"], "source_url": s["url"], "techniques": techs, "quality_score": quality_score, "extracted_endpoints_count": len(found_endpoints)})
    prioritized_eps = [ep for ep, _cnt in api_ott_counter.most_common(30)]
    general_eps = [ep for ep, _cnt in endpoint_counter.most_common(60)]
    merged_top = list(dict.fromkeys(prioritized_eps + general_eps))[:60]
    return analyzed_meta, merged_top, [ep for ep, _cnt in api_ott_counter.most_common(30)], dict(technique_counter), sorted(user_agents)[:10]


def build_synthesized_scraper(top_endpoints, techniques, user_agents):
    default_ua = user_agents[0] if user_agents else UA
    ep_str = json.dumps(top_endpoints, indent=2)
    ua_str = json.dumps(default_ua)
    synth_code = SYNTH_SCRAPER_TEMPLATE.replace("__DEFAULT_UA_JSON__", ua_str).replace("__ENDPOINTS_JSON__", ep_str)
    compile(synth_code, "synthesized_channel_scraper.py", "exec")
    atomic_write_text(OUT_SCRAPER_PY, synth_code)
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
    synth_run_id = resolve_synth_run_id()
    generated_ts = round(time.time(), 3)
    load_request_cache()
    store = EndpointIntelligenceStore(ENDPOINT_DB_PATH)
    try:
        slot_idx = get_current_slot_idx()
        gh_pause = {"until": 0.0, "streak": 0}
        log(f"[ScriptBuilder V5.4 Slot {slot_idx + 1}/{TOTAL_SLOTS}] Run={synth_run_id} | Collecting API/OTT-prioritized scraper scripts...")
        gh_scripts = collect_scripts_from_github(slot_idx, gh_pause)
        alt_scripts = collect_scripts_from_gitlab_and_codeberg(slot_idx)
        disc_scripts = collect_scripts_from_discovered_repos(slot_idx, gh_pause)
        seen_urls = set()
        all_scripts = []
        for sc in gh_scripts + alt_scripts + disc_scripts:
            if sc["url"] not in seen_urls:
                seen_urls.add(sc["url"])
                all_scripts.append(sc)
        analyzed_meta, fresh_endpoints, api_ott_endpoints, fresh_techniques, user_agents = analyze_scripts(all_scripts)
        newly_registered = store.register_endpoints(fresh_endpoints, initial_score=65.0)
        store.register_endpoints(api_ott_endpoints, initial_score=75.0)
        prev_endpoints, prev_techniques, prev_scripts = load_previous_learnings(store)
        ranked_endpoints = store.select_ranked_endpoints(limit=60, revival_hours=24)
        merged_endpoints = list(dict.fromkeys(api_ott_endpoints + ranked_endpoints + fresh_endpoints + prev_endpoints))[:60]
        store.register_endpoints(merged_endpoints, initial_score=60.0)
        merged_techniques = Counter(prev_techniques)
        merged_techniques.update(fresh_techniques)
        final_scripts_meta = analyzed_meta if analyzed_meta else prev_scripts
        synth_code = build_synthesized_scraper(merged_endpoints, dict(merged_techniques), user_agents)
        save_request_cache()
        summary_counts = store.get_counts_summary()
        store.record_telemetry(summary_counts["sources_discovered_total"], summary_counts["stream_urls_extracted_latest"], summary_counts["verified_playable_streams_latest"], 0)
        m3u_ok = OUT_M3U_PATH.exists() and OUT_M3U_PATH.stat().st_size > 0
        report = {
            "run_id": synth_run_id,
            "synth_run_id": synth_run_id,
            "generated_ts": generated_ts,
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime(generated_ts)),
            "slot": f"{slot_idx + 1}/{TOTAL_SLOTS}",
            "fresh_scripts_this_run": len(all_scripts),
            "newly_registered_endpoints": newly_registered,
            "api_or_ott_endpoints": api_ott_endpoints,
            "synthesized_m3u_path": str(OUT_M3U_PATH),
            "synthesized_m3u_valid": m3u_ok,
            "endpoint_health_summary": summary_counts,
            "learned_techniques": dict(merged_techniques),
            "learned_endpoints_count": len(merged_endpoints),
            "learned_endpoints": merged_endpoints,
            "scripts": final_scripts_meta,
        }
        atomic_write_text(OUT_REPORT_JSON, json.dumps(report, indent=2))
        atomic_write_text(Path("synthesized_channel_scraper_full.txt"), synth_code)
        advance_and_save_slot_state(slot_idx)
        total_ep = summary_counts["sources_discovered_total"]
        log(f"[ScriptBuilder V5.4] Run={synth_run_id} | Endpoints={total_ep} (+{newly_registered} new) | API/OTT={len(api_ott_endpoints)} | M3UValid={m3u_ok}")
    finally:
        store.close()


if __name__ == "__main__":
    main()
