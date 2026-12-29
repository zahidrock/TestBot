"""
Merge individual source M3U playlists into a deduplicated master playlist.
Usage:
    python merge_source_playlists.py [--no-check]
"""
from __future__ import annotations

import argparse
import ipaddress
import re
import socket
import time
import unicodedata
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

UA = "Mozilla/5.0"

EXTINF_RE = re.compile(r"^#EXTINF", re.IGNORECASE)


def clean_stream_url(raw_url: str) -> str:
    """Remove pipe header suffixes; keep query auth tokens."""
    url = (raw_url or "").strip().replace("\\/", "/")
    if "|" in url:
        url = url.split("|", 1)[0].strip()
    return url.strip()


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
        url = clean_stream_url(line)
        for part in line.partition("|")[2].split("&"):
            k, _, v = part.partition("=")
            opt = {"user-agent": "http-user-agent", "referer": "http-referrer",
                   "referrer": "http-referrer", "origin": "http-origin"}.get(k.lower())
            if opt and v:
                pending_props.append(f"#EXTVLCOPT:{opt}={v}")
        extinf = pending_extinf or f'#EXTINF:-1 group-title="{source_tag}",{source_tag}'
        if "group-title=" not in extinf:
            extinf = extinf.replace("#EXTINF:-1", f'#EXTINF:-1 group-title="{source_tag}"', 1)
        meta_block = "\n".join([extinf, *pending_props])
        entries.append((url, meta_block, source_tag))
        pending_extinf = None
        pending_props = []

    return entries


def key(url: str) -> str:
    """Ignore scheme/host case and default port; preserve path and query."""
    p = urlsplit(clean_stream_url(url))
    host = p.netloc.lower()
    host = host.removesuffix(":80" if p.scheme.lower() == "http" else ":443")
    return urlunsplit((p.scheme.lower(), host, p.path, p.query, ""))


def headers_for(meta: list[str], url: str) -> dict[str, str]:
    h = {"User-Agent": UA}
    names = {
        "user-agent": "User-Agent",
        "referrer": "Referer",
        "referer": "Referer",
        "origin": "Origin",
    }
    pairs = [m.split(":", 1)[1] for m in meta if m.startswith("#EXTVLCOPT:http-")]
    pairs = [p.removeprefix("http-") for p in pairs] + url.split("|")[1:]
    for part in "&".join(pairs).split("&"):
        k, _, v = part.partition("=")
        if k.lower() in names and v:
            h[names[k.lower()]] = v
    return h


def fetch(url: str, headers: dict[str, str], timeout: float) -> tuple[str, bytes]:
    host = urlsplit(url).hostname
    for info in socket.getaddrinfo(host, None):
        if not ipaddress.ip_address(info[4][0]).is_global:
            raise ValueError("private address")
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        first = r.read(4096)
        if first.lstrip().startswith(b"#EXTM3U"):
            first += r.read(1_000_000)
        return r.geturl(), first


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
                l.strip()
                for l in body.decode(errors="ignore").splitlines()
                if l.strip() and not l.startswith("#")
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
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(target)


def save_channels(path: str, items: list[dict]) -> None:
    """Save scraper results as an M3U playlist; keep previous file if empty."""
    if not items:
        return
    lines = ["#EXTM3U"]
    for it in items:
        cleaned = clean_stream_url(it.get("url") or "")
        if not cleaned:
            continue
        lines.append(
            f'#EXTINF:-1 group-title="{it.get("group") or "Unsorted"}",{it.get("name") or "Unknown"}'
        )
        for field, opt in (("referer", "http-referrer"), ("user_agent", "http-user-agent")):
            if it.get(field):
                lines.append(f"#EXTVLCOPT:{opt}={it[field]}")
        lines.append(cleaned)
    write_atomic(Path(path), "\n".join(lines) + "\n")


def build_individual(folder: Path = Path("playlists")) -> list[tuple[str, Path]]:
    """Build individual M3U files for active collectors only."""
    folder.mkdir(exist_ok=True)
    copies = {
        "cdn_discovery": "cloudfront_discovery/cloudfront_channels.m3u",
    }
    for name, src in copies.items():
        if Path(src).exists():
            write_atomic(
                folder / f"{name}.m3u",
                Path(src).read_text(encoding="utf-8", errors="ignore"),
            )
    names = ["public", "aynaott", "jagobd", "cdn_discovery", "source_discovery"]
    return [(n, folder / f"{n}.m3u") for n in names]


