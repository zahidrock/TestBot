"""Main engine: runs every source, merges, checks streams and writes the playlists.

Add a source: drop a .py file into sources/ with one line like
    # ENGINE: {"output": "playlists/name.m3u", "priority": 100, "timeout": 10}
Optional keys: "group" ("build" or "discovery"), "data" (files to commit), "args".
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import re
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

UA = "Mozilla/5.0"
EXTINF_RE = re.compile(r"^#EXTINF", re.IGNORECASE)
ATTR_RE = re.compile(r'\s+[a-zA-Z0-9_-]+="[^"]*"')


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


ROOT = Path(__file__).resolve().parents[1]  # repo root
HOST_PRIORITY = {"gpcdn.net": 20}  # host rule for custom channels (smaller = preferred)
ENGINE_RE = re.compile(r"^# ENGINE: (\{.*\})\s*$", re.MULTILINE)
BUILD_LIMIT_MIN = 105  # keep below the workflow job timeout (120)
MAX_CHECK_MIN = 70


def load_sources() -> list[dict]:
    """Every sources/*.py with an '# ENGINE: {...}' line is a source. Nothing else to register."""
    found = []
    for path in sorted((ROOT / "sources").glob("*.py")):
        match = ENGINE_RE.search(path.read_text(encoding="utf-8", errors="ignore"))
        if not match:
            continue
        try:
            conf = json.loads(match.group(1))
            found.append({
                "script": path,
                "group": conf.get("group", "build"),
                "output": Path(conf["output"]),
                "data": conf.get("data", []),
                "args": conf.get("args", []),
                "priority": int(conf.get("priority", 100)),
                "timeout": float(conf.get("timeout", 10)),
            })
        except (ValueError, KeyError, TypeError) as exc:
            print(f"[ENGINE] bad ENGINE line in {path.name}: {exc}")
    return found


def run_sources(group: str) -> None:
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join([str(ROOT), str(ROOT / "sources"), env.get("PYTHONPATH", "")])
    for src in load_sources():
        if src["group"] != group:
            continue
        name = src["script"].name
        print(f"[ENGINE] running {name}", flush=True)
        try:
            code = subprocess.run(
                [sys.executable, str(src["script"]), *map(str, src["args"])],
                env=env, timeout=src["timeout"] * 60,
            ).returncode
            print(f"[ENGINE] {name} exit={code}", flush=True)
        except subprocess.TimeoutExpired:
            print(f"[ENGINE] {name} timed out after {src['timeout']:g} min", flush=True)


def commit(group: str) -> int:
    """Commit what this group produced, then push (this run's copy wins on conflicts)."""
    paths = []
    for src in load_sources():
        if src["group"] == group:
            paths += [str(src["output"]), *src["data"]]
    if group == "build":
        paths += ["master_playlist.m3u", "clean_playlist.m3u", "custom_playlist.m3u",
                  "playlists/checked_playlist.m3u"]
    paths = [p for p in paths if Path(p).exists()]

    def git(*args: str) -> int:
        return subprocess.run(["git", *args]).returncode

    git("config", "user.name", "github-actions[bot]")
    git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    if not paths or git("add", "-f", "--", *paths) != 0:
        return 1 if paths else 0
    if git("diff", "--cached", "--quiet") == 0:
        print("[ENGINE] nothing to commit")
        return 0
    if git("commit", "-m", f"chore: update {group} playlists [skip ci]") != 0:
        return 1
    branch = os.getenv("GITHUB_REF_NAME", "main")
    for attempt in range(1, 6):
        if git("pull", "--rebase", "--autostash", "-X", "theirs", "origin", branch) == 0:
            if git("push", "origin", f"HEAD:{branch}") == 0:
                return 0
        else:
            git("rebase", "--abort")
        time.sleep(attempt * 3)
    print("[ENGINE] push failed after 5 attempts")
    return 1


def clean_stream_url(raw_url: str) -> str:
    """Remove pipe header suffixes; keep query auth tokens."""
    url = (raw_url or "").strip().replace("\\/", "/")
    if "|" in url:
        url = url.split("|", 1)[0].strip()
    return url.strip()


def _parse_kv_headers(raw_spec: str) -> dict[str, str]:
    found: dict[str, str] = {}
    mapping = {
        "user-agent": "User-Agent",
        "http-user-agent": "User-Agent",
        "referrer": "Referer",
        "referer": "Referer",
        "http-referrer": "Referer",
        "origin": "Origin",
        "http-origin": "Origin",
    }
    for part in raw_spec.split("&"):
        if "=" not in part:
            continue
        k, v = part.split("=", 1)
        header_name = mapping.get(k.strip().lower())
        if header_name and v.strip():
            found[header_name] = v.strip()
    return found


def parse_m3u_entries(path: Path, source_tag: str) -> list[tuple[str, str, str]]:
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    entries: list[tuple[str, str, str]] = []
    pending_extinf: str | None = None
    pending_props: list[str] = []

    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#EXTM3U"):
            continue
        if EXTINF_RE.match(line):
            pending_extinf = line
            pending_props = []
            continue
        if line.startswith("#"):
            pending_props.append(line)
            continue

        pipe_extra = line.partition("|")[2]
        url = clean_stream_url(line)
        if not url.lower().startswith(("http://", "https://")):
            pending_extinf = None
            pending_props = []
            continue

        if pipe_extra:
            parsed_pipe = _parse_kv_headers(pipe_extra)
            vlc_map = {
                "Referer": "http-referrer",
                "User-Agent": "http-user-agent",
                "Origin": "http-origin",
            }
            for h_key, h_val in parsed_pipe.items():
                opt_name = vlc_map.get(h_key)
                if opt_name and not any(p.startswith(f"#EXTVLCOPT:{opt_name}=") for p in pending_props):
                    pending_props.append(f"#EXTVLCOPT:{opt_name}={h_val}")

        extinf = pending_extinf or f'#EXTINF:-1 group-title="{source_tag}",{source_tag}'
        if "group-title=" not in extinf:
            if "," in extinf:
                prefix, suffix = extinf.split(",", 1)
                extinf = f'{prefix} group-title="{source_tag}",{suffix}'
            else:
                extinf = f'{extinf} group-title="{source_tag}"'

        meta_block = "\n".join([extinf, *pending_props])
        entries.append((url, meta_block, source_tag))
        pending_extinf = None
        pending_props = []

    return entries


def key(url: str) -> str:
    """Ignore scheme/host case and default port; preserve path and query."""
    p = urlsplit(clean_stream_url(url))
    scheme = p.scheme.lower()
    host = p.netloc.lower()
    if scheme == "http" and host.endswith(":80"):
        host = host[:-3]
    elif scheme == "https" and host.endswith(":443"):
        host = host[:-4]
    return urlunsplit((scheme, host, p.path, p.query, ""))


def headers_for(meta: list[str], raw_url: str) -> dict[str, str]:
    h = {"User-Agent": UA}
    for m in meta:
        if m.startswith("#EXTVLCOPT:"):
            spec = m.split(":", 1)[1].strip()
            h.update(_parse_kv_headers(spec))
    if "|" in raw_url:
        h.update(_parse_kv_headers(raw_url.split("|", 1)[1]))
    return h


def fetch(url: str, headers: dict[str, str], timeout: float, max_redirects: int = 4) -> tuple[str, bytes]:
    current_url = clean_stream_url(url)
    opener = urllib.request.build_opener(_NoRedirectHandler())

    for _ in range(max_redirects + 1):
        scheme = urlsplit(current_url).scheme.lower()
        if scheme not in ("http", "https"):
            raise ValueError(f"Unsupported URL scheme: {scheme}")
        req = urllib.request.Request(current_url, headers=headers)
        try:
            with opener.open(req, timeout=timeout) as r:
                first = r.read(4096)
                if first.lstrip().startswith(b"#EXTM3U"):
                    first += r.read(250_000)
                return r.geturl(), first
        except urllib.error.HTTPError as err:
            if err.code in (301, 302, 303, 307, 308):
                location = err.headers.get("Location")
                err.close()
                if not location:
                    raise
                current_url = urljoin(current_url, location.strip())
                continue
            err.close()
            raise
    raise ValueError("Too many redirects")


def alive(item: tuple[list[str], str], timeout: float = 6) -> bool:
    meta, url = item
    try:
        target, headers = clean_stream_url(url), headers_for(meta, url)
        for _ in range(3):  # master -> variant -> segment
            final, body = fetch(target, headers, timeout)
            head = body.lstrip()[:200].lower()
            if not head.startswith(b"#extm3u"):
                return bool(head) and not head.startswith((b"<!doctype", b"<html", b"{"))
            uris = [
                line.strip()
                for line in body.decode("utf-8", errors="ignore").splitlines()
                if line.strip() and not line.startswith("#")
            ]
            if not uris:
                return False
            is_master = b"#EXT-X-STREAM-INF" in body
            target = urljoin(final, uris[0] if is_master else uris[-1])
        fetch(target, headers, timeout)
        return True
    except Exception:
        return False


def write_atomic(target: Path, content: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(f".{target.name}.{time.time_ns()}.tmp")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(target)


def save_channels(path: str, items: list[dict]) -> None:
    """Save scraper results as an M3U playlist; keep previous file if empty."""
    if not items:
        return
    lines = ["#EXTM3U"]
    for it in items:
        cleaned = clean_stream_url(it.get("url") or "")
        if not cleaned.lower().startswith(("http://", "https://")):
            continue
        group = (it.get("group") or "Unsorted").replace('"', "'")
        name = (it.get("name") or "Unknown").replace("\r", " ").replace("\n", " ").strip()
        lines.append(f'#EXTINF:-1 group-title="{group}",{name}')
        for field, opt in (("referer", "http-referrer"), ("user_agent", "http-user-agent")):
            val = (it.get(field) or "").strip()
            if val:
                lines.append(f"#EXTVLCOPT:{opt}={val}")
        lines.append(cleaned)
    if len(lines) > 1:
        write_atomic(Path(path), "\n".join(lines) + "\n")


def channel_key(name: str) -> str:
    """Normalize channel names by removing quality tags and brackets."""
    cleaned = re.sub(
        r"\[.*?\]|\(.*?\)|\b(?:fhd|uhd|hd|sd|4k|\d{3,4}p)\b",
        " ",
        (name or "").lower(),
    )
    return "".join(c for c in cleaned if unicodedata.category(c)[0] in "LMN")


def entry_name(block: str) -> str:
    """Return clean channel name or empty string if generic/domain-only."""
    parts = block.split("\n")
    meta = parts[0]
    url = parts[-1]
    cleaned_meta = ATTR_RE.sub("", meta)
    name = cleaned_meta.partition(",")[2].strip()
    host = (urlsplit(clean_stream_url(url)).hostname or "").lower()
    if not name or name.lower() == "unknown" or (host and host in name.lower()):
        return ""
    return name


def custom_names(path: Path = Path("custom_channels.txt")) -> list[str]:
    if not path.exists():
        return []
    lines = [line.strip() for line in path.read_text(encoding="utf-8", errors="ignore").splitlines()]
    return [line.split("|", 1)[0].strip() for line in lines if line and not line.startswith("#")]


def custom_source_rank():
    """Rank a custom-channel link by its source's priority, or by HOST_PRIORITY."""
    priorities: dict[str, int] = {}
    for src in load_sources():
        for url, _, _ in parse_m3u_entries(src["output"], src["script"].stem):
            u_key = key(clean_stream_url(url))
            priorities[u_key] = min(src["priority"], priorities.get(u_key, src["priority"]))

    def rank(block: str) -> int:
        url = block.split("\n")[-1]
        host = (urlsplit(url).hostname or "").lower()
        best = priorities.get(key(url), 1000)
        for domain, priority in HOST_PRIORITY.items():
            if host == domain or host.endswith("." + domain):
                best = min(best, priority)
        return best

    return rank


def check_and_export(blocks: list[str], args) -> None:
    wanted = [channel_key(n) for n in custom_names() if channel_key(n)]
    wanted_set = set(wanted)
    blocks = sorted(blocks, key=lambda b: channel_key(entry_name(b)) not in wanted_set)
    deadline = time.monotonic() + max(0.0, args.max_minutes) * 60.0

    def check(block: str):
        if time.monotonic() >= deadline:
            return None
        lines = block.split("\n")
        start = time.monotonic()
        return (time.monotonic() - start) if alive((lines[:-1], lines[-1])) else False

    workers = max(1, min(args.workers, 64))
    with ThreadPoolExecutor(workers) as pool:
        results = list(pool.map(check, blocks))

    active = [(b, t) for b, t in zip(blocks, results) if t is not None and t is not False]
    dead_count = sum(r is False for r in results)
    unchecked_count = results.count(None)
    print(f"[CHECK] active={len(active)} dead={dead_count} unchecked={unchecked_count}")
    if not active:
        print("[CHECK] No active links found; keeping previous files.")
        return

    def save(path: str | Path, items: list[str]) -> None:
        write_atomic(Path(path), "\n".join(["#EXTM3U", *items]) + "\n")
        print(f"[SAVE] {path}: {len(items)}")

    save(args.checked, [b for b, _ in active])
    best: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: x[1]):
        k = channel_key(entry_name(block))
        if k:
            best.setdefault(k, block)
    save("clean_playlist.m3u", sorted(best.values(), key=lambda b: entry_name(b).lower()))
    # Custom channels first, in custom_channels.txt order; then the rest of the clean list.
    # Per custom channel: best source first, then the fastest link within that source.
    rank = custom_source_rank()
    preferred: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: (rank(x[0]), x[1])):
        k = channel_key(entry_name(block))
        if k in wanted_set:
            preferred.setdefault(k, block)
    top = [preferred[k] for k in dict.fromkeys(wanted) if k in preferred]
    rest = sorted(
        (b for k, b in best.items() if k not in wanted_set),
        key=lambda b: entry_name(b).lower(),
    )
    save("custom_playlist.m3u", top + rest)


def build(args) -> int:
    """Merge every source playlist (best priority first), check streams, export."""
    seen_urls: set[str] = set()
    blocks: list[str] = []
    for src in sorted(load_sources(), key=lambda x: x["priority"]):
        tag, path = src["script"].stem, src["output"]
        added = 0
        for url, meta, _ in parse_m3u_entries(path, tag):
            cleaned = clean_stream_url(url)
            if not cleaned.lower().startswith(("http://", "https://")):
                continue
            u_key = key(cleaned)
            if u_key in seen_urls:
                continue
            seen_urls.add(u_key)
            blocks.append(f"{meta}\n{cleaned}")
            added += 1
        print(f"[MERGE] {tag}: {added} unique entries from {path}")

    print(f"[MERGE] Total unique channels: {len(blocks)}")
    if not blocks:
        print("[MERGE] Nothing to merge; keeping previous files.")
        return 1
    write_atomic(args.output, "\n".join(["#EXTM3U", *blocks]) + "\n")
    if not args.no_check:
        check_and_export(blocks, args)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="IPTV main engine")
    parser.add_argument("command", choices=["list", "discovery", "build", "commit"])
    parser.add_argument("group", nargs="?", choices=["discovery", "build"])
    parser.add_argument("--no-collect", action="store_true", help="build from existing files")
    parser.add_argument("--output", type=Path, default=Path("master_playlist.m3u"))
    parser.add_argument("--checked", type=Path, default=Path("playlists/checked_playlist.m3u"))
    parser.add_argument("--no-check", action="store_true")
    parser.add_argument("--workers", type=int, default=32)
    parser.add_argument("--max-minutes", type=float, default=None)
    args = parser.parse_args()
    os.chdir(ROOT)

    if args.command == "list":
        for src in load_sources():
            print(f"{src['group']:9} {src['priority']:4} {src['script'].name} -> {src['output']}")
        return 0
    if args.command == "commit":
        if not args.group:
            parser.error("commit needs a group: discovery or build")
        return commit(args.group)
    if args.command == "discovery":
        run_sources("discovery")
        return 0

    started = time.monotonic()
    if not args.no_collect:
        run_sources("build")
    if args.max_minutes is None:
        # Whatever the collectors used comes out of the checking time.
        used = (time.monotonic() - started) / 60
        args.max_minutes = max(10.0, min(MAX_CHECK_MIN, BUILD_LIMIT_MIN - used))
    return build(args)


if __name__ == "__main__":
    raise SystemExit(main())
