"""What the engine learns between runs (data/learning.json). Not a source: it has no ENGINE line.

tracking        - how many links each source gave, and how many of them worked
recovery        - restore a source file that suddenly collapsed; retry old custom-channel links
prioritization  - sources with a better success rate are checked and chosen first
adaptive        - a source that gives nothing working runs less often
"""
from __future__ import annotations

import datetime
import hashlib
import json
import time
from pathlib import Path

STORE = Path("data/learning.json")
REPORT = Path("data/source_report.md")
KEEP_RUNS = 20
DROP_RATIO = 0.3      # output below 30% of the previous file counts as a failure
MAX_RESTORES = 3      # after this many in a row, the smaller result is accepted
IDLE_RUNS = 5         # runs without one working link before a source is slowed down
IDLE_EVERY = 4        # ... to one run in this many
MEMORY_DAYS = 7       # how long a working custom-channel link is remembered
LINKS_PER_CHANNEL = 3
KNOWN_DAYS = 14       # a link unseen this long counts as new again


def load() -> dict:
    try:
        data = json.loads(STORE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    data.setdefault("sources", {})
    data.setdefault("custom", {})
    return data


def save(data: dict) -> None:
    STORE.parent.mkdir(parents=True, exist_ok=True)
    STORE.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def source(data: dict, name: str) -> dict:
    return data["sources"].setdefault(name, {"runs": [], "restores": 0, "skips": 0})


def should_run(data: dict, name: str) -> bool:
    info = source(data, name)
    judged = [r for r in info["runs"] if r.get("checked")][-IDLE_RUNS:]
    if len(judged) < IDLE_RUNS or any(r.get("active") for r in judged):
        return True
    info["skips"] += 1
    return info["skips"] % IDLE_EVERY == 0


def snapshot(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def finish_run(data: dict, name: str, path: Path, previous: str | None, ok: bool, seconds: float) -> None:
    """Record a collector run, and put the old file back if the new one collapsed."""
    info = source(data, name)
    new = snapshot(path)
    count = (new or "").count("#EXTINF")
    before = (previous or "").count("#EXTINF")
    collapsed = before >= 20 and count < before * DROP_RATIO
    if collapsed and info["restores"] < MAX_RESTORES:
        path.write_text(previous, encoding="utf-8")
        info["restores"] += 1
        print(f"[LEARN] {name}: output fell from {before} to {count}; restored the previous file")
    else:
        info["restores"] = 0
    info["runs"] = (info["runs"] + [{
        "time": int(time.time()), "ok": ok, "links": count, "seconds": round(seconds)}])[-KEEP_RUNS:]


def score(data: dict, name: str) -> float:
    """Share of this source's checked links that worked in its last 10 runs (0.5 while unknown)."""
    runs = source(data, name)["runs"][-10:]
    active = sum(r.get("active", 0) for r in runs)
    checked = sum(r.get("checked", 0) for r in runs)
    # A source that keeps bringing links nobody had before gets up to 25% more.
    new = sum(r.get("new", 0) for r in runs if "new" in r)
    seen = sum(r.get("active", 0) for r in runs if "new" in r)
    return (active + 1) / (checked + 2) * (1 + 0.25 * min(1.0, new / seen if seen else 0.0))


def record_results(data: dict, links: dict[str, set], good: set, bad: set) -> None:
    now = int(time.time())
    known = {k: t for k, t in data.get("known", {}).items() if now - t < KNOWN_DAYS * 86400}
    ids = {k: hashlib.sha1(k.encode()).hexdigest()[:10] for k in good}
    first_run = not known
    for name, keys in links.items():
        info = source(data, name)
        if not info["runs"] or "checked" in info["runs"][-1]:
            info["runs"] = (info["runs"] + [{"time": int(time.time()), "links": len(keys)}])[-KEEP_RUNS:]
        info["runs"][-1].update(active=len(keys & good), checked=len(keys & (good | bad)))
        if not first_run:
            info["runs"][-1]["new"] = sum(ids[k] not in known for k in keys & good)
    known.update({i: now for i in ids.values()})
    data["known"] = known


def remember(data: dict, channel: str, block: str) -> None:
    url = block.split("\n")[-1]
    old = [m for m in data["custom"].get(channel, []) if m["block"].split("\n")[-1] != url]
    data["custom"][channel] = [{"block": block, "seen": int(time.time())}, *old][:LINKS_PER_CHANNEL]


def recall(data: dict, wanted: set) -> list[str]:
    """Links that worked recently, so a channel survives a source having a bad day."""
    oldest = time.time() - MEMORY_DAYS * 86400
    data["custom"] = {
        k: kept for k, v in data["custom"].items()
        if k in wanted and (kept := [m for m in v if m["seen"] >= oldest])
    }
    return [m["block"] for v in data["custom"].values() for m in v]


def write_report(data: dict) -> None:
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rows = [f"# Source performance ({today})", "",
            "| Source | Links | Checked | Working | New | Score | Last run |", "|---|---|---|---|---|---|---|"]
    for name in sorted(data["sources"], key=lambda n: score(data, n), reverse=True):
        runs = data["sources"][name]["runs"]
        if not runs:
            continue
        last = runs[-1]
        state = "failed" if last.get("ok") is False else "ok"
        rows.append(f"| {name} | {last.get('links', 0)} | {last.get('checked', 0)} | "
                    f"{last.get('active', 0)} | {last.get('new', '-')} | {score(data, name):.0%} | {state} |")
    REPORT.write_text("\n".join(rows) + "\n", encoding="utf-8")
