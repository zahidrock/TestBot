import json
import time
from collections import defaultdict
from pathlib import Path

HEALTH_FILE = Path("source_health.json")
SLEEPING_FILE = Path("sleeping_sources.json")
OUT_RANKING_FILE = Path("autonomous_source_ranking.json")


def load_json_safe(path, default):
    if not path.exists():
        return default
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, type(default)) else default
    except Exception:
        return default


def compute_source_score(stats):
    """Calculates a composite reliability & speed score for a feed or source."""
    hits = int(stats.get("last_hits") or 0)
    total_hits = int(stats.get("total_hits") or hits)
    fails = int(stats.get("fails") or 0)
    avg_kbps = float(stats.get("avg_kbps") or 0.0)
    avg_lat_ms = float(stats.get("avg_lat_ms") or 1500.0)

    hit_points = min(hits * 8.0, 120.0) + min(total_hits * 0.5, 60.0)
    speed_points = min(avg_kbps / 15.0, 50.0)
    latency_penalty = min(avg_lat_ms / 100.0, 40.0)
    fail_penalty = fails * 18.0

    score = hit_points + speed_points - latency_penalty - fail_penalty
    return round(score, 2)


def run_autonomous_learning(checked_items, checked_feed_urls=None):
    health_map = load_json_safe(HEALTH_FILE, {})
    sleeping_data = load_json_safe(SLEEPING_FILE, {})
    sleeping_set = set(sleeping_data.get("sleeping_urls", []))

    feed_metrics = defaultdict(lambda: {
        "alive_hits": 0,
        "kbps_sum": 0.0,
        "lat_ms_sum": 0.0,
        "samples": 0,
    })

    for item in (checked_items or []):
        if not isinstance(item, dict):
            continue
        f_url = (item.get("feed_url") or item.get("source_playlist") or item.get("source") or "").strip()
        if not f_url:
            continue
        if item.get("checked") and item.get("alive"):
            m = feed_metrics[f_url]
            m["alive_hits"] += 1
            m["kbps_sum"] += float(item.get("kbps") or 0.0)
            m["lat_ms_sum"] += float(item.get("latency") or 0.0) * 1000.0
            m["samples"] += 1

    all_keys = set(health_map.keys()) | set(feed_metrics.keys()) | set(checked_feed_urls or [])
    ranked_entries = []

    for key in all_keys:
        prev = health_map.get(key, {}) if isinstance(health_map.get(key), dict) else {}
        m = feed_metrics.get(key, {})
        hits = int(m.get("alive_hits") or 0)
        samples = int(m.get("samples") or 0)

        prev_total_hits = int(prev.get("total_hits") or prev.get("last_hits") or 0)
        prev_fails = int(prev.get("fails") or 0)

        if hits > 0:
            new_fails = 0
            new_total_hits = prev_total_hits + hits
            avg_kbps = round(m["kbps_sum"] / max(samples, 1), 2)
            avg_lat_ms = round(m["lat_ms_sum"] / max(samples, 1), 1)
            sleeping_set.discard(key)
        else:
            new_fails = prev_fails + 1 if key in set(checked_feed_urls or []) or key in health_map else prev_fails
            new_total_hits = prev_total_hits
            avg_kbps = float(prev.get("avg_kbps") or 0.0)
            avg_lat_ms = float(prev.get("avg_lat_ms") or 1500.0)

        updated_stats = {
            "fails": new_fails,
            "last_hits": hits,
            "total_hits": new_total_hits,
            "avg_kbps": avg_kbps,
            "avg_lat_ms": avg_lat_ms,
        }
        updated_stats["score"] = compute_source_score(updated_stats)
        health_map[key] = updated_stats

        # Revive sleeping sources after 4 cycles to test if they came back online
        if key in sleeping_set and new_fails >= 4 and new_fails % 4 == 0:
            sleeping_set.discard(key)
            status = "revived_for_retry"
        elif key in sleeping_set:
            status = "sleeping"
        elif hits > 0:
            status = "active_high_value" if updated_stats["score"] >= 35 else "active"
        else:
            status = "degraded"

        ranked_entries.append({
            "source_or_feed": key,
            "status": status,
            "score": updated_stats["score"],
            "last_hits": hits,
            "total_hits": new_total_hits,
            "fails": new_fails,
            "avg_kbps": avg_kbps,
            "avg_lat_ms": avg_lat_ms,
        })

    ranked_entries.sort(key=lambda x: (-x["score"], -x["last_hits"], x["fails"]))

    HEALTH_FILE.write_text(json.dumps(health_map, indent=2), encoding="utf-8")
    SLEEPING_FILE.write_text(json.dumps({
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "total_sleeping": len(sleeping_set),
        "sleeping_urls": sorted(sleeping_set),
    }, indent=2), encoding="utf-8")

    top_sources = [e["source_or_feed"] for e in ranked_entries if e["status"] != "sleeping"][:100]
    summary = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "total_tracked": len(ranked_entries),
        "active_priority_sources": top_sources,
        "top_25_sources": ranked_entries[:25],
    }
    OUT_RANKING_FILE.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
