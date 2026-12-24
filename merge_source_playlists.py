"""
Merge individual source M3U playlists into a deduplicated master playlist.
Usage:
    python merge_source_playlists.py --output playlist.m3u --last-good playlist.last_good.m3u
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

DEFAULT_SOURCES: list[tuple[str, Path]] = [
    ("cloudfront", Path("cloudfront_discovery/cloudfront_channels.m3u")),
    ("discovered", Path("discovered_imported.m3u")),
    ("synthesized_ott", Path("synthesized_ott_scraper.m3u")),
    ("synthesized_channel", Path("synthesized_channel_scraper.m3u")),
]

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


def write_atomic(target: Path, content: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(target)


def main() -> int:
    parser = argparse.ArgumentParser(description="Merge separate M3U playlists into master playlist.")
    parser.add_argument("--sources", nargs="*", help="Optional source=path pairs")
    parser.add_argument("--output", type=Path, default=Path("playlist.m3u"))
    parser.add_argument("--last-good", type=Path, default=Path("playlist.last_good.m3u"))
    parser.add_argument("--min-entries", type=int, default=1)
    args = parser.parse_args()

    pairs: list[tuple[str, Path]] = list(DEFAULT_SOURCES)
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
            key = url.strip()
            if not key or key in seen_urls:
                continue
            seen_urls.add(key)
            merged_blocks.append(f"{meta}\n{key}")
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
    write_atomic(args.last_good, output_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
