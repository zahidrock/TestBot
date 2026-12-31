#!/usr/bin/env python3
# ENGINE: {"output": "playlists/github.m3u", "priority": 40, "timeout": 25, "data": ["data/github_playlists.json"]}
"""Collect channels from public IPTV lists.

  fixed iptv-org / Free-TV lists  (no size cap)
  active IPTV playlists found on GitHub  (capped)
  both -> playlists/github.m3u

"Active" means: the repo was pushed recently AND at least one sampled stream answers.
Every stream is checked again by engine.py.
"""
from __future__ import annotations

import datetime
import ipaddress
import json
import os
import re
import socket
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from engine import (
    alive, channel_database, channel_key, clean_stream_url, custom_names, entry_name, is_real_channel, key,
    parse_m3u_entries, save_channels, write_atomic,
)

OUTPUT = Path("playlists/github.m3u")
STATE = Path("data/github_playlists.json")

# Add a new fixed M3U source here, one URL per line.
PUBLIC_M3U = [
    "https://iptv-org.github.io/iptv/index.m3u",
    "https://iptv-org.github.io/iptv/countries/bd.m3u",
    "https://iptv-org.github.io/iptv/countries/in.m3u",
    "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
]
PUBLIC_JSON = "https://iptv-org.github.io/api/streams.json"

QUERIES = [
    "iptv in:name,description", "topic:iptv", "topic:m3u", "m3u playlist in:name,description",
    "m3u8 live tv in:name,description,readme", "bangla iptv", "bangladesh tv m3u",
    "bengali iptv", "sports iptv m3u8", "hindi iptv m3u",
    "kolkata iptv", "bdix iptv", "বাংলা iptv", "ott m3u playlist", "fast channels m3u", "cdn m3u8 live", "movies m3u iptv", "cartoon kids iptv", "free iptv playlist",
]

ACTIVE_DAYS = int(os.getenv("GITHUB_ACTIVE_DAYS", "30"))
SEARCH_PAGES = int(os.getenv("GITHUB_SEARCH_PAGES", "5"))
MAX_TREE_CALLS = int(os.getenv("GITHUB_MAX_TREE_CALLS", "300"))
MAX_FILES_PER_REPO = int(os.getenv("GITHUB_MAX_FILES_PER_REPO", "40"))
MAX_ENTRIES = int(os.getenv("GITHUB_MAX_ENTRIES", "25000"))
TIME_BUDGET = float(os.getenv("GITHUB_TIME_BUDGET_SEC", "720"))
MAX_FILE_BYTES = 8_000_000
SAMPLE = 5
TOP_OWNERS = 25
CHECKED = Path("playlists/checked_playlist.m3u")  # links that passed the last full check
LISTING_VERSION = 2  # bump to list every known repo again (e.g. after adding a file type)
PLAYLIST_TYPES = (".m3u", ".m3u8", ".json", ".txt")
NOT_CHANNEL_FILES = re.compile(
    r"(^|/)(node_modules/|\.|package(-lock)?\.json|tsconfig|composer|manifest\.json|requirements|license|robots)",
    re.IGNORECASE,
)
STREAM_URL = re.compile(r"^https?://\S+?(\.m3u8|\.mpd|\.ts(\?|$)|/live/|/hls/|:\d{2,5}/)", re.IGNORECASE)
URL_KEYS = ("url", "stream_url", "streamurl", "stream", "link", "src", "file", "playurl", "m3u8")
NAME_KEYS = ("name", "title", "channel_name", "channelname", "channel")


class RateLimited(Exception):
    pass


def api(url: str) -> dict:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "TestBot-IPTV"}
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            raise RateLimited(url) from exc
        raise


