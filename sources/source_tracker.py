# ENGINE: {"output": "playlists/recovery.m3u", "priority": 55, "timeout": 8, "data": ["data/source_changes.json", "data/source_changes.md"]}
"""Historical source tracking and recovery of custom channels.

Rechecks known public playlists in turn (also ones that disappeared), records what was
added or removed, and collects every link found for the channels in custom_channels.txt.
The engine verifies those links like any other source's.
"""
import hashlib
import json
import os
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

import engine as e
from github_collector import api, fetch_bytes, is_public_url

OUTPUT = Path("playlists/recovery.m3u")
STATE = Path("data/source_changes.json")
REPORT = Path("data/source_changes.md")
MISSING = Path("data/missing_custom.txt")
PER_RUN = 150          # playlists rechecked in one run
MAX_TRACKED = 300
SAMPLE = 800           # channel fingerprints kept per playlist
TIME_LIMIT = 5 * 60


def load(path: str | Path) -> dict:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def short(text: str) -> str:
    return hashlib.sha1(text.encode()).hexdigest()[:8]


def known_urls() -> list[str]:
    found = load("data/discovered_sources.json")
    urls = [*found.get("playlists", []), *found.get("all_upstream_sources", [])]
    files = []
    for repo, info in load("data/github_playlists.json").items():
        for path, f in info.get("files", {}).items():
            if f.get("good"):
                files.append((f["good"], f"https://raw.githubusercontent.com/{repo}/{info['branch']}/{quote(path)}"))
    urls += [u for _, u in sorted(files, reverse=True)[:200]]
    return [u for u in dict.fromkeys(urls) if isinstance(u, str) and ".m3u" in u.lower()]


def search_missing() -> list[str]:
    """Ask GitHub code search for playlists naming a channel that has no working link."""
    if not os.getenv("GITHUB_TOKEN") or not MISSING.exists():
        return []
    names = [n.strip() for n in MISSING.read_text(encoding="utf-8").splitlines() if n.strip()]
    if not names:
        return []
    start = int(time.time() // 3600) % len(names)  # take turns when many are missing
    urls = []
    for name in (names[start:] + names[:start])[:8]:
        try:
            result = api("https://api.github.com/search/code?per_page=10&q=" + quote(f'"{name}" extension:m3u'))
        except Exception as exc:
            print(f"[RECOVERY] search stopped ({type(exc).__name__})")
            break
        urls += [i["html_url"].replace("https://github.com/", "https://raw.githubusercontent.com/", 1)
                 .replace("/blob/", "/", 1) for i in result.get("items", [])]
        time.sleep(7)  # code search allows about 10 requests a minute
    return list(dict.fromkeys(urls))


def read_playlist(url: str):
    """(entries, None) or (None, reason)."""
    try:
        if not is_public_url(url):
            return None, "not public"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "list.m3u"
            path.write_bytes(fetch_bytes(url))
            entries = e.parse_m3u_entries(path, "Recovery")
        return (entries, None) if entries else (None, "empty")
    except Exception as exc:
        return None, type(exc).__name__


def main() -> int:
    state = load(STATE)
    wanted = {e.channel_key(n) for n in e.custom_names()} - {""}
    searched = search_missing()
    for url in known_urls() + searched:
        state.setdefault(url, {"checked": 0, "fails": 0})
    now = int(time.time())
    # New search hits first, then the longest unchecked; failing ones wait a day per failure.
    due = sorted((u for u, s in state.items() if now - s["checked"] >= min(s["fails"], 7) * 86400),
                 key=lambda u: (not (u in searched and not state[u]["checked"]), state[u]["checked"]))[:PER_RUN]

    deadline = time.monotonic() + TIME_LIMIT
    with ThreadPoolExecutor(12) as pool:
        results = list(pool.map(lambda u: read_playlist(u) if time.monotonic() < deadline else None, due))

    rows = []
    for url, result in zip(due, results):
        if result is None:
            continue
        entries, error = result
        info = state[url]
        info["checked"] = now
        if entries is None:
            info["fails"] += 1
            info.pop("blocks", None)
            if info["fails"] == 1 and "channels" in info:
                rows.append(f"| gone ({error}) | 0 | 0 | {url} |")
            continue
        names = {short(e.channel_key(e.entry_name(f"{meta}\n{link}"))) for link, meta, _ in entries}
        sample = sorted(names)[:SAMPLE]
        old = set(info.get("channels", []))
        if old:
            added, removed = len(set(sample) - old), len(old - set(sample))
            if info["fails"] or added or removed:
                rows.append(f"| {'returned' if info['fails'] else 'changed'} | {added} | {removed} | {url} |")
        else:
            rows.append(f"| new | {len(sample)} | 0 | {url} |")
        blocks = [f"{meta}\n{link}" for link, meta, _ in entries]
        info.update(fails=0, channels=sample,
                    blocks=[b for b in blocks if e.channel_key(e.entry_name(b)) in wanted][:60])

    # Keep the useful and recently readable ones; forget what has failed for a long time.
    keep = sorted((u for u, s in state.items() if s["fails"] < 10),
                  key=lambda u: (not state[u].get("blocks"), state[u]["fails"], -state[u]["checked"]))[:MAX_TRACKED]
    state = {u: state[u] for u in keep}
    found = {b.split("\n")[-1]: b for s in state.values() for b in s.get("blocks", [])
             if e.channel_key(e.entry_name(b)) in wanted}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    e.write_atomic(OUTPUT, "\n".join(["#EXTM3U", *found.values()]) + "\n")
    e.write_atomic(STATE, json.dumps(state, separators=(",", ":")))
    e.write_atomic(REPORT, "\n".join(["# Source changes (latest run)", "",
                                      "| Status | Added | Removed | Source |", "|---|---|---|---|", *rows]) + "\n")
    print(f"[RECOVERY] rechecked={len(due)} changes={len(rows)} custom_links={len(found)} tracked={len(state)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
