"""
Autonomous IPTV Source Discovery Engine V7.1
- Discovers public playlist repositories from GitHub, GitLab and Codeberg.
- Uses bounded searches, persistent platform cache and GitHub ETag/body cache.
- Verifies HLS/DASH/TS streams down to a media segment before marking a playlist active.
- Uses a persistent Round-Robin Queue with dedicated fresh/recheck budgets,
  safe requeue for unprobed items, and retry tracking for failed fresh candidates.
- Keeps the existing discovered_sources.json and source_learning_stats.json schemas.
- SSL verification settings intentionally preserved from V6 (verification disabled).
"""
import copy
import hashlib
import json
import os
import random
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import deque
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

# ----------------------------- Configuration -----------------------------

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ENABLE_GITHUB_API = os.getenv("ENABLE_GITHUB_API", "1").lower() in ("1", "true", "yes")
ENABLE_GITLAB_API = os.getenv("ENABLE_GITLAB_API", "1").lower() in ("1", "true", "yes")
ENABLE_CODEBERG_API = os.getenv("ENABLE_CODEBERG_API", "1").lower() in ("1", "true", "yes")

GITHUB_SEARCHES_PER_RUN = max(1, min(3, int(os.getenv("GITHUB_SEARCHES_PER_RUN", "3"))))
OTHER_PLATFORM_SEARCHES_PER_RUN = max(1, min(3, int(os.getenv("OTHER_PLATFORM_SEARCHES_PER_RUN", "2"))))
MAX_REPOS_PER_QUERY = max(5, min(15, int(os.getenv("MAX_REPOS_PER_QUERY", "10"))))
MAX_PROBES_PER_RUN = max(20, min(180, int(os.getenv("MAX_PROBES_PER_RUN", "100"))))
RR_RECHECK_BATCH_SIZE = max(10, min(120, int(os.getenv("RR_RECHECK_BATCH_SIZE", "60"))))
RR_MAX_DEAD_STRIKES = max(1, min(10, int(os.getenv("RR_MAX_DEAD_STRIKES", "3"))))
RR_COOLDOWN_SECONDS = max(0, int(os.getenv("RR_COOLDOWN_SECONDS", "3600")))
WORKERS = max(4, min(16, int(os.getenv("DISCOVERY_WORKERS", "12"))))
PLATFORM_CACHE_TTL = 12 * 60 * 60

OUT_DISCOVERED_JSON = Path("discovered_sources.json")
ETAG_CACHE_JSON = Path("github_etag_cache.json")
SOURCE_STATS_JSON = Path("source_learning_stats.json")
SLOT_STATE_JSON = Path("discovery_slot_state.json")
PLATFORM_CACHE_JSON = Path("discovery_platform_cache.json")
API_USAGE_JSON = Path("discovery_api_usage.json")
RR_QUEUE_JSON = Path("source_rr_queue.json")
TOTAL_SLOTS = 6

# Preserve the V6 SSL behavior exactly as requested by the repository owner.
SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
GH_HEADERS = {
    "User-Agent": UA,
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}
if GITHUB_TOKEN:
    GH_HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"