def search_repos(state: dict | None = None) -> dict[str, dict]:
    since = (datetime.date.today() - datetime.timedelta(days=ACTIVE_DAYS)).isoformat()
    found: dict[str, dict] = {}
    pause = 2.5 if os.getenv("GITHUB_TOKEN") else 7.0  # search API is limited per minute
    history: dict[str, list] = {}  # query -> [repos known from it, working links they gave]
    for repo in (state or {}).values():
        tally = history.setdefault(repo.get("query", ""), [0, 0])
        tally[0] += 1
        tally[1] += sum(f.get("good", 0) for f in repo.get("files", {}).values())
    for query in QUERIES:
        repos_seen, good = history.get(query, [0, 0])
        pages = 2 if repos_seen >= 10 and not good else SEARCH_PAGES  # look less where nothing works
        for page in range(1, pages + 1):
            params = urllib.parse.urlencode({
                "q": f"{query} pushed:>{since}", "sort": "updated", "per_page": 100, "page": page,
            })
            try:
                items = api(f"https://api.github.com/search/repositories?{params}").get("items", [])
            except RateLimited:
                print("[GITHUB] search rate limit reached")
                return found
            except Exception as exc:
                print(f"[GITHUB] search failed ({query}): {type(exc).__name__}")
                break
            for repo in items:
                found.setdefault(repo["full_name"], {
                    "branch": repo.get("default_branch") or "main",
                    "pushed_at": repo.get("pushed_at") or "",
                    "query": (state or {}).get(repo["full_name"], {}).get("query") or query,
                })
            time.sleep(pause)
            if len(items) < 100:
                break
    return found


def expand_owners(state: dict, found: dict[str, dict]) -> None:
    """Look at other repos of the owners whose playlists gave the most working channels."""
    score: dict[str, int] = {}
    for name, repo in state.items():
        owner = name.split("/")[0]
        score[owner] = score.get(owner, 0) + sum(f.get("good", 0) for f in repo.get("files", {}).values())
    cutoff = (datetime.date.today() - datetime.timedelta(days=ACTIVE_DAYS)).isoformat()
    added = 0
    for owner in sorted((o for o in score if score[o]), key=score.get, reverse=True)[:TOP_OWNERS]:
        try:
            repos = api(f"https://api.github.com/users/{owner}/repos?sort=pushed&per_page=30")
        except RateLimited:
            break
        except Exception:
            continue
        for repo in repos:
            pushed = repo.get("pushed_at") or ""
            if pushed[:10] >= cutoff and repo["full_name"] not in state:
                found[repo["full_name"]] = {
                    "branch": repo.get("default_branch") or "main", "pushed_at": pushed, "preferred": True}
                added += 1
    print(f"[GITHUB] {added} new repos from productive owners")


def update_state(state: dict, found: dict[str, dict]) -> None:
    """List playlist files, only for repos that are new or changed since the last run."""
    calls = 0
    order = sorted(found.items(), key=lambda kv: (kv[1].get("preferred", False), kv[1]["pushed_at"]), reverse=True)
    for name, info in order:
        old = state.get(name, {})
        if old.get("pushed_at") == info["pushed_at"] and old.get("v") == LISTING_VERSION:
            continue
        if calls >= MAX_TREE_CALLS:
            break
        calls += 1
        branch = urllib.parse.quote(info["branch"], safe="")
        try:
            tree = api(f"https://api.github.com/repos/{name}/git/trees/{branch}?recursive=1")
        except RateLimited:
            print("[GITHUB] API rate limit reached; continuing with known repos")
            break
        except Exception:
            continue
        paths = sorted(
            (
                item["path"] for item in tree.get("tree", [])
                if item.get("type") == "blob"
                and item.get("path", "").lower().endswith(PLAYLIST_TYPES)
                and not NOT_CHANNEL_FILES.search(item["path"])
                and 0 < item.get("size", 0) <= MAX_FILE_BYTES
            ),
            key=lambda p: not p.lower().endswith((".m3u", ".m3u8")),  # real playlists first
        )[:MAX_FILES_PER_REPO]
        files = old.get("files", {})
        info = {k: v for k, v in info.items() if k != "preferred"}
        state[name] = {**info, "v": LISTING_VERSION, "files": {p: files.get(p, {}) for p in paths}}
    print(f"[GITHUB] listed files for {calls} new/changed repos")


def is_public_url(url: str) -> bool:
    try:
        host = urllib.parse.urlsplit(url).hostname or ""
        return all(
            ipaddress.ip_address(i[4][0].split("%")[0]).is_global
            for i in socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
        )
    except (OSError, ValueError):
        return False


