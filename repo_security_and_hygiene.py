import os
import ssl
from pathlib import Path

STRICT_SSL = os.getenv("STRICT_SSL", "0").strip().lower() in ("1", "true", "yes")

GITIGNORE_ENTRIES = [
    "# Runtime checkpoints & temporary files",
    "*.tmp",
    "check_checkpoint.json",
    "__pycache__/",
    "*.pyc",
    "",
    "# Large diagnostic / intermediate logs & raw dumps",
    "bot_report.txt",
    "source_report.txt",
    "discovered_sources.json",
    "source_health.json",
    "autonomous_source_ranking.json",
    "harvested_playlists.json",
    "premium_candidates.json",
    "advanced_api_channels.json",
    "synthesized_channels.json",
    "synthesized_channel_scraper_full.txt",
    "dead_links_backup.m3u",
    "Dead_channels_backup.m3u",
]


def build_ssl_context(strict=STRICT_SSL):
    """Returns a verified SSL context by default when strict=True, or fallback context otherwise."""
    ctx = ssl.create_default_context()
    if strict:
        ctx.check_hostname = True
        ctx.verify_mode = ssl.CERT_REQUIRED
    else:
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    return ctx


def ensure_gitignore(gitignore_path=Path(".gitignore")):
    existing_lines = []
    if gitignore_path.exists():
        existing_lines = gitignore_path.read_text(encoding="utf-8", errors="ignore").splitlines()

    existing_set = {ln.strip() for ln in existing_lines if ln.strip() and not ln.strip().startswith("#")}
    added = []
    for entry in GITIGNORE_ENTRIES:
        stripped = entry.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped not in existing_set:
            existing_lines.append(entry)
            existing_set.add(stripped)
            added.append(stripped)

    if added or not gitignore_path.exists():
        content = "\n".join(existing_lines).rstrip() + "\n"
        gitignore_path.write_text(content, encoding="utf-8")
    return added


if __name__ == "__main__":
    added_rules = ensure_gitignore()
    print(f"[RepoHygiene] SSL mode: {'STRICT' if STRICT_SSL else 'COMPAT'} | Added {len(added_rules)} .gitignore rules.")
