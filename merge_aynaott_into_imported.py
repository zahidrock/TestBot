#!/usr/bin/env python3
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
    try:
        output_rel = output_dir.relative_to(ROOT)
    except ValueError:
        output_rel = Path()
    if output_rel.parts and path.parts[: len(output_rel.parts)] == output_rel.parts:
        return ROOT / path
    return output_dir / path


def load_settings() -> tuple[Path, bool, int]:
    cfg = configparser.ConfigParser()
    cfg_path = ROOT / "config.ini"
    if cfg_path.exists():
        cfg.read(cfg_path, encoding="utf-8")

    merge_enabled = cfg.getboolean("Discovery", "merge_into_imported", fallback=True)
    backup_count = max(0, cfg.getint("Discovery", "backup_count", fallback=5))

    env_path = os.getenv("AYNAOTT_M3U_FILE", "").strip()
    if env_path:
        path = Path(env_path)
        source_path = path if path.is_absolute() else ROOT / path
        return source_path, merge_enabled, backup_count

    output_dir_raw = cfg.get("Output", "directory", fallback="output").strip() or "output"
    output_dir = Path(output_dir_raw)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir

    filename = cfg.get("Output", "m3u_file", fallback="aynaott_live.m3u").strip() or "aynaott_live.m3u"
    source_path = _resolve_configured_path(filename, output_dir)
    return source_path, merge_enabled, backup_count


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


def rotate_backups(imported_path: Path, backup_count: int) -> None:
    pattern = f"{imported_path.stem}.before_aynaott_*{imported_path.suffix}"
    backups = sorted(
        imported_path.parent.glob(pattern),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    for old_backup in backups[backup_count:]:
        try:
            old_backup.unlink()
        except OSError as exc:
            print(f"Warning: could not remove old backup {old_backup.name}: {exc}")


def main() -> int:
    source_path, merge_enabled, backup_count = load_settings()
    if not merge_enabled:
        print("AynaOTT merge skipped: merge_into_imported is disabled in config.ini.")
        return 0

    if not source_path.exists() or not source_path.is_file() or source_path.stat().st_size <= 0:
        print(f"AynaOTT M3U not found or empty ({source_path}); merge skipped without changing existing playlist.")
        return 0

    imported_path = ROOT / "discovered_imported.m3u"
    if imported_path.exists():
        existing_text = imported_path.read_text(encoding="utf-8-sig", errors="ignore")
    else:
        existing_text = "#EXTM3U\n"
    source_text = source_path.read_text(encoding="utf-8-sig", errors="ignore")

    existing_header, existing_entries = parse_m3u_entries(existing_text)
    _, source_entries = parse_m3u_entries(source_text)

    if not source_entries:
        print("AynaOTT M3U contains no valid EXTINF + URL entries; existing playlist preserved.")
        return 0

    # Guard against accidentally overwriting a non-empty but unparseable playlist.
    if imported_path.exists() and imported_path.stat().st_size > 0 and not existing_entries:
        if any(line.strip() and not line.strip().startswith("#") for line in existing_text.splitlines()):
            print("Warning: existing discovered_imported.m3u has unexpected format; merge aborted to preserve data.")
            return 1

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

    imported_path.parent.mkdir(parents=True, exist_ok=True)
    if imported_path.exists() and backup_count > 0:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        backup = imported_path.with_name(f"{imported_path.stem}.before_aynaott_{stamp}{imported_path.suffix}")
        shutil.copy2(imported_path, backup)
        print(f"Backup created: {backup.name}")
        rotate_backups(imported_path, backup_count)

    temp_path = imported_path.with_name(imported_path.name + ".tmp")
    with temp_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(output_lines).rstrip() + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temp_path, imported_path)

    src_label = source_path.relative_to(ROOT) if source_path.is_relative_to(ROOT) else source_path
    print(
        f"AynaOTT merge complete: source={src_label}, "
        f"added={added}, existing={len(existing_entries)}, total={len(merged_entries)}. "
        "Entry directives (including #EXTVLCOPT) were preserved."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