def json_channels(node, group: str = ""):
    """Yield channel dicts from any JSON shape."""
    if isinstance(node, list):
        for child in node:
            yield from json_channels(child, group)
    elif isinstance(node, dict):
        low = {str(k).lower(): v for k, v in node.items()}
        text = lambda *keys: next((str(low[k]).strip() for k in keys if isinstance(low.get(k), str) and low[k].strip()), "")
        url = next((v for k in URL_KEYS if isinstance(v := low.get(k), str) and STREAM_URL.match(v)), "")
        name = text(*NAME_KEYS)
        own_group = text("group", "group_title", "category") or group
        if url and name:
            yield {"url": url, "name": name, "group": own_group or "Unsorted",
                   "tvg_id": text("tvg_id", "tvg-id"), "referer": text("referer", "referrer"),
                   "user_agent": text("user_agent", "useragent", "user-agent")}
        for value in node.values():
            if isinstance(value, (dict, list)):
                yield from json_channels(value, name if not url and name else own_group)


def text_channels(text: str):
    """Yield channels from 'name,link' lines ('group,#genre#' starts a group)."""
    group = "Unsorted"
    for line in text.splitlines():
        name, _, url = line.strip().partition(",")
        url = url.strip()
        if url == "#genre#":
            group = name.strip() or group
        elif name.strip() and STREAM_URL.match(url):
            yield {"url": url.split("$")[0].split("#")[0], "name": name.strip(), "group": group}


