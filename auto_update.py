import hashlib
import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

PLAYLIST_OUTPUT = Path("playlist.m3u8")
CUSTOM_PLAYLIST_FILE = Path("custom_playlist.m3u")
SNAPSHOT_FILE = Path(".playlist_last_good.m3u")
CHECKPOINT_FILE = Path(".update_checkpoint.json")
BACKUP_DIR = Path("backups")
SOURCE_HEALTH_FILE = Path("source_health.json")

# Allowed countries for English channels should not be treated as foreign drops
ENGLISH_ALLOWED_COUNTRIES = {"australia", "au", "uk", "united kingdom", "us", "usa", "canada"}

FOREIGN_COUNTRY_TAG_RE = re.compile(
    r"\b(?:foreign|br|brazil|ru|russia|de|germany|fr|france|es|spain|it|italy|jp|japan|kr|korea)\b",
    re.IGNORECASE,
)

DEFAULT_EXPORT_CATEGORIES = {
    "Bangla",
    "Bangladesh",
    "India",
    "Hindi",
    "English",
    "Sports",
    "Kids",
    "News",
    "Movies",
    "Music",
    "Unclassified",
}


def is_foreign_country_tag(tag_text: str, category: str) -> bool:
    if not tag_text:
        return False
    lowered = tag_text.strip().lower()
    if category.lower() == "english" and lowered in ENGLISH_ALLOWED_COUNTRIES:
        return False
    return bool(FOREIGN_COUNTRY_TAG_RE.search(lowered))


def classify_by_language_and_name(
    channel_name: str,
    group_title: str = "",
    country_tag: str = "",
) -> str:
    """
    Never drop channels by language during discovery/classification.
    Unknown or unmatched channels fall back to 'Unclassified'.
    """
    combined = f"{channel_name} {group_title}".lower()

    if is_foreign_country_tag(country_tag, category="general"):
        # Keep tagged unless explicitly filtered at export time
        pass

    rules: List[Tuple[str, List[str]]] = [
        ("Bangla", ["bangla", "bengali", "bd", "dhaka", "bTV", "somoy", "jamuna", "ekattor", "channel 24", "jalsha", "zee bangla"]),
        ("Sports", ["sport", "cricket", "football", "soccer", "t sports", "sony ten", "star sports"]),
        ("Kids", ["kids", "cartoon", "nick", "disney", "pogo", "sonic"]),
        ("News", ["news", "সংবাদ", "খবর"]),
        ("Hindi", ["hindi", "bollywood", "zee tv", "star plus", "colors"]),
        ("English", ["english", "hbo", "bbc", "cnn", "fox"]),
        ("Arabic", ["arabic", "aljazeera", "mbc"]),
        ("Urdu", ["urdu", "ary", "geo"]),
        ("Tamil", ["tamil", "sun tv", "vijay"]),
        ("Telugu", ["telugu", "gemini", "etv"]),
        ("Malayalam", ["malayalam", "asianet"]),
        ("Marathi", ["marathi", "zee marathi"]),
        ("Punjabi", ["punjabi", "ptc"]),
        ("Gujarati", ["gujarati", "colors gujarati"]),
        ("Odia", ["odia", "tarang"]),
        ("Assamese", ["assamese", "rang"]),
    ]

    for category, keywords in rules:
        if any(kw.lower() in combined for kw in keywords):
            if is_foreign_country_tag(country_tag, category=category):
                return "Unclassified"
            return category

    return "Unclassified"


def apply_export_filter(
    entries: List[Dict[str, str]],
    allowed_categories: Set[str] | None = None,
) -> List[Dict[str, str]]:
    """Control which categories are exported to the final playlist."""
    allowed = allowed_categories if allowed_categories is not None else DEFAULT_EXPORT_CATEGORIES
    filtered: List[Dict[str, str]] = []
    for entry in entries:
        cat = entry.get("category", "Unclassified")
        if cat in allowed:
            filtered.append(entry)
    return filtered


