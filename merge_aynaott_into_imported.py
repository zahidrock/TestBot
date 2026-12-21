from __future__ import annotations

import configparser
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _resolve_configured_path(value: str, output_dir: Path) -> Path:
    path = Path(value or "")
    if path.is_absolute():
        return path
    # If the configured filename already starts with the output directory,
    # resolve it from the repository root instead of duplicating the folder.
    try:
        path.relative_to(output_dir)
        return ROOT / path
    except ValueError:
        return ROOT / output_dir / path


def load_output_path() -> Path:
    env_path = os.getenv("AYNAOTT_M3U_FILE", "").strip()
    if env_path:
        path = Path(env_path)
        return path if path.is_absolute() else ROOT / path

    cfg = configparser.ConfigParser()
    cfg_path = ROOT / "config.ini"
    if cfg_path.exists():
        cfg.read(cfg_path, encoding="utf-8")

    output_dir_raw = cfg.get("Output", "directory", fallback="output").strip() or "output"
    output_dir = Path(output_dir_raw)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir

    filename = cfg.get("Output", "m3u_file", fallback="aynaott_live.m3u").strip()
    configured = Path(filename or "aynaott_live.m3u")
    if configured.is_absolute():
        return configured
    try:
        output_rel = output_dir.relative_to(ROOT)
    except ValueError:
        output_rel = Path()
    if output_rel.parts and configured.parts[: len(output_rel.parts)] == output_rel.parts:
        return ROOT / configured
    return output_dir / configured


def parse_m3u_entries(text: str) -> tuple[list[str], list[tuple[list[str], str]]]:
    """Return playlist preamble and complete EXTINF blocks, retaining VLC/Kodi directives."""
    preamble: list[str] = []
    entries: list[tuple[list[str], str]] = []
    current: list[str] | None = None

    for raw in text.replace("\ufeff", "").splitlines():
        line = raw.strip()
        if line.upper().startswith("#EXTINF"):
            if current is not None:
                url = next((x.strip() for x in current if x.strip() and not x.lstrip().startswith("#")), "")
                if url:
                    entries.append((current, url))
            current = [raw.rstrip()]
        elif current is None:
            preamble.append(raw.rstrip())
        else:
            current.append(raw.rstrip())

    if current is not None:
        url = next((x.strip() for x in current if x.strip() and not x.lstrip().startswith("#")), "")
        if url:
            entries.append((current, url))

    return preamble, entries


def normalize_url_key(url: str) -> str:
    return "".join(str(url or "").strip().split())


def main() -> int:
    source_path = load_output_path()
    if not source_path.exists() or not source_path.is_file() or source_path.stat().st_size <= 0:
        print(f"AynaOTT M3U not found or empty ({source_path}); merge skipped without changing existing playlist.")
        return 0

    imported_path = ROOT / "discovered_imported.m3u"
    existing_text = imported_path.read_text(encoding="utf-8-sig", errors="ignore") if imported_path.exists() else "#EXTM3U\n"
    source_text = source_path.read_text(encoding="utf-8-sig", errors="ignore")

    existing_header, existing_entries = parse_m3u_entries(existing_text)
    _, source_entries = parse_m3u_entries(source_text)
    if not source_entries:
        print("AynaOTT M3U contains no valid EXTINF + URL entries; existing playlist preserved.")
        return 0

    seen_urls = {normalize_url_key(url) for _, url in existing_entries if normalize_url_key(url)}
    merged_entries = list(existing_entries)
    added = 0
    for block, url in source_entries:
        key = normalize_url_key(url)
        if not key or key in seen_urls:
            continue
        seen_urls.add(key)
        merged_entries.append((block, url))
        added += 1

    if added == 0:
        print(f"AynaOTT merge: no new URLs; existing {len(existing_entries)} entries left unchanged.")
        return 0

    preamble = [line for line in existing_header if line.strip()]
    if not any(line.strip().upper().startswith("#EXTM3U") for line in preamble):
        preamble.insert(0, "#EXTM3U")

    output_lines = list(preamble)
    for block, _ in merged_entries:
        output_lines.extend(block)

    # Guard against accidental truncation before replacing the original file.
    if len(merged_entries) < len(existing_entries):
        raise RuntimeError("Merge safety check failed: merged entry count is below the existing count.")

    imported_path.parent.mkdir(parents=True, exist_ok=True)
    if imported_path.exists():
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        backup = imported_path.with_name(f"{imported_path.stem}.before_aynaott_{stamp}{imported_path.suffix}")
        shutil.copy2(imported_path, backup)
        print(f"Backup created: {backup.name}")

    temp_path = imported_path.with_name(imported_path.name + ".tmp")
    with temp_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(output_lines).rstrip() + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temp_path, imported_path)

    print(
        f"AynaOTT merge complete: source={source_path.relative_to(ROOT) if source_path.is_relative_to(ROOT) else source_path}, "
        f"added={added}, existing={len(existing_entries)}, total={len(merged_entries)}. "
        "Entry directives (including #EXTVLCOPT) were preserved."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