def channel_key(name: str) -> str:
    """Normalize channel names by removing quality tags and brackets."""
    name = re.sub(
        r"\[.*?\]|\(.*?\)|\b(?:fhd|uhd|hd|sd|4k|\d{3,4}p)\b",
        " ",
        name.lower(),
    )
    return "".join(c for c in name if unicodedata.category(c)[0] in "LMN")


def entry_name(block: str) -> str:
    """Return clean channel name or empty string if generic/domain-only."""
    meta, url = block.split("\n")[0], block.split("\n")[-1]
    name = re.sub(r'="[^"]*"', "", meta).partition(",")[2].strip()
    if name.lower() == "unknown" or (urlsplit(url).netloc and urlsplit(url).netloc in name):
        return ""
    return name


def custom_names(path: Path = Path("custom_channels.txt")) -> list[str]:
    if not path.exists():
        return []
    lines = [l.strip() for l in path.read_text(encoding="utf-8", errors="ignore").splitlines()]
    return [l.split("|")[0].strip() for l in lines if l and not l.startswith("#")]


def check_and_export(blocks: list[str], args) -> None:
    wanted = [channel_key(n) for n in custom_names()]
    # Prioritize custom channels first so they are not skipped if time runs out
    blocks = sorted(blocks, key=lambda b: channel_key(entry_name(b)) not in wanted)
    deadline = time.time() + args.max_minutes * 60

    def check(block: str):
        if time.time() >= deadline:
            return None
        lines = block.split("\n")
        start = time.time()
        return time.time() - start if alive((lines[:-1], lines[-1])) else False

    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(check, blocks))
    active = [(b, t) for b, t in zip(blocks, results) if t is not None and t is not False]
    print(
        f"[CHECK] active={len(active)} dead={sum(r is False for r in results)} "
        f"unchecked={results.count(None)}"
    )
    if not active:
        print("[CHECK] No active links found; keeping previous files.")
        return

    def save(path: str | Path, items: list[str]) -> None:
        write_atomic(Path(path), "\n".join(["#EXTM3U", *items]) + "\n")
        print(f"[SAVE] {path}: {len(items)}")

    save(args.checked, [b for b, _ in active])
    best: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: x[1]):  # fastest link first
        k = channel_key(entry_name(block))
        if k:
            best.setdefault(k, block)
    save("clean_playlist.m3u", sorted(best.values(), key=lambda b: entry_name(b).lower()))
    save("custom_playlist.m3u", [best[k] for k in dict.fromkeys(wanted) if k in best])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Merge separate M3U playlists into master playlist."
    )
    parser.add_argument("--sources", nargs="*", help="Optional source=path pairs")
    parser.add_argument("--output", type=Path, default=Path("master_playlist.m3u"))
    parser.add_argument(
        "--checked", type=Path, default=Path("playlists/checked_playlist.m3u")
    )
    parser.add_argument("--min-entries", type=int, default=1)
    parser.add_argument("--no-check", action="store_true")
    parser.add_argument("--workers", type=int, default=100)
    parser.add_argument("--max-minutes", type=float, default=90)
    args = parser.parse_args()
    individual = build_individual()

    pairs: list[tuple[str, Path]] = individual
    if args.sources:
        pairs = []
        for item in args.sources:
            if "=" in item:
                tag, p = item.split("=", 1)
                pairs.append((tag.strip(), Path(p.strip())))
            else:
                p = Path(item.strip())
                pairs.append((p.stem, p))

    seen_urls: set[str] = set()
    merged_blocks: list[str] = ["#EXTM3U"]
    counts: dict[str, int] = {}

    for tag, path in pairs:
        items = parse_m3u_entries(path, tag)
        added = 0
        for url, meta, _ in items:
            url = clean_stream_url(url)
            if not url.startswith(("http://", "https://")) or key(url) in seen_urls:
                continue
            seen_urls.add(key(url))
            merged_blocks.append(f"{meta}\n{url}")
            added += 1
        counts[tag] = added
        print(f"[MERGE] {tag}: {added} unique entries from {path}")

    total = len(seen_urls)
    print(f"[MERGE] Total unique channels: {total}")

    if total < args.min_entries:
        print(f"[MERGE] Aborting write: total {total} < min-entries {args.min_entries}")
        return 1

    output_text = "\n".join(merged_blocks) + "\n"
    write_atomic(args.output, output_text)
    if args.no_check:
        return 0

    check_and_export(merged_blocks[1:], args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
