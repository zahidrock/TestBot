import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Set

STATE_FILE = Path("discovered_sources.json")
VALIDATION_QUEUE_FILE = Path("validation_queue.json")

URL_PATTERN = re.compile(r"https?://[^\s<>\"']+", re.IGNORECASE)
TRAILING_PUNCTUATION = ".,;\')\]}>"


def clean_discovered_url(raw_url: str) -> str:
    """Keep query parameters intact while stripping accidental trailing punctuation."""
    if not raw_url:
        return ""
    return raw_url.strip().rstrip(TRAILING_PUNCTUATION)


def load_json_state(path: Path, default: Dict[str, Any]) -> Dict[str, Any]:
    """Load JSON state safely, falling back to a fresh copy of default on error."""
    if not path.exists():
        return json.loads(json.dumps(default))
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            return data
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[WARN] Could not load {path}: {exc}. Using default state.")
    return json.loads(json.dumps(default))


def save_json_state(path: Path, payload: Dict[str, Any]) -> None:
    """Atomically write JSON state to disk via temporary file + os.replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    with tmp_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    os.replace(tmp_path, path)


def harvest_raw_files(raw_texts: List[str]) -> List[str]:
    """Extract unique HTTP/HTTPS URLs while preserving query strings."""
    found: List[str] = []
    seen: Set[str] = set()
    for text in raw_texts:
        if not text:
            continue
        for match in URL_PATTERN.findall(text):
            cleaned = clean_discovered_url(match)
            if cleaned and cleaned not in seen:
                seen.add(cleaned)
                found.append(cleaned)
    return found


def discover_repository_candidates(repos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Collect candidate sources across repositories, branches, and forks/paths
    instead of relying only on a single hardcoded filename.
    """
    candidates: List[Dict[str, Any]] = []
    for repo in repos:
        full_name = repo.get("full_name", "")
        default_branch = repo.get("default_branch", "main")
        branches = repo.get("branches") or [default_branch]
        is_fork = bool(repo.get("fork", False))
        paths = repo.get("candidate_paths") or []

        for branch in branches:
            for path in paths:
                candidates.append(
                    {
                        "repo": full_name,
                        "branch": branch,
                        "path": path,
                        "is_fork": is_fork,
                    }
                )
    return candidates


def enqueue_for_validation(queue_items: List[str], state: Dict[str, Any]) -> int:
    """Send newly discovered sources to a dedicated validation queue rather than trusting blindly."""
    existing_queue: List[str] = state.get("pending_validation", [])
    known_sources: Set[str] = set(state.get("sources", []))
    queued_set: Set[str] = set(existing_queue)

    added = 0
    for url in queue_items:
        cleaned = clean_discovered_url(url)
        if not cleaned:
            continue
        if cleaned not in known_sources and cleaned not in queued_set:
            existing_queue.append(cleaned)
            queued_set.add(cleaned)
            added += 1

    state["pending_validation"] = existing_queue
    return added


def run_discovery(
    raw_texts: List[str] | None = None,
    repos: List[Dict[str, Any]] | None = None,
) -> Dict[str, Any]:
    """Execute source discovery, update persistent state, and write validation queue."""
    default_state = {
        "updated_at": None,
        "sources": [],
        "etags": {},
        "pending_validation": [],
        "repo_candidates": [],
    }
    state = load_json_state(STATE_FILE, default_state)

    harvested_urls = harvest_raw_files(raw_texts or [])
    repo_candidates = discover_repository_candidates(repos or [])

    if repo_candidates:
        seen_cand = {
            (c.get("repo"), c.get("branch"), c.get("path"))
            for c in state.get("repo_candidates", [])
        }
        for cand in repo_candidates:
            key = (cand.get("repo"), cand.get("branch"), cand.get("path"))
            if key not in seen_cand:
                state.setdefault("repo_candidates", []).append(cand)
                seen_cand.add(key)

    newly_queued = enqueue_for_validation(harvested_urls, state)
    state["updated_at"] = datetime.now(timezone.utc).isoformat()

    save_json_state(STATE_FILE, state)
    save_json_state(
        VALIDATION_QUEUE_FILE,
        {
            "updated_at": state["updated_at"],
            "count": len(state["pending_validation"]),
            "items": state["pending_validation"],
        },
    )

    print(
        f"[DISCOVERY] Saved {len(state['sources'])} known sources, "
        f"queued {newly_queued} new items ({len(state['pending_validation'])} total pending validation)."
    )
    return state


if __name__ == "__main__":
    run_discovery()