def update_source_health(
    discovery_counts: Dict[str, int],
    validation_hits: Dict[str, int],
    max_zero_strikes: int = 2,
) -> Dict[str, Dict[str, Any]]:
    """
    Determine source health using discovery and validation results,
    NOT final export/category filtering.
    """
    health: Dict[str, Dict[str, Any]] = {}
    if SOURCE_HEALTH_FILE.exists():
        try:
            with SOURCE_HEALTH_FILE.open("r", encoding="utf-8") as f:
                health = json.load(f)
        except (OSError, json.JSONDecodeError):
            health = {}

    all_sources: Set[str] = set(health.keys()) | set(discovery_counts.keys()) | set(validation_hits.keys())

    for src in all_sources:
        rec = health.get(src, {"zero_strikes": 0, "status": "active", "last_hits": 0})
        disc_count = discovery_counts.get(src, 0)
        val_hits = validation_hits.get(src, 0)
        effective_activity = max(disc_count, val_hits)

        if effective_activity > 0:
            rec["zero_strikes"] = 0
            rec["status"] = "active"
        else:
            rec["zero_strikes"] = int(rec.get("zero_strikes", 0)) + 1
            if rec["zero_strikes"] >= max_zero_strikes:
                rec["status"] = "sleeping"

        rec["last_hits"] = effective_activity
        rec["updated_at"] = datetime.now(timezone.utc).isoformat()
        health[src] = rec

    SOURCE_HEALTH_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = SOURCE_HEALTH_FILE.with_suffix(".json.tmp")
    with tmp_path.open("w", encoding="utf-8") as f:
        json.dump(health, f, indent=2, ensure_ascii=False)
    os.replace(tmp_path, SOURCE_HEALTH_FILE)
    return health


def compute_sha256(file_path: Path) -> str:
    h = hashlib.sha256()
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def archive_versioned_playlist_and_verify(
    source_playlist: Path,
    backup_dir: Path = BACKUP_DIR,
) -> Tuple[bool, Optional[Path]]:
    """
    Create a versioned backup with timestamp and SHA-256 checksum,
    and verify integrity before returning True. Never swallow write errors silently.
    """
    if not source_playlist.exists() or source_playlist.stat().st_size == 0:
        print("[BACKUP ERROR] Source playlist missing or empty.")
        return False, None

    try:
        backup_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        versioned_path = backup_dir / f"playlist_{stamp}.m3u8"
        meta_path = backup_dir / f"playlist_{stamp}.meta.json"

        shutil.copy2(source_playlist, versioned_path)
        if not versioned_path.exists() or versioned_path.stat().st_size != source_playlist.stat().st_size:
            print("[BACKUP ERROR] Size mismatch after copying backup.")
            return False, None

        checksum = compute_sha256(versioned_path)
        meta = {
            "created_at": datetime.now(timezone.utc).isoformat(),
            "source_file": str(source_playlist),
            "backup_file": str(versioned_path),
            "size_bytes": versioned_path.stat().st_size,
            "sha256": checksum,
        }
        with meta_path.open("w", encoding="utf-8") as mf:
            json.dump(meta, mf, indent=2)

        # Re-verify checksum from disk
        if compute_sha256(versioned_path) != checksum:
            print("[BACKUP ERROR] Checksum verification failed.")
            return False, None

        return True, versioned_path
    except Exception as exc:
        print(f"[BACKUP ERROR] Failed to create verified backup: {exc}")
        return False, None


def cleanup_snapshots_and_checkpoints(backup_verified: bool) -> None:
    """Only remove snapshot/checkpoint AFTER versioned backup is verified."""
    if not backup_verified:
        print("[RECOVERY SAFE] Backup not verified; keeping snapshot and checkpoint intact.")
        return

    for path in (SNAPSHOT_FILE, CHECKPOINT_FILE):
        if path.exists():
            try:
                path.unlink()
            except OSError as exc:
                print(f"[WARN] Could not remove {path}: {exc}")


def write_m3u_playlist(entries: Iterable[Dict[str, str]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(output_path.suffix + ".tmp")
    lines = ["#EXTM3U"]
    for item in entries:
        name = item.get("name", "Channel")
        group = item.get("category", "Unclassified")
        url = item.get("url", "")
        if not url:
            continue
        lines.append(f'#EXTINF:-1 group-title="{group}",{name}')
        lines.append(url)

    with tmp_path.open("w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    os.replace(tmp_path, output_path)


def main() -> int:
    # Note: Scraper is triggered once from the workflow step (not duplicated here).
    sample_entries: List[Dict[str, str]] = []
    for item in sample_entries:
        item["category"] = classify_by_language_and_name(
            item.get("name", ""),
            item.get("group", ""),
            item.get("country", ""),
        )

    exported = apply_export_filter(sample_entries)
    if exported:
        write_m3u_playlist(exported, PLAYLIST_OUTPUT)
        if not CUSTOM_PLAYLIST_FILE.exists():
            write_m3u_playlist([], CUSTOM_PLAYLIST_FILE)

    backup_ok, backup_file = archive_versioned_playlist_and_verify(PLAYLIST_OUTPUT)
    if not backup_ok:
        print("[ABORT] Versioned backup failed; aborting snapshot cleanup and unsafe publish.")
        return 1

    print(f"[BACKUP OK] Verified backup at {backup_file}")
    cleanup_snapshots_and_checkpoints(backup_verified=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
