"""
Merge individual source M3U playlists into a deduplicated master playlist.
Usage:
    python merge_source_playlists.py [--no-check]
"""
from __future__ import annotations

import argparse
import ast
import ipaddress
import re
import socket
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

UA = "Mozilla/5.0"

EXTINF_RE = re.compile(r"^#EXTINF", re.IGNORECASE)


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
        extinf = pending_extinf or f"#EXTINF:-1 group-title=\"{source_tag}\",{source_tag}"
        if "group-title=" not in extinf:
            extinf = extinf.replace("#EXTINF:-1", f"#EXTINF:-1 group-title=\"{source_tag}\"", 1)
        meta_block = "\n".join([extinf, *pending_props])
        entries.append((line, meta_block, source_tag))
        pending_extinf = None
        pending_props = []

    return entries


def txt_to_m3u(txt, out):
    if not Path(txt).exists():
        return
    lines = ["#EXTM3U"]
    for u in Path(txt).read_text(errors="ignore").split():
        if u.startswith(("http://", "https://")):
            p = urlsplit(u)
            name = f"{p.netloc} {p.path.rsplit('/', 2)[-2] if '/' in p.path[1:] else ''}".strip()
            lines += [f'#EXTINF:-1 group-title="Unsorted",{name}', u]
    Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")

def key(url):
    """scheme/host case ও default port উপেক্ষা; path ও query (token) অক্ষত"""
    p = urlsplit(url.split("|")[0])
    host = p.netloc.lower()
    host = host.removesuffix(":80" if p.scheme.lower() == "http" else ":443")
    return urlunsplit((p.scheme.lower(), host, p.path, p.query, ""))

def headers_for(meta, url):
    h = {"User-Agent": UA}
    names = {"user-agent": "User-Agent", "referrer": "Referer", "referer": "Referer", "origin": "Origin"}
    pairs = [m.split(":", 1)[1] for m in meta if m.startswith("#EXTVLCOPT:http-")]
    pairs = [p.removeprefix("http-") for p in pairs] + url.split("|")[1:]
    for part in "&".join(pairs).split("&"):
        k, _, v = part.partition("=")
        if k.lower() in names and v:
            h[names[k.lower()]] = v
    return h

def fetch(url, headers, timeout):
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

def alive(item, timeout=6):
    meta, url = item
    try:
        target, headers = url.split("|")[0], headers_for(meta, url)
        for _ in range(3):  # master -> variant -> segment
            final, body = fetch(target, headers, timeout)
            head = body.lstrip()[:200].lower()
            if not head.startswith(b"#extm3u"):
                return bool(head) and not head.startswith((b"<!doctype", b"<html", b"{"))
            uris = [l.strip() for l in body.decode(errors="ignore").splitlines()
                    if l.strip() and not l.startswith("#")]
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


def collect_auto_update(out: Path) -> None:
    """auto_update.py-এর নিজের source থেকে আনা channel; অন্য script-এর output বা পুরোনো cache নয়"""
    import auto_update as au

    jobs = [(au._parse_m3u_feed_items, u) for u in au.MULTI_SOURCE_SEEDS["public_playlist_indexes"]]
    jobs += [(au._parse_json_api_items, u) for u in au.MULTI_SOURCE_SEEDS["public_json_apis"] if u.endswith("streams.json")]
    items = []
    for parse, url in jobs:
        try:
            ok, found, reason = parse(url, "Unsorted")
            print(f"[AUTO] {url}: {len(found)} ({reason})")
            items += found
        except Exception as exc:
            print(f"[AUTO] {url}: failed ({type(exc).__name__})")
    if au.AYNAOTT_ENABLED:
        try:
            items += au.scrape_aynaott_candidates()[1]
        except Exception as exc:
            print(f"[AUTO] aynaott failed ({type(exc).__name__})")

    lines = ["#EXTM3U"]
    for it in items:
        lines.append(f'#EXTINF:-1 group-title="{it.get("group") or "Unsorted"}",{it.get("name") or "Unknown"}')
        for field, opt in (("referer", "http-referrer"), ("user_agent", "http-user-agent")):
            if it.get(field):
                lines.append(f"#EXTVLCOPT:{opt}={it[field]}")
        lines.append(it["url"])
    if items:  # সব fetch ব্যর্থ হলে আগের ফাইল থাকবে
        write_atomic(out, "\n".join(lines) + "\n")


def build_individual(folder: Path = Path("playlists")) -> list[tuple[str, Path]]:
    """প্রতিটা collector-এর জন্য আলাদা M3U"""
    folder.mkdir(exist_ok=True)
    copies = {
        "cdn_discovery": "cloudfront_discovery/cloudfront_channels.m3u",
        "source_discovery": "discovered_imported.m3u",
    }
    for name, src in copies.items():
        if Path(src).exists():
            write_atomic(folder / f"{name}.m3u", Path(src).read_text(encoding="utf-8", errors="ignore"))
    collect_auto_update(folder / "auto_update.m3u")
    txt_to_m3u("synthesized_verified_streams.txt", folder / "channel_scraper.m3u")
    module = Path("synthesized_ott_scraper.py")
    if module.exists():
        urls = []
        for node in ast.parse(module.read_text(encoding="utf-8")).body:
            target = getattr(node, "target", None) or (getattr(node, "targets", None) or [None])[0]
            if getattr(target, "id", "") == "SYNTHESIZED_VERIFIED_ENDPOINTS":
                urls = ast.literal_eval(node.value)
        tmp = folder / "analyzer.txt"
        tmp.write_text("\n".join(urls), encoding="utf-8")
        txt_to_m3u(tmp, folder / "script_analyzer.m3u")
        tmp.unlink()
    names = ["auto_update", "cdn_discovery", "source_discovery", "channel_scraper", "script_analyzer"]
    return [(n, folder / f"{n}.m3u") for n in names]


def main() -> int:
    parser = argparse.ArgumentParser(description="Merge separate M3U playlists into master playlist.")
    parser.add_argument("--sources", nargs="*", help="Optional source=path pairs")
    parser.add_argument("--output", type=Path, default=Path("master_playlist.m3u"))
    parser.add_argument("--checked", type=Path, default=Path("checked_playlist.m3u"))
    parser.add_argument("--min-entries", type=int, default=1)
    parser.add_argument("--no-check", action="store_true")
    parser.add_argument("--workers", type=int, default=60)
    parser.add_argument("--max-minutes", type=float, default=40)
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
            url = url.strip()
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

    items = [(b.split("\n")[:-1], b.split("\n")[-1]) for b in merged_blocks[1:]]
    deadline = time.time() + args.max_minutes * 60
    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(lambda i: alive(i) if time.time() < deadline else None, items))
    live = [b for b, ok in zip(merged_blocks[1:], results) if ok]
    print(f"[CHECK] live={len(live)} dead={results.count(False)} unchecked={results.count(None)}")
    if live:
        write_atomic(args.checked, "\n".join(["#EXTM3U", *live]) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
