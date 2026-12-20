#!/usr/bin/env python3
"""Merge output/aynaott_live.m3u into discovered_imported.m3u safely."""

from pathlib import Path


def parse_entries(path: Path):
    entries = []
    if not path.exists():
        return entries

    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("#EXTINF"):
            extinf = lines[i].rstrip()
            url = ""
            j = i + 1
            while j < len(lines):
                cand = lines[j].strip()
                if cand and not cand.startswith("#"):
                    url = cand
                    break
                j += 1
            if url:
                entries.append((extinf, url))
            i = j
        i += 1
    return entries


def main():
    ayna_path = Path("output/aynaott_live.m3u")
    imported_path = Path("discovered_imported.m3u")

    ayna_entries = parse_entries(ayna_path)
    if not ayna_entries:
        print("AynaOTT M3U empty or missing; skipping merge to protect existing state.")
        return 0

    existing_entries = parse_entries(imported_path)
    seen_urls = {url for _, url in existing_entries}

    added = 0
    merged = list(existing_entries)
    for extinf, url in ayna_entries:
        if url not in seen_urls:
            seen_urls.add(url)
            merged.append((extinf, url))
            added += 1

    out_lines = ["#EXTM3U"]
    for extinf, url in merged:
        out_lines.append(extinf)
        out_lines.append(url)

    imported_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Merged AynaOTT into {imported_path}: added {added}, total {len(merged)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
