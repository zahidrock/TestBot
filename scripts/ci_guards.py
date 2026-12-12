"""
CI Guardrails for GitHub Actions IPTV Pipeline:
  - GitHub API Rate Limit monitoring (`core` & `search`)
  - Controlled retry with exponential backoff for transient command failures
  - Mandatory pre-replace backup & post-update integrity verification
  - Non-destructive commit that preserves historical data & snapshots
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import List


def log(msg: str) -> None:
    print(f"[CIGuard] {msg}", flush=True)


def check_rate_limit(min_core: int = 25, min_search: int = 5) -> int:
    token = (os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN") or "").strip()
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "TestBot-IPTV-CI-Guard",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request("https://api.github.com/rate_limit", headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="ignore"))
    except urllib.error.HTTPError as exc:
        log(f"Rate limit check HTTP {exc.code}; continuing cautiously without extra API calls.")
        os.environ["GH_API_LOW_QUOTA"] = "1"
        return 0
    except Exception as exc:
        log(f"Rate limit check network error ({exc}); continuing cautiously.")
        os.environ["GH_API_LOW_QUOTA"] = "1"
        return 0

    resources = payload.get("resources") if isinstance(payload, dict) else {}
    core = (resources or {}).get("core") or {}
    search = (resources or {}).get("search") or {}

    core_rem = int(core.get("remaining", 999))
    core_lim = int(core.get("limit", 5000))
    core_reset = int(core.get("reset", 0))

    search_rem = int(search.get("remaining", 999))
    search_lim = int(search.get("limit", 30))
    search_reset = int(search.get("reset", 0))

    core_reset_str = datetime.datetime.fromtimestamp(core_reset, tz=datetime.timezone.utc).strftime("%H:%M:%S UTC") if core_reset else "unknown"
    search_reset_str = datetime.datetime.fromtimestamp(search_reset, tz=datetime.timezone.utc).strftime("%H:%M:%S UTC") if search_reset else "unknown"

    log(f"GitHub Core API: {core_rem}/{core_lim} remaining (reset {core_reset_str})")
    log(f"GitHub Search API: {search_rem}/{search_lim} remaining (reset {search_reset_str})")

    low_quota = False
    if core_rem < min_core:
        log(f"WARNING: Core API remaining ({core_rem}) < threshold ({min_core}). Marking low-quota mode.")
        low_quota = True
    if search_rem < min_search:
        log(f"WARNING: Search API remaining ({search_rem}) < threshold ({min_search}). Marking low-quota mode.")
        low_quota = True

    gh_env = os.getenv("GITHUB_ENV", "")
    if gh_env:
        with open(gh_env, "a", encoding="utf-8") as fh:
            fh.write(f"GH_API_LOW_QUOTA={'1' if low_quota else '0'}\n")
            fh.write(f"GH_CORE_REMAINING={core_rem}\n")
            fh.write(f"GH_SEARCH_REMAINING={search_rem}\n")

    return 0


def run_with_controlled_retry(cmd: List[str], attempts: int = 3, base_delay: float = 10.0) -> int:
    if not cmd:
        return 0
    if cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        return 0

    max_attempts = max(1, min(6, attempts))
    for attempt in range(1, max_attempts + 1):
        log(f"Executing (attempt {attempt}/{max_attempts}): {' '.join(cmd)}")
        proc = subprocess.run(cmd, check=False)
        if proc.returncode == 0:
            return 0
        if attempt < max_attempts:
            sleep_sec = min(120.0, base_delay * (2 ** (attempt - 1)))
            log(f"Command exited with {proc.returncode}. Controlled retry in {sleep_sec:.1f}s...")
            time.sleep(sleep_sec)
        else:
            log(f"Command failed after {max_attempts} attempts with exit code {proc.returncode}.")
            return proc.returncode
    return 1


def _count_extinf(path: Path) -> int:
    if not path.exists():
        return 0
    txt = path.read_text(encoding="utf-8", errors="ignore")
    return sum(1 for ln in txt.splitlines() if ln.strip().startswith("#EXTINF"))


def ensure_backup(playlist: Path, last_good: Path, snapshot_dir: Path) -> int:
    snapshot_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d_%H%M%S")

    if playlist.exists() and playlist.stat().st_size > 0:
        snap_file = snapshot_dir / f"{playlist.stem}_pre_{stamp}.m3u"
        shutil.copy2(playlist, snap_file)
        log(f"Created pre-update snapshot: {snap_file} ({_count_extinf(snap_file)} entries)")
        if not last_good.exists() or last_good.stat().st_size == 0:
            shutil.copy2(playlist, last_good)
            log(f"Initialized {last_good} from {playlist}")
    elif last_good.exists() and last_good.stat().st_size > 0:
        shutil.copy2(last_good, playlist)
        log(f"Restored {playlist} from {last_good} before update.")
    else:
        log("No existing playlist or last-good backup found yet; initial run will create baseline.")
    return 0


def verify_playlist_backup(playlist: Path, last_good: Path, snapshot_dir: Path) -> int:
    snapshot_dir.mkdir(parents=True, exist_ok=True)
    cur_count = _count_extinf(playlist)
    good_count = _count_extinf(last_good)

    if cur_count == 0 and good_count > 0:
        log(f"ALERT: {playlist} has 0 entries while {last_good} has {good_count}. Rolling back!")
        shutil.copy2(last_good, playlist)
        return 0

    if cur_count > 0:
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d_%H%M%S")
        post_snap = snapshot_dir / f"{playlist.stem}_verified_{stamp}.m3u"
        shutil.copy2(playlist, post_snap)
        shutil.copy2(playlist, last_good)
        log(f"Verified {playlist} ({cur_count} entries), synced {last_good}, saved {post_snap.name}")
    return 0


def safe_git_commit(message: str) -> int:
    # Never delete files or run destructive git clean
    status_proc = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, check=False)
    if status_proc.returncode != 0:
        log("ERROR: git status failed.")
        return status_proc.returncode if status_proc.returncode != 0 else 1
    if not (status_proc.stdout or "").strip():
        log("No file changes detected; skipping commit.")
        return 0

    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=False)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=False)

    # Stage only known non-destructive data/playlist/dashboard files
    candidates = [
        "playlist.m3u",
        "custom_playlist.m3u",
        "bd_all_ott_playlist.m3u",
        "custom_unmatched_suggestions.txt",
        "playlist.last_good.m3u",
        "discovered_imported.m3u",
        "discovered_sources.json",
        "mined_scraper_patterns.json",
        "synthesized_endpoints.json",
        "synthesized_ott_scraper.json",
        "synthesized_ott_scraper.m3u",
        "synthesized_ott_scraper.py",
        "source_health.json",
        "source_history.json",
        "source_intelligence.json",
        "source_failure_state.json",
        "channel_recovery_queue.json",
        "performance_history.json",
        "performance_dashboard.json",
        "dashboard.md",
        "README.md",
        ".pruner_snapshots",
    ]
    existing_paths = [p for p in candidates if Path(p).exists()]
    if not existing_paths:
        return 0

    subprocess.run(["git", "reset", "HEAD", "--quiet"], check=False)
    add_proc = subprocess.run(["git", "add", "--"] + existing_paths, check=False)
    if add_proc.returncode != 0:
        log(f"ERROR: git add failed with exit code {add_proc.returncode}.")
        return add_proc.returncode if add_proc.returncode != 0 else 1

    staged_diff = subprocess.run(["git", "diff", "--cached", "--quiet"], check=False)
    if staged_diff.returncode == 0:
        log("Nothing staged after allowlist filtering; skipping commit.")
        return 0

    commit_proc = subprocess.run(["git", "commit", "-m", message], check=False)
    if commit_proc.returncode != 0:
        log(f"ERROR: git commit failed with exit code {commit_proc.returncode}; skipping push.")
        return commit_proc.returncode if commit_proc.returncode != 0 else 1

    push_proc = subprocess.run(["git", "push"], check=False)
    if push_proc.returncode == 0:
        return 0

    log("git push failed (possibly concurrent push); pulling --rebase and retrying...")
    for attempt in range(1, 4):
        pull_proc = subprocess.run(["git", "pull", "--rebase", "--autostash"], check=False)
        if pull_proc.returncode != 0:
            log(f"git pull --rebase attempt {attempt}/3 exited with {pull_proc.returncode}.")
        retry_push = subprocess.run(["git", "push"], check=False)
        if retry_push.returncode == 0:
            log(f"git push succeeded on retry attempt {attempt}/3.")
            return 0
        if attempt < 3:
            sleep_sec = 5.0 * attempt
            log(f"git push attempt {attempt}/3 failed (exit {retry_push.returncode}); retrying in {sleep_sec:.1f}s...")
            time.sleep(sleep_sec)
        else:
            log(f"ERROR: git push failed after retries (exit {retry_push.returncode}).")
            return retry_push.returncode if retry_push.returncode != 0 else 1

    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="GitHub Actions Guardrails")
    sub = parser.add_subparsers(dest="command", required=True)

    p_rl = sub.add_parser("check-rate-limit")
    p_rl.add_argument("--min-core", type=int, default=25)
    p_rl.add_argument("--min-search", type=int, default=5)

    p_rt = sub.add_parser("retry")
    p_rt.add_argument("--attempts", type=int, default=3)
    p_rt.add_argument("--base-delay", type=float, default=10.0)
    p_rt.add_argument("cmd", nargs=argparse.REMAINDER)

    p_eb = sub.add_parser("ensure-backup")
    p_eb.add_argument("--playlist", type=Path, default=Path("playlist.m3u"))
    p_eb.add_argument("--last-good", type=Path, default=Path("playlist.last_good.m3u"))
    p_eb.add_argument("--snapshot-dir", type=Path, default=Path(".pruner_snapshots"))

    p_vb = sub.add_parser("verify-playlist-backup")
    p_vb.add_argument("--playlist", type=Path, default=Path("playlist.m3u"))
    p_vb.add_argument("--last-good", type=Path, default=Path("playlist.last_good.m3u"))
    p_vb.add_argument("--snapshot-dir", type=Path, default=Path(".pruner_snapshots"))

    p_gc = sub.add_parser("safe-git-commit")
    p_gc.add_argument("--message", type=str, default="chore(iptv): automated update")

    args = parser.parse_args()
    if args.command == "check-rate-limit":
        return check_rate_limit(min_core=args.min_core, min_search=args.min_search)
    if args.command == "retry":
        return run_with_controlled_retry(args.cmd, attempts=args.attempts, base_delay=args.base_delay)
    if args.command == "ensure-backup":
        return ensure_backup(args.playlist, args.last_good, args.snapshot_dir)
    if args.command == "verify-playlist-backup":
        return verify_playlist_backup(args.playlist, args.last_good, args.snapshot_dir)
    if args.command == "safe-git-commit":
        return safe_git_commit(args.message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```[cite: 6, 8, 9]

---

### ২. ফাইল: `.github/workflows/iptv_auto_update.yml` (আপনার Workflow ফাইল)

```yaml
name: IPTV Discovery & Playlist Update

on:
  schedule:
    - cron: "0 */6 * * *"
  workflow_dispatch:
    inputs:
      mode:
        description: "Run mode: full, discover-only, or update-only"
        required: false
        default: "full"
        type: choice
        options:
          - full
          - discover-only
          - update-only

permissions:
  contents: write

concurrency:
  group: iptv-pipeline-${{ github.ref }}
  cancel-in-progress: false

env:
  PYTHONUTF8: "1"
  DISCOVERED_SOURCES_JSON: "discovered_sources.json"
  MINED_PATTERNS_JSON: "mined_scraper_patterns.json"
  SYNTH_ENDPOINTS_JSON: "synthesized_endpoints.json"
  SOURCE_HEALTH_JSON: "source_health.json"
  SOURCE_HISTORY_JSON: "source_history.json"
  SOURCE_INTELLIGENCE_JSON: "source_intelligence.json"
  SOURCE_FAILURE_STATE_JSON: "source_failure_state.json"
  CHANNEL_RECOVERY_QUEUE_JSON: "channel_recovery_queue.json"
  PERFORMANCE_HISTORY_JSON: "performance_history.json"
  PERFORMANCE_DASHBOARD_JSON: "performance_dashboard.json"
  PERFORMANCE_DASHBOARD_MD: "dashboard.md"
  MASTER_PLAYLIST_M3U: "playlist.m3u"
  LAST_GOOD_PLAYLIST_M3U: "playlist.last_good.m3u"
  CUSTOM_PLAYLIST_M3U: "custom_playlist.m3u"
  ALL_BD_OTT_PLAYLIST_M3U: "bd_all_ott_playlist.m3u"
  UNMATCHED_SUGGESTIONS_TXT: "custom_unmatched_suggestions.txt"
  SNAPSHOT_DIR: ".pruner_snapshots"

jobs:
  discover:
    name: 1. Source Discovery & Scraper Learning
    runs-on: ubuntu-latest
    if: ${{ github.event.inputs.mode != 'update-only' }}
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 1

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install minimal dependencies
        run: |
          python -m pip install --upgrade pip
          if [ -f requirements.txt ]; then pip install -r requirements.txt; fi

      - name: Check GitHub API Rate Limit & Run Discovery
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python scripts/ci_guards.py check-rate-limit --min-core 25 --min-search 5
          if [ -n "${GITHUB_ENV:-}" ] && [ -f "$GITHUB_ENV" ] && grep -q "^GH_API_LOW_QUOTA=" "$GITHUB_ENV"; then
            set -a
            . "$GITHUB_ENV"
            set +a
          fi
          if [ -f discover_sources.py ]; then
            python scripts/ci_guards.py retry --attempts 3 --base-delay 10 -- python discover_sources.py
          else
            echo "discover_sources.py not found; keeping existing discovered_sources.json"
          fi

      - name: Run Scraper Analyzer Builder & Synthesized Scrapers
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          if [ -f script_analyzer_builder.py ]; then
            python scripts/ci_guards.py retry --attempts 2 --base-delay 5 -- python script_analyzer_builder.py
          elif [ -f Script_analyzer_builder.py ]; then
            python scripts/ci_guards.py retry --attempts 2 --base-delay 5 -- python Script_analyzer_builder.py
          else
            echo "script_analyzer_builder.py not found; skipping scraper generation"
          fi

          if [ -f synthesized_channel_scraper.py ]; then
            python scripts/ci_guards.py retry --attempts 2 --base-delay 5 -- python synthesized_channel_scraper.py
          fi

          if [ -f synthesized_ott_scraper.py ]; then
            python scripts/ci_guards.py retry --attempts 2 --base-delay 5 -- python synthesized_ott_scraper.py
          fi

      - name: Upload Discovery & Scraper Learning State Artifact
        uses: actions/upload-artifact@v4
        with:
          name: iptv-discovery-state-${{ github.run_id }}
          path: |
            discovered_sources.json
            discovered_imported.m3u
            mined_scraper_patterns.json
            synthesized_endpoints.json
            synthesized_channel_scraper.py
            synthesized_channel_scraper.json
            synthesized_channel_scraper.m3u
            synthesized_ott_scraper.py
            synthesized_ott_scraper.json
            synthesized_ott_scraper.m3u
            source_failure_state.json
            README.md
          retention-days: 7
          if-no-files-found: ignore

  update_playlist:
    name: 2. Verification, Pruning & Playlist Update
    runs-on: ubuntu-latest
    needs: discover
    if: >-
      always() &&
      (needs.discover.result == 'success' || needs.discover.result == 'skipped') &&
      github.event.inputs.mode != 'discover-only'
    steps:
      - name: Checkout repository (latest state)
        uses: actions/checkout@v4
        with:
          fetch-depth: 1

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install minimal dependencies
        run: |
          python -m pip install --upgrade pip
          if [ -f requirements.txt ]; then pip install -r requirements.txt; fi

      - name: Download Discovery & Scraper Learning State Artifact (if available)
        uses: actions/download-artifact@v4
        continue-on-error: true
        with:
          name: iptv-discovery-state-${{ github.run_id }}
          path: .

      - name: Create Mandatory Backup Before Replacing Playlist
        run: |
          python scripts/ci_guards.py ensure-backup \
            --playlist playlist.m3u \
            --last-good playlist.last_good.m3u \
            --snapshot-dir .pruner_snapshots

      - name: Check GitHub API Rate Limit & Run Playlist Engine
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python scripts/ci_guards.py check-rate-limit --min-core 25 --min-search 5
          python scripts/ci_guards.py retry --attempts 3 --base-delay 10 -- python auto_update.py

      - name: Prune Dead / Stale Streams (prune_playlist.py)
        run: |
          if [ -f prune_playlist.py ]; then
            python scripts/ci_guards.py retry --attempts 2 --base-delay 5 -- python prune_playlist.py
          else
            echo "prune_playlist.py not found; skipping playlist pruning"
          fi

      - name: Verify Backup Integrity & Sync Last-Good
        run: |
          python scripts/ci_guards.py verify-playlist-backup \
            --playlist playlist.m3u \
            --last-good playlist.last_good.m3u \
            --snapshot-dir .pruner_snapshots

      - name: Upload Playlist & Intelligence Backups Artifact
        uses: actions/upload-artifact@v4
        with:
          name: iptv-playlist-backups-${{ github.run_id }}
          path: |
            playlist.m3u
            custom_playlist.m3u
            bd_all_ott_playlist.m3u
            custom_unmatched_suggestions.txt
            playlist.last_good.m3u
            discovered_imported.m3u
            mined_scraper_patterns.json
            synthesized_endpoints.json
            synthesized_channel_scraper.py
            synthesized_channel_scraper.json
            synthesized_channel_scraper.m3u
            synthesized_ott_scraper.py
            synthesized_ott_scraper.json
            synthesized_ott_scraper.m3u
            .pruner_snapshots/
            source_health.json
            source_history.json
            source_intelligence.json
            source_failure_state.json
            channel_recovery_queue.json
            performance_history.json
            performance_dashboard.json
            dashboard.md
            README.md
          retention-days: 30
          if-no-files-found: ignore

      - name: Commit Updated Data & Playlists Without Deleting Old History
        run: |
          set -euo pipefail
          git config --local user.email "github-actions[bot]@users.noreply.github.com"
          git config --local user.name "github-actions[bot]"

          if ! python scripts/ci_guards.py safe-git-commit \
            --message "chore(iptv): automated discovery & playlist update [run ${{ github.run_id }}]"; then
            echo "::error::safe-git-commit failed during commit/push."
            exit 1
          fi

          BRANCH="$(git rev-parse --abbrev-ref HEAD)"
          git fetch origin "$BRANCH" || true
          UNPUSHED_COUNT="$(git rev-list --count "origin/${BRANCH}..HEAD" 2>/dev/null || echo "0")"

          if [ "${UNPUSHED_COUNT}" -gt 0 ]; then
            echo "::warning::Detected ${UNPUSHED_COUNT} unpushed commit(s) after safe-git-commit. Retrying push explicitly..."
            PUSH_OK=0
            for attempt in 1 2 3; do
              git pull --rebase --autostash origin "$BRANCH" || true
              if git push origin "HEAD:${BRANCH}"; then
                PUSH_OK=1
                break
              fi
              echo "Explicit git push attempt ${attempt}/3 failed; waiting before retry..."
              sleep $((attempt * 5))
            done

            if [ "${PUSH_OK}" -ne 1 ]; then
              echo "::error::Git push failed after all retries! Failing workflow so push failure is not hidden."
              exit 1
            fi
          fi

          git fetch origin "$BRANCH"
          LOCAL_SHA="$(git rev-parse HEAD)"
          REMOTE_SHA="$(git rev-parse "origin/${BRANCH}")"
          if [ "${LOCAL_SHA}" != "${REMOTE_SHA}" ]; then
            echo "::error::Remote branch (${REMOTE_SHA}) does not match local commit (${LOCAL_SHA})."
            exit 1
          fi
          echo "Verified: commit ${LOCAL_SHA} successfully pushed to origin/${BRANCH}."
```[cite: 6, 7]

আপনার রিপোজিটরিতে `auto_update.py` হিসেবে যে মূল স্ক্রিপ্টটি রান হয়, সেটিতেও কি BD OTT প্লেলিস্টের আপডেট করা অংশটি যুক্ত করে দেবো?
