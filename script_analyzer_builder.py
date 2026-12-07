import json, os, random, re, ssl, time, urllib.error, urllib.parse, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ENABLE_GITHUB_API = os.getenv("ENABLE_GITHUB_API", "1").strip().lower() in ("1", "true", "yes")

OUT_REPORT_JSON = Path("analyzed_scripts_report.json")
OUT_SCRAPER_PY = Path("synthesized_channel_scraper.py")
DISCOVERED_JSON = Path("discovered_sources.json")
SLOT_STATE_JSON = Path("script_builder_slot_state.json")
LEGACY_SLOT_STATE_JSON = Path("search_slot_state.json")
TOTAL_SLOTS = 6

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
GH_HEADERS = {"User-Agent": UA, "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2026-03-10"}
if GITHUB_TOKEN:
    GH_HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"


def log(msg):
    print(msg, flush=True)


def get_current_slot_idx():
    target_path = SLOT_STATE_JSON if SLOT_STATE_JSON.exists() else (LEGACY_SLOT_STATE_JSON if LEGACY_SLOT_STATE_JSON.exists() else None)
    if not target_path:
        return 0
    try:
        st = json.loads(target_path.read_text(encoding="utf-8"))
        if "next_slot" in st and st["next_slot"] is not None:
            return int(st["next_slot"]) % TOTAL_SLOTS
        if "last_ran_slot" in st and st["last_ran_slot"] is not None:
            return (int(st["last_ran_slot"]) + 1) % TOTAL_SLOTS
        return 0
    except Exception:
        return 0


def advance_and_save_slot_state(current_slot_idx):
    next_slot = (int(current_slot_idx) + 1) % TOTAL_SLOTS
    payload = {
        "last_ran_slot": int(current_slot_idx),
        "next_slot": int(next_slot),
        "total_slots": TOTAL_SLOTS,
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
    }
    tmp_p = SLOT_STATE_JSON.with_suffix(".tmp")
    tmp_p.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp_p.replace(SLOT_STATE_JSON)
    log(f"[SlotState] Completed slot {int(current_slot_idx) + 1}/{TOTAL_SLOTS}; next run will use slot {next_slot + 1}/{TOTAL_SLOTS}.")
