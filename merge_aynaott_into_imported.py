from __future__ import annotations

import configparser
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_output_paths() -> tuple[Path, Path]:
    cfg_path = ROOT / "config.ini"
    m3u_rel = os.getenv("AYNAOTT_M3U_FILE", "").strip()
    json_rel = os.getenv("AYNAOTT_JSON_FILE", "").strip()

    if cfg_path.exists():
        cp = configparser.ConfigParser()
        cp.read(cfg_path, encoding="utf-8")
        if not m3u_rel:
            m3u_rel = cp.get("output", "m3u_file", fallback="aynaott_live.m3u").strip()
        if not json_rel:
            json_rel = cp.get("output", "json_file", fallback="aynaott_live.json").strip()

    m3u_path = Path(m3u_rel or "aynaott_live.m3u")
    json_path = Path(json_rel or "aynaott_live.json")
    if not m3u_path.is_absolute():
        m3u_path = ROOT / m3u_path
    if not json_path.is_absolute():
        json_path = ROOT / json_path
    return m3u_path, json_path


def resolve_source_m3u(configured_m3u: Path) -> Path | None:
    candidates = [
        configured_m3u,
        ROOT / "aynaott_live.m3u",
        ROOT / "output" / "aynaott_live.m3u",
    ]
    seen: set[Path] = set()
    for cand in candidates:
        resolved = cand.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        if cand.exists() and cand.is_file() and cand.stat().st_size > 0:
            return cand
    return None


def parse_m3u_entries(text: str) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    lines = text.splitlines()
    current_extinf: str | None = None
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            current_extinf = line
        elif line.startswith("#"):
            continue
        else:
            extinf = current_extinf or "#EXTINF:-1 group-title=\"Bangladesh TV\",AynaOTT Channel"
            entries.append((extinf, line))
            current_extinf = None
    return entries


def normalize_url_key(url: str) -> str:
    return re.sub(r"\s+", "", url.strip())


def main() -> int:
    configured_m3u, _ = load_output_paths()
    ayna_path = resolve_source_m3u(configured_m3u)
    if ayna_path is None:
        print("AynaOTT M3U not found or empty; skipping merge.")
        return 0

    imported_path = ROOT / "discovered_imported.m3u"
    existing_text = imported_path.read_text(encoding="utf-8", errors="ignore") if imported_path.exists() else ""
    existing_entries = parse_m3u_entries(existing_text)
    seen_urls = {normalize_url_key(url) for _, url in existing_entries}

    ayna_entries = parse_m3u_entries(ayna_path.read_text(encoding="utf-8", errors="ignore"))
    added = 0
    merged_entries = list(existing_entries)

    for extinf, url in ayna_entries:
        key = normalize_url_key(url)
        if not key or key in seen_urls:
            continue
        seen_urls.add(key)
        merged_entries.append((extinf, url))
        added += 1

    out_lines = ["#EXTM3U"]
    for extinf, url in merged_entries:
        out_lines.append(extinf)
        out_lines.append(url)

    tmp_path = imported_path.with_suffix(".m3u.tmp")
    tmp_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    os.replace(tmp_path, imported_path)

    print(
        f"Merged AynaOTT ({ayna_path.name}) into discovered_imported.m3u: "
        f"added {added}, total {len(merged_entries)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