DISCOVERY_QUERIES = [
    "iptv m3u bangladesh", "bdix iptv m3u8", "bangla tv playlist m3u",
    "kolkata bangla iptv m3u", "iptv-org bangladesh", "live tv m3u8 playlist",
    "somoy tv jamuna tv m3u", "indian tv channels m3u8",
    "sports cricket live m3u8", "iptv playlist auto update",
    "m3u8 aggregator github", "free iptv m3u playlist",
]
PLAYLIST_FILENAMES = (
    "playlist.m3u", "playlist.m3u8", "playlist_clean.m3u", "index.m3u",
    "index.m3u8", "tv.m3u", "bd.m3u", "bangla.m3u", "bangladesh.m3u",
    "in.m3u", "india.m3u", "live.m3u",
)
URL_RE = re.compile(r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~:/?#\[\]@!$&'()*+,;=-]*)?")
EXCLUDED_DOMAINS = ("example.com", "localhost", "127.0.0.1", "w3.org", "schema.org", "epgshare.online", "xmltv")

PLATFORM_REQUEST_COUNTS = {"github": 0, "gitlab": 0, "codeberg": 0}


# -------------------------------- Utilities -------------------------------

def log(msg: str) -> None:
    print(msg, flush=True)


def load_json_file(path: Path, fallback: Any) -> Any:
    try:
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        log(f"[JSON] Could not read {path}: {exc}")
    return fallback


def save_json_file(path: Path, payload: Any) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def infer_source_id(url: str) -> str:
    match = re.match(r"https?://raw\.githubusercontent\.com/([^/]+/[^/]+)/", url)
    if match:
        return f"github:{match.group(1)}"
    return f"upstream:{urllib.parse.urlparse(url).netloc}"


def compute_probe_budgets(
    max_probes_per_run: int,
    fresh_count: int,
    recheck_count: int,
    preferred_recheck_batch: int,
) -> Tuple[int, int]:
    """Allocates separate probe budgets for fresh and recheck candidates."""
    cap = max(0, int(max_probes_per_run))
    if cap == 0:
        return 0, 0
    if recheck_count <= 0:
        return min(cap, max(0, fresh_count)), 0
    if fresh_count <= 0:
        return 0, min(cap, recheck_count, max(1, preferred_recheck_batch))

    target_recheck = min(
        cap,
        recheck_count,
        max(10, min(preferred_recheck_batch, max(10, cap // 2))),
    )
    fresh_budget = min(max(0, fresh_count), max(0, cap - target_recheck))
    recheck_budget = min(recheck_count, max(0, cap - fresh_budget))

    # Rebalance if one side has fewer candidates than allocated
    remaining = cap - (fresh_budget + recheck_budget)
    if remaining > 0 and fresh_count > fresh_budget:
        extra_f = min(remaining, fresh_count - fresh_budget)
        fresh_budget += extra_f
        remaining -= extra_f
    if remaining > 0 and recheck_count > recheck_budget:
        extra_r = min(remaining, recheck_count - recheck_budget)
        recheck_budget += extra_r

    return fresh_budget, recheck_budget


class RoundRobinSourceQueue:
    """
    Persistent round-robin queue for source URLs:
    - Rotates checked items to the back so every source gets a fair turn.
    - Re-queues unprobed popped items cleanly without losing them.
    - Tracks failed fresh candidates so transient errors can be retried.
    - Evicts (retires) dead sources after `max_dead_strikes` consecutive failures.
    - Inserts newly discovered or active sources without duplicate entries.
    """

    def __init__(
        self,
        path: Path = RR_QUEUE_JSON,
        max_dead_strikes: int = RR_MAX_DEAD_STRIKES,
        cooldown_seconds: int = RR_COOLDOWN_SECONDS,
    ) -> None:
        self.path = path
        self.max_dead_strikes = max(1, int(max_dead_strikes))
        self.cooldown_seconds = max(0, int(cooldown_seconds))
        self.queue: deque[str] = deque()
        self.entries: Dict[str, Dict[str, Any]] = {}
        self.retired: Dict[str, Dict[str, Any]] = {}
        self._load()

    def _load(self) -> None:
        data = load_json_file(self.path, {})
        if not isinstance(data, dict):
            return
        raw_entries = data.get("entries")
        raw_retired = data.get("retired")
        raw_queue = data.get("queue")

        if isinstance(raw_entries, dict):
            self.entries = {
                str(k).strip(): v
                for k, v in raw_entries.items()
                if isinstance(k, str) and k.strip() and isinstance(v, dict)
            }
        if isinstance(raw_retired, dict):
            self.retired = {
                str(k).strip(): v
                for k, v in raw_retired.items()
                if isinstance(k, str) and k.strip() and isinstance(v, dict)
            }

        seen = set()
        clean_q: deque[str] = deque()
        if isinstance(raw_queue, list):
            for u in raw_queue:
                if isinstance(u, str):
                    url = u.strip()
                    if url and url in self.entries and url not in self.retired and url not in seen:
                        seen.add(url)
                        clean_q.append(url)

        for url in self.entries:
            if url not in self.retired and url not in seen:
                seen.add(url)
                clean_q.append(url)

        self.queue = clean_q

    def __len__(self) -> int:
        return len(self.queue)

    def sync_urls(self, urls: Iterable[str], kind: str = "upstream", front_if_new: bool = False) -> int:
        now = int(time.time())
        added = 0
        q_set = set(self.queue)

        for raw_u in urls:
            if not isinstance(raw_u, str):
                continue
            url = raw_u.strip()
            if not url:
                continue

            if url in self.retired:
                del self.retired[url]

            if url not in self.entries:
                self.entries[url] = {
                    "url": url,
                    "source_id": infer_source_id(url),
                    "kind": kind,
                    "added_at": now,
                    "last_checked": 0,
                    "dead_strikes": 0,
                    "status": "new",
                }
                added += 1
            else:
                if kind:
                    self.entries[url]["kind"] = kind

            if url not in q_set:
                if front_if_new:
                    self.queue.appendleft(url)
                else:
                    self.queue.append(url)
                q_set.add(url)

        return added

    def requeue_items(self, items: Iterable[Tuple[str, str]], to_front: bool = True) -> int:
        """Returns popped items that were not probed back into the queue."""
        existing = set(self.queue)
        now = int(time.time())
        to_add: List[str] = []

        for sid, raw_u in items:
            url = (raw_u or "").strip()
            if not url:
                continue
            if url in self.retired:
                del self.retired[url]
            if url not in self.entries:
                self.entries[url] = {
                    "url": url,
                    "source_id": sid or infer_source_id(url),
                    "kind": "upstream",
                    "added_at": now,
                    "last_checked": 0,
                    "dead_strikes": 0,
                    "status": "requeued",
                }
            if url not in existing and url not in to_add:
                to_add.append(url)

        if not to_add:
            return 0

        if to_front:
            for url in reversed(to_add):
                self.queue.appendleft(url)
        else:
            for url in to_add:
                self.queue.append(url)

        return len(to_add)

    def pop_batch(self, batch_size: int) -> List[Tuple[str, str]]:
        if batch_size <= 0 or not self.queue:
            return []

        now = int(time.time())
        selected: List[Tuple[str, str]] = []
        deferred: List[str] = []
        scanned = 0
        limit = len(self.queue)

        while self.queue and len(selected) < batch_size and scanned < limit:
            url = self.queue.popleft()
            scanned += 1

            if url in self.retired or url not in self.entries:
                continue

            entry = self.entries[url]
            last_checked = int(entry.get("last_checked") or 0)
            in_cooldown = (
                self.cooldown_seconds > 0
                and last_checked > 0
                and (now - last_checked) < self.cooldown_seconds
            )
            if in_cooldown:
                deferred.append(url)
                continue

            sid = str(entry.get("source_id") or infer_source_id(url))
            selected.append((sid, url))

        for url in reversed(deferred):
            self.queue.appendleft(url)

        return selected

    def mark_result(
        self,
        url: str,
        is_active: bool,
        source_id: Optional[str] = None,
        kind: str = "upstream",
        is_fresh: bool = False,
    ) -> str:
        url = url.strip()
        now = int(time.time())
        if url in self.retired:
            del self.retired[url]

        entry = self.entries.setdefault(url, {
            "url": url,
            "source_id": source_id or infer_source_id(url),
            "kind": kind,
            "added_at": now,
            "last_checked": 0,
            "dead_strikes": 0,
            "status": "fresh_retry" if is_fresh else "unknown",
        })
        if source_id:
            entry["source_id"] = source_id
        entry["last_checked"] = now

        self.queue = deque(u for u in self.queue if u != url)

        if is_active:
            entry["dead_strikes"] = 0
            entry["status"] = "active"
            self.queue.append(url)
            return "active"

        strikes = int(entry.get("dead_strikes") or 0) + 1
        entry["dead_strikes"] = strikes

        if strikes >= self.max_dead_strikes:
            entry["status"] = "retired"
            entry["retired_at"] = now
            self.retired[url] = entry
            self.entries.pop(url, None)
            return "retired"

        entry["status"] = "fresh_retry" if is_fresh else "dead_retry"
        if is_fresh:
            self.queue.appendleft(url)
        else:
            self.queue.append(url)
        return entry["status"]

    def active_urls(self) -> List[str]:
        return [
            u for u in self.queue
            if u in self.entries and u not in self.retired
        ]

    def save(self) -> None:
        save_json_file(self.path, {
            "updated_at": int(time.time()),
            "max_dead_strikes": self.max_dead_strikes,
            "cooldown_seconds": self.cooldown_seconds,
            "queue_length": len(self.queue),
            "retired_count": len(self.retired),
            "queue": list(self.queue),
            "entries": self.entries,
            "retired": self.retired,
        })


def get_current_slot_idx() -> int:
    state = load_json_file(SLOT_STATE_JSON, {})
    try:
        if state.get("next_slot") is not None:
            return int(state["next_slot"]) % TOTAL_SLOTS
        if state.get("last_ran_slot") is not None:
            return (int(state["last_ran_slot"]) + 1) % TOTAL_SLOTS
    except Exception:
        pass
    return 0


def advance_and_save_slot_state(slot_idx: int) -> None:
    nxt = (slot_idx + 1) % TOTAL_SLOTS
    save_json_file(SLOT_STATE_JSON, {
        "last_ran_slot": slot_idx, "next_slot": nxt, "total_slots": TOTAL_SLOTS,
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
    })
    log(f"[SlotState] Completed {slot_idx + 1}/{TOTAL_SLOTS}; next {nxt + 1}/{TOTAL_SLOTS}.")


def slot_window(items: List[Any], slot_idx: int, slots: int = TOTAL_SLOTS,
                window_size: int = 3) -> List[Any]:
    if not items:
        return []
    if len(items) <= window_size:
        return list(items)
    start = (slot_idx * max(1, len(items) // slots)) % len(items)
    return [items[(start + i) % len(items)] for i in range(window_size)]


def http_json_get(url: str, headers: Optional[Dict[str, str]] = None,
                  timeout: int = 15) -> Tuple[int, Dict[str, str], Any]:
    try:
        req = urllib.request.Request(url, headers=headers or {"User-Agent": UA, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            raw = resp.read(2_000_000)
            data = json.loads(raw.decode("utf-8", errors="replace")) if raw else {}
            return int(resp.status), dict(resp.headers.items()), data
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers.items()) if exc.headers else {}, None
    except Exception as exc:
        log(f"[HTTP] {type(exc).__name__}: {exc}")
        return 0, {}, None


# ---------------------------- GitHub API client ---------------------------

class GitHubAPIClient:
    """GitHub API client with persistent ETag + response-body cache."""
    def __init__(self, headers=None, cache_path=ETAG_CACHE_JSON,
                 ttl_seconds=86400, max_entries=600):
        self.headers = dict(headers or GH_HEADERS)
        self.cache_path = Path(cache_path)
        self.ttl_seconds = ttl_seconds
        self.max_entries = max_entries
        self.pause_until = 0.0
        self.etag_cache = load_json_file(self.cache_path, {})
        if not isinstance(self.etag_cache, dict):
            self.etag_cache = {}

    def _key(self, url, params):
        raw = json.dumps({"url": url, "params": params or {}}, sort_keys=True)
        return hashlib.sha256(raw.encode()).hexdigest()

    def get(self, url, params=None, allow_expired_on_304=True, timeout=15):
        key = self._key(url, params)
        entry = self.etag_cache.get(key) or {}
        headers = dict(self.headers)
        if entry.get("etag") and entry.get("body") is not None:
            headers["If-None-Match"] = entry["etag"]
        full_url = url + (("&" if "?" in url else "?") + urllib.parse.urlencode(params) if params else "")
        if time.time() < self.pause_until:
            return copy.deepcopy(entry.get("body") or {})
        time.sleep(random.uniform(0.25, 0.55))
        PLATFORM_REQUEST_COUNTS["github"] += 1
        status, rh, payload = http_json_get(full_url, headers, timeout)
        if status == 304 and entry.get("body") is not None:
            entry["updated_at"] = time.time()
            self.etag_cache[key] = entry
            self._save()
            return copy.deepcopy(entry["body"])
        if status == 200 and payload is not None:
            self.etag_cache[key] = {
                "etag": rh.get("ETag") or rh.get("Etag") or rh.get("etag"),
                "body": copy.deepcopy(payload), "updated_at": time.time(),
            }
            self._save()
            return payload
        if status in (403, 429):
            remaining = rh.get("X-RateLimit-Remaining")
            reset = rh.get("X-RateLimit-Reset")
            retry = rh.get("Retry-After")
            pause = 60
            try:
                if retry:
                    pause = min(900, max(30, int(retry)))
                elif remaining == "0" and reset:
                    pause = min(3600, max(30, int(reset) - int(time.time()) + 5))
            except Exception:
                pass
            self.pause_until = time.time() + pause
            log(f"[GitHubAPI] Rate limited ({status}); pausing {pause}s.")
        if entry.get("body") is not None:
            log(f"[GitHubAPI] HTTP {status}; using cached response.")
            return copy.deepcopy(entry["body"])
        return {}

    def _save(self):
        try:
            if len(self.etag_cache) > self.max_entries:
                ordered = sorted(self.etag_cache.items(),
                                 key=lambda x: float((x[1] or {}).get("updated_at") or 0),
                                 reverse=True)
                self.etag_cache = dict(ordered[:self.max_entries])
            save_json_file(self.cache_path, self.etag_cache)
        except Exception as exc:
            log(f"[GitHubAPI] Cache save failed: {exc}")


# -------------------------- Cross-platform discovery ----------------------

def platform_cache_load():
    data = load_json_file(PLATFORM_CACHE_JSON, {})
    return data if isinstance(data, dict) else {}


def platform_cache_save(data):
    save_json_file(PLATFORM_CACHE_JSON, data)


def cached_platform_search(platform: str, query: str, cache: dict):
    key = f"{platform}:{query}"
    entry = cache.get(key) or {}
    if time.time() - float(entry.get("updated_at") or 0) < PLATFORM_CACHE_TTL:
        return entry.get("items") or []
    if platform == "gitlab":
        url = "https://gitlab.com/api/v4/projects?" + urllib.parse.urlencode({
            "search": query, "simple": "true", "per_page": MAX_REPOS_PER_QUERY,
            "order_by": "last_activity_at",
        })
        headers = {"User-Agent": UA, "Accept": "application/json"}
    else:
        url = "https://codeberg.org/api/v1/repos/search?" + urllib.parse.urlencode({
            "q": query, "limit": MAX_REPOS_PER_QUERY, "sort": "updated",
        })
        headers = {"User-Agent": UA, "Accept": "application/json"}
    PLATFORM_REQUEST_COUNTS[platform] += 1
    status, _, payload = http_json_get(url, headers, timeout=15)
    if status != 200 or payload is None:
        log(f"[{platform}] Search failed for '{query}' (HTTP {status}); using cache if available.")
        return entry.get("items") or []
    if platform == "gitlab":
        repos = payload if isinstance(payload, list) else []
        items = []
        for repo in repos:
            path = (repo.get("path_with_namespace") or "").strip()
            branch = (repo.get("default_branch") or "master").strip()
            if path:
                items.append({"full_name": path, "branch": branch, "stars": int(repo.get("star_count") or 0)})
    else:
        repos = payload.get("data", payload.get("repositories", [])) if isinstance(payload, dict) else []
        items = []
        for repo in repos if isinstance(repos, list) else []:
            owner = repo.get("owner") or {}
            name = repo.get("name") or ""
            full = repo.get("full_name") or (f"{owner.get('login')}/{name}" if owner.get("login") and name else "")
            branch = repo.get("default_branch") or "main"
            if full:
                items.append({"full_name": full, "branch": branch,
                              "stars": int(repo.get("stars_count") or repo.get("stars") or 0)})
    cache[key] = {"updated_at": time.time(), "items": items}
    return items


def repo_candidates(platform: str, full_name: str, branch: str):
    sid = f"{platform}:{full_name}"
    if platform == "github":
        root = f"https://raw.githubusercontent.com/{full_name}/{branch}"
    elif platform == "gitlab":
        root = f"https://gitlab.com/{full_name}/-/raw/{branch}"
    else:
        root = f"https://codeberg.org/{full_name}/raw/branch/{branch}"
    return sid, [(sid, f"{root}/{filename}") for filename in PLAYLIST_FILENAMES]


def discover_repositories(gh_client, slot_idx, platform_cache):
    repos = []
    queries = slot_window(DISCOVERY_QUERIES, slot_idx, TOTAL_SLOTS, GITHUB_SEARCHES_PER_RUN)
    if ENABLE_GITHUB_API:
        log(f"[GitHub] Search queries: {queries}")
        seen = set()
        for query in queries:
            params = {"q": query, "sort": "updated", "per_page": MAX_REPOS_PER_QUERY, "page": 1}
            data = gh_client.get("https://api.github.com/search/repositories", params=params)
            for repo in (data.get("items", []) if isinstance(data, dict) else []):
                name = (repo.get("full_name") or "").strip()
                if name and name not in seen:
                    seen.add(name)
                    repos.append(("github", name, repo.get("default_branch") or "main",
                                  int(repo.get("stargazers_count") or 0)))
    other_queries = slot_window(DISCOVERY_QUERIES, slot_idx, TOTAL_SLOTS,
                                OTHER_PLATFORM_SEARCHES_PER_RUN)
    for platform, enabled in (("gitlab", ENABLE_GITLAB_API), ("codeberg", ENABLE_CODEBERG_API)):
        if not enabled:
            continue
        seen = set()
        for query in other_queries:
            for repo in cached_platform_search(platform, query, platform_cache):
                name = repo["full_name"]
                if name not in seen:
                    seen.add(name)
                    repos.append((platform, name, repo["branch"], repo["stars"]))
    return repos


# ------------------------------ Stream checks -----------------------------

def clean_and_resolve_url(raw_u: str, base_url: str = "") -> str:
    if not raw_u or not isinstance(raw_u, str):
        return ""
    u = raw_u.replace("\\/", "/").replace("\\u002f", "/").replace("\\u002F", "/").strip()
    u = u.rstrip(".,;'\"])}> ")
    if u.startswith(("http://", "https://")):
        return u
    if base_url and u and not u.startswith(("#", "javascript:", "data:")):
        return urllib.parse.urljoin(base_url, u)
    return ""


def _open_stream_url(url: str, timeout=6.0, retries=1):
    headers = {"User-Agent": UA, "Accept": "*/*"}
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            resp = urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX)
            if resp.status in (200, 206):
                return resp
            resp.close()
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(0.5 * (attempt + 1))
                continue
            return None
        except Exception:
            if attempt < retries:
                time.sleep(0.4 * (attempt + 1))
                continue
            return None
    return None


def _is_valid_media_chunk(chunk: bytes) -> bool:
    if not chunk or len(chunk) < 16:
        return False
    head = chunk[:256].lstrip().lower()
    if head.startswith((b"<!doctype", b"<html", b"<?xml", b"<error", b"{")):
        return False
    if chunk[0] == 0x47:
        return True
    if len(chunk) >= 8 and chunk[4:8] in (b"ftyp", b"styp", b"sidx", b"moof", b"moov", b"mdat"):
        return True
    if chunk[0] == 0xFF and (chunk[1] & 0xF0) == 0xF0:
        return True
    if chunk[:3] == b"ID3":
        return True
    return sum(1 for b in chunk[:512] if b >= 0x80 or b < 0x09) >= 8


def _check_segment_available(url: str, timeout=4.0) -> bool:
    resp = _open_stream_url(url, timeout, 1)
    if not resp:
        return False
    try:
        return _is_valid_media_chunk(resp.read(4096))
    except Exception:
        return False
    finally:
        resp.close()


def _extract_hls_entries(text: str, playlist_url: str):
    variants, segments = [], []
    expect_variant = expect_segment = False
    for line in (x.strip() for x in text.splitlines() if x.strip()):
        if line.startswith("#"):
            upper = line.upper()
            if upper.startswith("#EXT-X-STREAM-INF"):
                expect_variant, expect_segment = True, False
            elif upper.startswith("#EXTINF"):
                expect_segment, expect_variant = True, False
            elif upper.startswith("#EXT-X-MAP:"):
                match = re.search(r'URI="([^"]+)"', line, re.I)
                if match:
                    u = clean_and_resolve_url(match.group(1), playlist_url)
                    if u and u not in segments:
                        segments.append(u)
            continue
        u = clean_and_resolve_url(line, playlist_url)
        if not u:
            expect_variant = expect_segment = False
            continue
        path = u.lower().split("?")[0]
        target = variants if expect_variant or path.endswith(".m3u8") else segments
        if u not in target:
            target.append(u)
        expect_variant = expect_segment = False
    return variants, segments


def _extract_dash_segments(mpd_text: str, mpd_url: str):
    urls = []
    try:
        root = ET.fromstring(re.sub(r'\sxmlns(?:[:\w-]+)?="[^"]+"', "", mpd_text, count=10))
    except Exception:
        return urls
    base = mpd_url
    for element in (root,):
        child = element.find("BaseURL")
        if child is not None and child.text:
            base = clean_and_resolve_url(child.text.strip(), base) or base
    for period in root.findall(".//Period"):
        pbase = base
        pb = period.find("BaseURL")
        if pb is not None and pb.text:
            pbase = clean_and_resolve_url(pb.text.strip(), pbase) or pbase
        for aset in period.findall(".//AdaptationSet"):
            ab = aset.find("BaseURL")
            abase = clean_and_resolve_url(ab.text.strip(), pbase) if ab is not None and ab.text else pbase
            tmpl = aset.find("SegmentTemplate")
            for rep in aset.findall(".//Representation"):
                rb = rep.find("BaseURL")
                rbase = clean_and_resolve_url(rb.text.strip(), abase) if rb is not None and rb.text else abase
                rt = rep.find("SegmentTemplate") or tmpl
                if rt is not None:
                    number = int(rt.attrib.get("startNumber") or 1)
                    rid = rep.attrib.get("id", "1")
                    bw = rep.attrib.get("bandwidth", "1000000")
                    for attr in ("initialization", "media"):
                        value = rt.attrib.get(attr, "")
                        if value:
                            value = value.replace("$RepresentationID$", rid).replace("$Bandwidth$", bw)
                            value = re.sub(r"\$Number(?:%0(\d+)d)?\$", lambda m: f"{number:0{int(m.group(1) or 1)}d}", value)
                            value = value.replace("$$", "$")
                            u = clean_and_resolve_url(value, rbase)
                            if u and u not in urls:
                                urls.append(u)
                sl = rep.find("SegmentList") or aset.find("SegmentList")
                if sl is not None:
                    init = sl.find("Initialization")
                    if init is not None and init.attrib.get("sourceURL"):
                        u = clean_and_resolve_url(init.attrib["sourceURL"], rbase)
                        if u and u not in urls:
                            urls.append(u)
                    for seg in sl.findall("SegmentURL")[:2]:
                        u = clean_and_resolve_url(seg.attrib.get("media", ""), rbase)
                        if u and u not in urls:
                            urls.append(u)
                if len(urls) >= 5:
                    return urls[:5]
    return urls[:5]


def verify_stream_end_to_end(url: str, timeout=6.0):
    if not url.startswith(("http://", "https://")):
        return False, "invalid_url"
    resp = _open_stream_url(url, timeout, 1)
    if not resp:
        return False, "http_unreachable"
    try:
        sample = resp.read(131072)
    except Exception:
        return False, "read_error"
    finally:
        resp.close()
    if not sample:
        return False, "empty_response"
    if sample[0] == 0x47 and _is_valid_media_chunk(sample):
        return True, "verified_direct_ts"
    text = sample.decode("utf-8", errors="ignore")
    low = text.lower()
    if any(x in low for x in ("sample-aes", "widevine", "playready", "cenc:default_kid")):
        return False, "drm_protected"
    if "<mpd" in low:
        if 'type="static"' in low or "type='static'" in low:
            return False, "dash_static_vod"
        segs = _extract_dash_segments(text, url)
        for seg in segs:
            if _check_segment_available(seg):
                return True, "verified_dash_segment"
        return False, "dash_segment_unavailable"
    if "#extm3u" in low:
        if "#ext-x-endlist" in low:
            return False, "hls_vod_endlist"
        variants, segments = _extract_hls_entries(text, url)
        if variants and not segments:
            for variant in variants[:2]:
                vr = _open_stream_url(variant, timeout, 1)
                if not vr:
                    continue
                try:
                    vtext = vr.read(131072).decode("utf-8", errors="ignore")
                except Exception:
                    continue
                finally:
                    vr.close()
                if "#extm3u" not in vtext.lower() or "#ext-x-endlist" in vtext.lower():
                    continue
                _, vsegments = _extract_hls_entries(vtext, variant)
                if any(_check_segment_available(seg) for seg in vsegments[:2]):
                    return True, "verified_hls_master_to_segment"
            return False, "hls_variant_segment_unavailable"
        if any(_check_segment_available(seg) for seg in segments[:2]):
            return True, "verified_hls_media_segment"
        return False, "hls_segment_unavailable"
    return False, "not_valid_stream"


def extract_upstream_links_from_text(text: str, base_url=""):
    found, seen = [], set()
    if not text:
        return found

    def add(raw):
        u = clean_and_resolve_url(raw, base_url)
        if not u or any(d in u.lower() for d in EXCLUDED_DOMAINS):
            return
        low = u.lower()
        path = low.split("?")[0]
        if path.endswith((".m3u", ".m3u8", ".mpd", ".ts")) or "/live/" in low or "/hls/" in low:
            if u not in seen:
                seen.add(u)
                found.append(u)

    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            add(line)
    for match in URL_RE.findall(text):
        add(match)
    return found


def http_probe_url(url: str, timeout=8.0, max_bytes=262144):
    resp = _open_stream_url(url, timeout, 1)
    if not resp:
        return False, ""
    try:
        raw = resp.read(max_bytes)
    except Exception:
        return False, ""
    finally:
        resp.close()
    if not raw:
        return False, ""
    if raw[0] == 0x47 and _is_valid_media_chunk(raw):
        return True, ""
    text = raw.decode("utf-8", errors="ignore")
    low = text.lower()
    if "<mpd" in low or ("#extm3u" in low and "#extinf" not in low):
        ok, _ = verify_stream_end_to_end(url, 6.0)
        return (ok, text if ok else "")
    if "#extm3u" in low or "#extinf" in low:
        streams = [u for u in extract_upstream_links_from_text(text, url)
                   if not u.lower().split("?")[0].endswith(".m3u")]
        for stream in streams[:4]:
            ok, _ = verify_stream_end_to_end(stream, 5.5)
            if ok:
                return True, text
    return False, ""


# ------------------------------- Learning ---------------------------------

def update_source_learning_stats(stats_store: Dict[str, Dict[str, Any]],
                                 run_endpoint_results: Iterable[Dict[str, Any]],
                                 default_priority=0.5):
    counts = {}
    for item in run_endpoint_results:
        if not item.get("checked"):
            continue
        sid = str(item.get("source_id") or "").strip()
        if not sid:
            continue
        bucket = counts.setdefault(sid, {"checked": 0, "active": 0})
        bucket["checked"] += 1
        bucket["active"] += int(bool(item.get("is_active")))
    now = time.time()
    for sid, c in counts.items():
        record = stats_store.setdefault(sid, {
            "active_hits": 0, "total_checks": 0, "reliability": default_priority,
            "priority_weight": default_priority, "last_updated": now,
        })
        old_total = max(0, int(record.get("total_checks", 0)))
        old_active = min(old_total, max(0, int(record.get("active_hits", 0))))
        total = old_total + c["checked"]
        active = old_active + min(c["checked"], c["active"])
        reliability = active / total if total else default_priority
        confidence = min(1.0, total / 20.0)
        record.update({
            "active_hits": active, "total_checks": total,
            "reliability": round(reliability, 6),
            "priority_weight": round(confidence * reliability + (1 - confidence) * default_priority, 6),
            "last_updated": now,
        })
    return stats_store


# ---------------------------------- Main ----------------------------------

def main():
    started = time.time()
    slot_idx = get_current_slot_idx()
    gh_client = GitHubAPIClient()
    stats = load_json_file(SOURCE_STATS_JSON, {})
    if not isinstance(stats, dict):
        stats = {}
    old = load_json_file(OUT_DISCOVERED_JSON, {})
    if not isinstance(old, dict):
        old = {}
    platform_cache = platform_cache_load()
    rr_queue = RoundRobinSourceQueue(
        path=RR_QUEUE_JSON,
        max_dead_strikes=RR_MAX_DEAD_STRIKES,
        cooldown_seconds=RR_COOLDOWN_SECONDS,
    )

    repositories = discover_repositories(gh_client, slot_idx, platform_cache)
    platform_cache_save(platform_cache)

    # Fair per-platform candidate quotas stop GitHub results crowding out GitLab/Codeberg.
    grouped = {"github": [], "gitlab": [], "codeberg": []}
    seen_repo = set()
    for platform, name, branch, stars in repositories:
        key = (platform, name.lower())
        if key in seen_repo:
            continue
        seen_repo.add(key)
        grouped[platform].append((platform, name, branch, stars))

    new_bots, fresh_candidates = [], []
    for platform, items in grouped.items():
        for _, name, branch, stars in items:
            sid, candidates = repo_candidates(platform, name, branch)
            new_bots.append({
                "platform": platform,
                "repo": name,
                "branch": branch,
                "source_id": sid,
                "stars": stars,
            })
            fresh_candidates.extend(candidates[:6])

    previous_upstreams = [
        u for u in old.get("all_upstream_sources", []) if isinstance(u, str)
    ]
    previous_playlists = [
        u for u in old.get("all_bot_playlists", []) if isinstance(u, str)
    ]

    # Sync historical playlists & upstreams into the persistent Round-Robin queue
    synced_playlists = rr_queue.sync_urls(previous_playlists, kind="playlist", front_if_new=False)
    synced_upstreams = rr_queue.sync_urls(previous_upstreams, kind="upstream", front_if_new=False)

    # Round-robin fresh endpoints by platform first
    fresh_by_platform = {p: [] for p in grouped}
    for sid, url in fresh_candidates:
        platform = sid.split(":", 1)[0]
        fresh_by_platform.setdefault(platform, []).append((sid, url))

    fair_fresh, seen_fresh = [], set()
    while any(fresh_by_platform.values()):
        for platform in ("github", "gitlab", "codeberg"):
            if fresh_by_platform.get(platform):
                sid, u = fresh_by_platform[platform].pop(0)
                if u not in seen_fresh:
                    seen_fresh.add(u)
                    fair_fresh.append((sid, u))

    # Separate probe budgets for Fresh and Recheck candidates
    fresh_budget, recheck_budget = compute_probe_budgets(
        max_probes_per_run=MAX_PROBES_PER_RUN,
        fresh_count=len(fair_fresh),
        recheck_count=len(rr_queue),
        preferred_recheck_batch=RR_RECHECK_BATCH_SIZE,
    )

    selected_fresh = fair_fresh[:fresh_budget]
    unprobed_fresh = fair_fresh[fresh_budget:]

    popped_recheck = rr_queue.pop_batch(batch_size=recheck_budget) if recheck_budget > 0 else []
    selected_recheck = popped_recheck[:recheck_budget]
    unprobed_recheck = popped_recheck[recheck_budget:]

    # Return any unprobed popped recheck items to the queue without losing them
    requeued_unprobed = rr_queue.requeue_items(unprobed_recheck, to_front=True)

    # Ensure unprobed fresh candidates are also queued for future runs
    for sid, u in unprobed_fresh:
        rr_queue.sync_urls([u], kind="playlist", front_if_new=False)

    to_check: List[Tuple[str, str, bool]] = []
    seen_probe_urls = set()
    for sid, u in selected_fresh:
        if u not in seen_probe_urls:
            seen_probe_urls.add(u)
            to_check.append((sid, u, True))
    for sid, u in selected_recheck:
        if u not in seen_probe_urls:
            seen_probe_urls.add(u)
            to_check.append((sid, u, False))

    log(
        f"[Discovery V7.1] Repositories: {len(new_bots)} "
        f"| Fresh probed/unprobed: {len(selected_fresh)}/{len(unprobed_fresh)} "
        f"| RR Recheck probed/requeued: {len(selected_recheck)}/{requeued_unprobed} "
        f"(Queue: {len(rr_queue.queue)}, New synced: +{synced_playlists + synced_upstreams})"
    )

    results, active_playlists, upstreams, retired_urls = [], [], [], []
    fresh_retry_urls = []

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        future_map = {
            pool.submit(http_probe_url, url): (sid, url, is_fresh)
            for sid, url, is_fresh in to_check
        }

        for future in as_completed(future_map):
            sid, url, is_fresh = future_map[future]
            try:
                active, body = future.result()
            except Exception as exc:
                log(f"[Probe] Error {url}: {exc}")
                active, body = False, ""

            results.append({
                "source_id": sid,
                "endpoint": url,
                "checked": True,
                "is_active": bool(active),
            })

            if active:
                active_playlists.append(url)
                extracted = extract_upstream_links_from_text(body, url)
                upstreams.extend(extracted)
                rr_queue.mark_result(
                    url,
                    is_active=True,
                    source_id=sid,
                    kind="playlist",
                    is_fresh=is_fresh,
                )
                if extracted:
                    rr_queue.sync_urls(extracted, kind="upstream", front_if_new=False)
            else:
                rr_status = rr_queue.mark_result(
                    url,
                    is_active=False,
                    source_id=sid,
                    kind="playlist",
                    is_fresh=is_fresh,
                )
                if rr_status == "retired":
                    retired_urls.append(url)
                elif is_fresh:
                    fresh_retry_urls.append(url)

    rr_queue.save()

    stats = update_source_learning_stats(stats, results)
    save_json_file(SOURCE_STATS_JSON, stats)

    bot_map = {}
    for bot in old.get("bots", []):
        if isinstance(bot, dict) and bot.get("repo"):
            key = (
                bot.get("platform", "github") + ":" + bot["repo"]
            ).lower()
            bot_map[key] = bot

    for bot in new_bots:
        stat = stats.get(bot["source_id"], {})
        bot["reliability"] = stat.get("reliability", 0.5)
        bot["priority_weight"] = stat.get("priority_weight", 0.5)
        key = (bot["platform"] + ":" + bot["repo"]).lower()
        bot_map[key] = bot

    sorted_bots = sorted(
        bot_map.values(),
        key=lambda x: float(x.get("priority_weight") or 0.5),
        reverse=True,
    )

    retired_set = set(retired_urls)
    rr_active_set = set(rr_queue.active_urls())
    retry_set = set(fresh_retry_urls)

    merged_playlists = [
        u for u in dict.fromkeys(active_playlists + previous_playlists)
        if u not in retired_set and (u in rr_active_set or u in active_playlists or u in retry_set)
    ][:2500]

    merged_upstreams = [
        u for u in dict.fromkeys(upstreams + previous_upstreams)
        if u not in retired_set and (u in rr_active_set or u in upstreams)
    ][:5000]

    payload = {
        "updated_at": time.strftime(
            "%Y-%m-%d %H:%M:%S UTC", time.gmtime()
        ),
        "slot": f"{slot_idx + 1}/{TOTAL_SLOTS}",
        "checked_this_run": len(results),
        "active_this_run": len(active_playlists),
        "retired_this_run": len(retired_urls),
        "rr_queue_size": len(rr_queue.queue),
        "bots_count": len(sorted_bots),
        "bots": sorted_bots,
        "all_bot_playlists": merged_playlists,
        "all_upstream_sources": merged_upstreams,
    }

    save_json_file(OUT_DISCOVERED_JSON, payload)

    save_json_file(API_USAGE_JSON, {
        "updated_at": time.strftime(
            "%Y-%m-%d %H:%M:%S UTC", time.gmtime()
        ),
        "github_requests_this_run": PLATFORM_REQUEST_COUNTS["github"],
        "gitlab_requests_this_run": PLATFORM_REQUEST_COUNTS["gitlab"],
        "codeberg_requests_this_run": PLATFORM_REQUEST_COUNTS["codeberg"],
        "total_api_requests_this_run": sum(
            PLATFORM_REQUEST_COUNTS.values()
        ),
        "github_token_configured": bool(GITHUB_TOKEN),
        "limits": {
            "github_searches_per_run": GITHUB_SEARCHES_PER_RUN,
            "other_platform_searches_per_run": OTHER_PLATFORM_SEARCHES_PER_RUN,
            "max_repos_per_query": MAX_REPOS_PER_QUERY,
            "max_probes_per_run": MAX_PROBES_PER_RUN,
            "fresh_budget": fresh_budget,
            "recheck_budget": recheck_budget,
            "rr_recheck_batch_size": recheck_budget,
            "rr_max_dead_strikes": RR_MAX_DEAD_STRIKES,
            "workers": WORKERS,
        },
        "duration_seconds": round(time.time() - started, 2),
    })

    advance_and_save_slot_state(slot_idx)

    log(
        f"[Discovery V7.1] Done | Checked: {len(results)} "
        f"| Active: {len(active_playlists)} "
        f"| Fresh Retries Queued: {len(fresh_retry_urls)} "
        f"| Retired Dead: {len(retired_urls)} "
        f"| Total playlists: {len(merged_playlists)} "
        f"| Tracked sources: {len(stats)}"
    )


if __name__ == "__main__":
    main()