def load_playlist(raw_url: str) -> list[tuple[str, str, str]]:
    req = urllib.request.Request(raw_url, headers={"User-Agent": "TestBot-IPTV"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = r.read(MAX_FILE_BYTES)
    if b"#EXT-X-TARGETDURATION" in data or b"#EXT-X-STREAM-INF" in data:
        return []  # a single HLS stream manifest, not a channel list
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "list.m3u"
        if b"#EXTINF" in data:
            path.write_bytes(data)
        else:
            text = data.decode("utf-8-sig", errors="ignore")
            if raw_url.lower().endswith(".json"):
                items = list(json_channels(json.loads(text)))
            elif raw_url.lower().endswith(".txt"):
                items = list(text_channels(text))
            else:
                return []
            if not items:
                return []
            save_channels(str(path), items)
        return parse_m3u_entries(path, "GitHub")


def fetch_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(25_000_000)


def public_m3u_items(url: str) -> list[dict]:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "list.m3u"
        path.write_bytes(fetch_bytes(url))
        entries = parse_m3u_entries(path, "Unsorted")
    items = []
    for stream_url, meta, _ in entries:
        lines = meta.split("\n")
        group = re.search(r'group-title="([^"]*)"', lines[0])
        tvg = re.search(r'tvg-id="([^"]*)"', lines[0])
        title = re.sub(r'[\w-]+="[^"]*"', "", lines[0]).partition(",")[2].strip()
        opts = dict(
            line.split(":", 1)[1].split("=", 1)
            for line in lines[1:] if line.startswith("#EXTVLCOPT:") and "=" in line
        )
        items.append({
            "url": stream_url,
            "tvg_id": tvg.group(1) if tvg else "",
            "name": title or "Channel",
            "group": group.group(1) if group else "Unsorted",
            "referer": opts.get("http-referrer", ""),
            "user_agent": opts.get("http-user-agent", ""),
        })
    return items


def public_json_items(url: str) -> list[dict]:
    return [
        {
            "url": str(rec.get("url") or ""),
            "tvg_id": "@".join(str(v) for v in (rec.get("channel"), rec.get("feed")) if v)
            if rec.get("channel") else "",
            "name": str(rec.get("title") or rec.get("channel") or "Channel"),
            "group": "Unsorted",
            "referer": str(rec.get("referrer") or ""),
            "user_agent": str(rec.get("user_agent") or ""),
        }
        for rec in json.loads(fetch_bytes(url)) if isinstance(rec, dict)
    ]


def collect_public() -> list[str]:
    unique: dict[str, dict] = {}
    for parse, url in [(public_m3u_items, u) for u in PUBLIC_M3U] + [(public_json_items, PUBLIC_JSON)]:
        try:
            items = parse(url)
        except Exception as exc:
            print(f"[PUBLIC] {url}: failed ({type(exc).__name__})")
            continue
        print(f"[PUBLIC] {url}: {len(items)}")
        for item in items:
            unique.setdefault(item["url"], item)
    print(f"[PUBLIC] unique: {len(unique)}")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "public.m3u"
        save_channels(str(path), list(unique.values()))
        return [f"{meta}\n{url}" for url, meta, _ in parse_m3u_entries(path, "Unsorted")]


def has_live_stream(entries: list[tuple[str, str, str]]) -> bool:
    step = max(1, len(entries) // SAMPLE)
    for url, meta, _ in entries[::step][:SAMPLE]:
        if is_public_url(url) and alive((meta.split("\n"), url), timeout=5):
            return True
    return False


def main() -> int:
    public = collect_public()
    try:
        state = json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        state = {}

    found = search_repos(state)
    expand_owners(state, found)
    update_state(state, found)
    working = {key(clean_stream_url(u)) for u, _, _ in parse_m3u_entries(CHECKED, "checked")}
    # The budget is for downloading playlists, so it starts after search and listing.
    deadline = time.monotonic() + TIME_BUDGET

    cutoff = (datetime.date.today() - datetime.timedelta(days=ACTIVE_DAYS)).isoformat()
    state = {n: r for n, r in state.items() if r.get("pushed_at", "") >= cutoff}
    jobs = [(n, r, p) for n, r in state.items() for p in r.get("files", {})]
    # Most working channels first, then active, then never checked, then the oldest check.
    jobs.sort(key=lambda j: (
        -j[1]["files"][j[2]].get("good", 0),
        not j[1]["files"][j[2]].get("active", False), j[1]["files"][j[2]].get("checked", 0),
    ))

    wanted = {channel_key(n) for n in custom_names()} - {""}
    filtering = bool(channel_database()[1])

    def process(job):
        name, repo, path = job
        old = repo["files"][path]
        # A file with nothing working three times in a row is retried only every three days.
        if time.monotonic() >= deadline or (
                old.get("fails", 0) >= 3 and time.time() - old.get("checked", 0) < 3 * 86400):
            return []
        raw = "https://raw.githubusercontent.com/{}/{}/{}".format(
            name, urllib.parse.quote(repo["branch"]), urllib.parse.quote(path))
        try:
            entries = load_playlist(raw)
            if filtering:  # keep only wanted-language channels, before any limit applies
                entries = [e for e in entries if is_real_channel(f"{e[1]}\n{e[0]}", wanted)]
            active = bool(entries) and has_live_stream(entries)
        except Exception:
            entries, active = [], False
        good = sum(key(clean_stream_url(u)) in working for u, _, _ in entries)
        repo["files"][path] = {
            "active": active, "checked": int(time.time()), "entries": len(entries), "good": good,
            "fails": 0 if active else old.get("fails", 0) + 1}
        return entries if active else []

    with ThreadPoolExecutor(16) as pool:
        results = list(pool.map(process, jobs))

    unique: dict[str, str] = {}
    for entries in results:
        for url, meta, _ in entries:
            unique.setdefault(key(url), f"{meta}\n{url}")
    # Custom channels go first so the size cap never drops them.
    blocks = sorted(unique.values(), key=lambda b: channel_key(entry_name(b)) not in wanted)
    blocks = blocks[:MAX_ENTRIES]

    write_atomic(STATE, json.dumps(state, ensure_ascii=False, separators=(",", ":")))
    active_count = sum(bool(r) for r in results)
    print(f"[GITHUB] repos={len(state)} playlists={len(jobs)} active={active_count} "
          f"unique={len(unique)} saved={len(blocks)}")
    # One playlist: fixed public lists first, then what the GitHub search found.
    combined = public + blocks
    if (not public or not blocks) and OUTPUT.exists():
        # One part came back empty: keep last run's entries so it does not vanish.
        previous = parse_m3u_entries(OUTPUT, "GitHub")
        combined += [f"{meta}\n{url}" for url, meta, _ in previous]
    merged: dict[str, str] = {}
    for block in combined:
        merged.setdefault(key(block.split("\n")[-1]), block)
    final = list(merged.values())
    if not public:
        final = final[:len(blocks) + 30000]  # bound growth while the public lists are down
    elif not blocks:
        final = final[:len(public) + MAX_ENTRIES]
    print(f"[GITHUB] github.m3u: {len(final)}")
    if final:
        write_atomic(OUTPUT, "\n".join(["#EXTM3U", *final]) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
