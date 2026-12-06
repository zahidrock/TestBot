import json
import re
import time
from pathlib import Path

PLAYLIST_FILE = Path("playlist.m3u")
CUSTOM_PLAYLIST_FILE = Path("custom_playlist.m3u")
HEALTH_REPORT_JSON = Path("workflow_health_report.json")


def inspect_m3u(path: Path):
    if not path.exists():
        return {"exists": False, "entries": 0, "has_header": False, "auth_401_leaks": 0, "groups": {}}

    txt = path.read_text(encoding="utf-8", errors="ignore")
    lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
    has_header = bool(lines and lines[0].startswith("#EXTM3U"))
    entries = sum(1 for ln in lines if ln.startswith("#EXTINF"))

    auth_leaks = 0
    for ln in lines:
        if ln.startswith(("http://", "https://")) and any(k in ln.lower() for k in ("401", "unauthorized", "login")):
            auth_leaks += 1

    groups = {}
    for ln in lines:
        if ln.startswith("#EXTINF"):
            m = re.search(r'group-title="([^"]*)"', ln, re.I)
            grp = (m.group(1).strip() if m else "") or "Ungrouped"
            groups[grp] = groups.get(grp, 0) + 1

    return {
        "exists": True,
        "entries": entries,
        "has_header": has_header,
        "auth_401_leaks": auth_leaks,
        "groups": dict(sorted(groups.items(), key=lambda x: -x[1])),
    }


def main():
    main_stats = inspect_m3u(PLAYLIST_FILE)
    custom_stats = inspect_m3u(CUSTOM_PLAYLIST_FILE)

    warnings = []
    if not main_stats["exists"] or not main_stats["has_header"]:
        warnings.append("Main playlist.m3u missing or invalid #EXTM3U header")
    if main_stats["entries"] == 0:
        warnings.append("Main playlist.m3u has 0 channel entries")
    if main_stats["auth_401_leaks"] > 0:
        warnings.append(f"Found {main_stats['auth_401_leaks']} suspicious auth/401 URLs in playlist.m3u")

    report = {
        "checked_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "status": "OK" if not warnings else "WARNING",
        "warnings": warnings,
        "main_playlist": main_stats,
        "custom_playlist": custom_stats,
    }
    HEALTH_REPORT_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(
        f"[HealthMonitor] Status: {report['status']} | "
        f"Main channels: {main_stats['entries']} | "
        f"Custom channels: {custom_stats['entries']} | "
        f"Warnings: {len(warnings)}",
        flush=True,
    )
    for w in warnings:
        print(f"[HealthMonitor-Warning] {w}", flush=True)


if __name__ == "__main__":
    main()
