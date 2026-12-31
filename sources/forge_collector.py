# ENGINE: {"output": "playlists/forge.m3u", "priority": 45, "timeout": 10}
"""Collect channels from public IPTV playlists on GitLab, Codeberg and Gitea -> playlists/forge.m3u

Only published playlist files are read. A playlist is used when a sampled stream answers;
engine.py checks every stream again.
"""
from __future__ import annotations

import datetime
import json
import os
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from engine import channel_database, channel_key, custom_names, is_real_channel, key, write_atomic
from github_collector import MAX_FILE_BYTES, PLAYLIST_TYPES, NOT_CHANNEL_FILES, has_live_stream, load_playlist

OUTPUT = Path("playlists/forge.m3u")
QUERIES = ["iptv", "m3u", "bangla", "bdix"]
ACTIVE_DAYS = 45
MAX_REPOS_PER_HOST = 60
MAX_FILES_PER_REPO = 25
MAX_ENTRIES = 15000
TIME_BUDGET = float(os.getenv("FORGE_TIME_BUDGET_SEC", "420"))
GITEA_HOSTS = {"Codeberg": "https://codeberg.org", "Gitea": "https://gitea.com"}


def get_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "TestBot-IPTV", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.load(response)


def recent(stamp: str) -> bool:
    since = datetime.date.today() - datetime.timedelta(days=ACTIVE_DAYS)
    return str(stamp or "")[:10] >= since.isoformat()


def gitlab_repos() -> list[dict]:
    found = {}
    for query in QUERIES:
        params = urllib.parse.urlencode({
            "search": query, "order_by": "last_activity_at", "per_page": 40, "visibility": "public"})
        for p in get_json(f"https://gitlab.com/api/v4/projects?{params}"):
            if p.get("default_branch") and recent(p.get("last_activity_at")):
                found[p["id"]] = {"host": "GitLab", "id": p["id"], "name": p["path_with_namespace"],
                                  "branch": p["default_branch"]}
    return list(found.values())


def gitea_repos(host: str) -> list[dict]:
    found = {}
    for query in QUERIES:
        params = urllib.parse.urlencode({"q": query, "sort": "updated", "order": "desc", "limit": 40})
        for r in get_json(f"{GITEA_HOSTS[host]}/api/v1/repos/search?{params}").get("data", []):
            if not r.get("empty") and recent(r.get("updated_at")):
                found[r["full_name"]] = {"host": host, "name": r["full_name"],
                                         "branch": r.get("default_branch") or "main"}
    return list(found.values())


def playlist_urls(repo: dict) -> list[str]:
    """Raw URLs of the playlist files in one repository, .m3u files first."""
    branch = urllib.parse.quote(repo["branch"], safe="")
    if repo["host"] == "GitLab":
        tree = get_json(f"https://gitlab.com/api/v4/projects/{repo['id']}/repository/tree"
                        f"?recursive=true&per_page=100&ref={branch}")
        raw = f"https://gitlab.com/{repo['name']}/-/raw/{branch}/"
    else:
        base = GITEA_HOSTS[repo["host"]]
        tree = get_json(f"{base}/api/v1/repos/{repo['name']}/git/trees/{branch}?recursive=true").get("tree", [])
        raw = f"{base}/{repo['name']}/raw/branch/{branch}/"
    paths = [
        i["path"] for i in tree
        if i.get("type") == "blob" and i.get("path", "").lower().endswith(PLAYLIST_TYPES)
        and not NOT_CHANNEL_FILES.search(i["path"]) and i.get("size", 0) <= MAX_FILE_BYTES
    ]
    paths.sort(key=lambda p: not p.lower().endswith((".m3u", ".m3u8")))
    return [raw + urllib.parse.quote(p) for p in paths[:MAX_FILES_PER_REPO]]


def main() -> int:
    deadline = time.monotonic() + TIME_BUDGET
    repos: list[dict] = []
    for host, search in [("GitLab", gitlab_repos), *((h, lambda h=h: gitea_repos(h)) for h in GITEA_HOSTS)]:
        try:
            hits = search()[:MAX_REPOS_PER_HOST]
            print(f"[FORGE] {host}: {len(hits)} active repos")
            repos += hits
        except Exception as exc:
            print(f"[FORGE] {host} search failed: {type(exc).__name__}")

    wanted = {channel_key(n) for n in custom_names()} - {""}
    filtering = bool(channel_database()[1])

    def process(repo: dict) -> list:
        out = []
        try:
            urls = playlist_urls(repo)
        except Exception:
            return out
        for url in urls:
            if time.monotonic() >= deadline:
                break
            try:
                entries = load_playlist(url)
                if filtering:
                    entries = [e for e in entries if is_real_channel(f"{e[1]}\n{e[0]}", wanted)]
                if entries and has_live_stream(entries):
                    out += entries
            except Exception:
                continue
        return out

    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(process, repos))
    unique: dict[str, str] = {}
    for entries in results:
        for url, meta, _ in entries:
            unique.setdefault(key(url), f"{meta}\n{url}")
    blocks = list(unique.values())[:MAX_ENTRIES]
    print(f"[FORGE] productive repos={sum(bool(r) for r in results)} saved={len(blocks)}")
    if blocks:  # keep last run's file if nothing came back
        write_atomic(OUTPUT, "\n".join(["#EXTM3U", *blocks]) + "\n")
    elif not OUTPUT.exists():
        write_atomic(OUTPUT, "#EXTM3U\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
