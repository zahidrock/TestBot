import hashlib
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

DEFAULT_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
LEARNED_SCRAPE_ENDPOINTS = [
  "https://en.wikipedia.org/wiki/Base64#Variants_summary_table",
  "https://webtv.nettv.com.np/",
  "https://webtv.nettv.com.np",
  "https://ott-resources.geniustv.geniussystems.com.np/nimble/wmsauthsign",
  "https://ott-livetv-resources.geniustv.geniussystems.com.np/subscriber/livetv/v1/namespaces/",
  "https://api.telegram.org/bot",
  "https://roscoche.com/",
  "http://drewlive24.duckdns.org",
  "https://thetvapp.to",
  "https://tinyurl.com/DrewLive002-epg",
  "https://livetvmax.com/channels/videoland-sports/",
  "https://livetvmax.com/channels/elta-sports1/",
  "https://livetvmax.com/channels/elta-sports2/",
  "https://livetvmax.com/channels/dazn1/",
  "https://livetvmax.com/channels/dazn2/"
]
ENDPOINT_DB_PATH = Path("endpoint_intelligence_db.sqlite")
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
STREAM_URL_RE = re.compile(r"https?://[a-zA-Z0-9._~:/?#\[\]@!$&\'()*+,;=-]+")

def log(msg):
    print(msg, flush=True)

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
            if verified_count > 0:
                new_score = min(100.0, prev_score + min(25.0, 8.0 + verified_count * 3.0 + raw_count * 0.25))
                new_status = "REVIVED" if was_dead else "ACTIVE"
                if was_dead:
                    revived = True
                cur.execute("UPDATE learned_endpoints SET content_hash = ?, status = ?, score = ?, last_raw_urls_count = ?, last_verified_count = ?, consecutive_failures = 0, last_checked_at = ?, last_alive_at = ? WHERE url = ?", (content_hash, new_status, new_score, raw_count, verified_count, now, now, url))
            elif raw_count > 0:
                new_score = max(5.0, prev_score - 3.0)
                new_status = "ACTIVE" if prev_fails < 2 else "DEAD"
                cur.execute("UPDATE learned_endpoints SET content_hash = ?, status = ?, score = ?, last_raw_urls_count = ?, last_verified_count = 0, consecutive_failures = consecutive_failures + 1, last_checked_at = ? WHERE url = ?", (content_hash, new_status, new_score, raw_count, now, url))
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
            cur.execute("SELECT COUNT(*) AS c FROM learned_endpoints WHERE status IN ('ACTIVE', 'REVIVED') AND last_verified_count > 0")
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

def _collect_json_strings(obj, out):
    if isinstance(obj, str):
        if obj.startswith(("http://", "https://")):
            out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            _collect_json_strings(v, out)
    elif isinstance(obj, list):
        for item in obj:
            _collect_json_strings(item, out)

def extract_stream_urls(text):
    if not text:
        return []
    raw_candidates = list(STREAM_URL_RE.findall(text))
    stripped = text.strip()
    if stripped.startswith(("{", "[")):
        try:
            parsed = json.loads(stripped)
            _collect_json_strings(parsed, raw_candidates)
        except Exception:
            pass
    found = []
    seen = set()
    for m in raw_candidates:
        u = m.strip().rstrip(".,;\")\']}> ")
        low = u.lower()
        if any(b in low for b in BLOCKED_DOMAINS):
            continue
        if (".m3u8" in low or ".ts" in low or "/live/" in low or "/hls/" in low or "stream" in low) and u not in seen:
            seen.add(u)
            found.append(u)
    return found

def probe_stream(url, timeout=7):
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": DEFAULT_UA, "Range": "bytes=0-1023", "Accept": "*/*"}
        )
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            if resp.status not in (200, 206):
                return False
            data = resp.read(1024)
            head = data.decode("utf-8", errors="ignore").lstrip("\ufeff\r\n\t ").lower()
            content_type = (resp.headers.get("Content-Type") or "").lower()
            if "#extm3u" in head or "#ext-x-" in head:
                return True
            if "dash+xml" in content_type or "<mpd" in head:
                return True
            if data and data[0] == 0x47 and len(data) >= 188:
                return True
            return False
    except Exception:
        return False

def process_endpoint(db, item):
    url = item["url"]
    was_dead = (item.get("status") == "DEAD")
    txt = fetch_text(url)
    c_hash = hashlib.sha256(txt.encode("utf-8", errors="ignore")).hexdigest()[:16] if txt else ""
    raw_urls = extract_stream_urls(txt)
    verified = []
    for su in raw_urls[:6]:
        if probe_stream(su):
            verified.append(su)
    revived = db.update_result(url, len(raw_urls), len(verified), c_hash, was_dead)
    return {"endpoint": url, "raw_count": len(raw_urls), "verified_count": len(verified), "revived": revived, "verified_urls": verified}

def main():
    db = EndpointDB(ENDPOINT_DB_PATH)
    try:
        db.seed_endpoints(LEARNED_SCRAPE_ENDPOINTS)
        candidates = db.get_candidates(limit=60)
        all_verified = []
        revived_count = 0
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futs = [pool.submit(process_endpoint, db, c) for c in candidates]
            for fut in as_completed(futs):
                res = fut.result()
                if res["revived"]:
                    revived_count += 1
                for vu in res["verified_urls"]:
                    if vu not in all_verified:
                        all_verified.append(vu)
        summ = db.summary()
        db.record_run(summ["sources_discovered_total"], summ["stream_urls_extracted_latest"], len(all_verified), revived_count)
        output_path = Path("synthesized_verified_streams.txt")
        previous_verified = []
        if output_path.exists():
            try:
                previous_verified = [
                    line.strip() for line in output_path.read_text(encoding="utf-8", errors="ignore").splitlines()
                    if line.strip().startswith(("http://", "https://"))
                ]
            except OSError as exc:
                log(f"[SynthesizedScraper] Warning: could not read previous verified stream file: {exc}")

        # Keep previously verified URLs when a temporary source outage yields zero new streams.
        merged_verified = list(dict.fromkeys(previous_verified + all_verified))
        if merged_verified:
            tmp_path = output_path.with_name(output_path.name + ".tmp")
            tmp_path.write_text("\n".join(merged_verified) + "\n", encoding="utf-8")
            tmp_path.replace(output_path)
        elif not output_path.exists():
            output_path.write_text("", encoding="utf-8")
        else:
            log("[SynthesizedScraper] No new verified streams; preserving previous verified stream file.")
        ver_cnt = len(all_verified)
        h_cnt = summ["healthy_sources_count"]
        t_cnt = summ["sources_discovered_total"]
        log(f"[SynthesizedScraper] Verified={ver_cnt} | Revived={revived_count} | Healthy={h_cnt}/{t_cnt}")
    finally:
        db.close()

if __name__ == "__main__":
    main()
