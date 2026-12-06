from collections import defaultdict

SOURCE_PRIORITY = {
    "AynaOTT": 0,
    "JagoBD": 1,
    "FAST-TV": 2,
    "IPTV-org": 3,
    "PremiumResearch": 4,
    "AdvancedAPIScraper": 5,
    "DeepPlaylistHarvester": 6,
    "GitHub": 7,
    "GitLab": 8,
    "Codeberg": 9,
    "ExistingPlaylist": 10,
    "SynthesizedScraper": 11,
}

MAX_BACKUPS_PER_CHANNEL = 3


def compute_stream_score(channel):
    """Higher score means faster throughput, lower latency, and more reliable source."""
    kbps = float(channel.get("kbps") or 0.0)
    latency = float(channel.get("latency") or 9.9)
    source = channel.get("source") or "Unknown"
    src_rank = SOURCE_PRIORITY.get(source, 12)

    speed_points = min(kbps / 10.0, 120.0)
    latency_penalty = min(latency * 15.0, 60.0)
    source_bonus = max(0, (15 - src_rank) * 2)
    return round(speed_points + source_bonus - latency_penalty, 2)


def organize_primary_and_backups(channels, norm_fn, max_backups=MAX_BACKUPS_PER_CHANNEL):
    """
    Groups channels by (group, canonical_key), picks the highest-scoring link as Primary,
    and keeps up to `max_backups` additional links sorted by score.
    """
    grouped = defaultdict(list)
    for ch in channels:
        grp = (ch.get("group") or "Others").strip()
        raw_name = (ch.get("name") or "Unknown").strip()
        canon = norm_fn(raw_name) or raw_name.lower()
        grouped[(grp, canon)].append(dict(ch))

    organized = []
    for (_grp, _canon), candidates in grouped.items():
        ranked = sorted(
            candidates,
            key=lambda c: (
                -compute_stream_score(c),
                float(c.get("latency") or 99.0),
                -float(c.get("kbps") or 0.0),
            ),
        )
        selected = ranked[: 1 + max(0, int(max_backups))]
        for idx, item in enumerate(selected):
            item["stream_score"] = compute_stream_score(item)
            item["is_primary"] = idx == 0
            item["backup_rank"] = idx
            if idx > 0:
                base_n = item.get("name", "Channel").strip()
                if "(Backup" not in base_n:
                    item["name"] = f"{base_n} (Backup {idx})"
            organized.append(item)

    return organized
