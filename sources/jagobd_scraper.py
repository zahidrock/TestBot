#!/usr/bin/env python3
"""JagoBD playlist collector -> playlists/jagobd.m3u"""
from __future__ import annotations

import os
import urllib.request
from typing import Dict, List, Tuple

from auto_update import USER_AGENT, log, normalize_category_label, parse_m3u_to_channel_dicts
from merge_source_playlists import save_channels

JAGOBD_SOURCE_LABEL = "jagobd_official"


def load_jagobd_playlist() -> Tuple[bool, List[Dict[str, str]], str]:
    """
    Read the M3U that JagoBD supplies, from the JAGOBD_PLAYLIST_URL secret.
    The URL may carry a key, so it is never logged or stored.
    """
    feed_url = (os.getenv("JAGOBD_PLAYLIST_URL") or "").strip()
    if not feed_url:
        return False, [], "jagobd_not_configured"
    try:
        if not feed_url.lower().startswith(("http://", "https://")):
            raise ValueError("unsupported scheme")
        req = urllib.request.Request(feed_url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as resp:
            text = resp.read(5_000_000).decode("utf-8", errors="ignore")
        _, entries = parse_m3u_to_channel_dicts(text)
    except Exception as exc:
        log(f"JagoBD playlist load failed ({type(exc).__name__}).")
        return False, [], "jagobd_fetch_failed"

    items = [{
        "name": e.get("name") or "",
        "epg_name": e.get("name") or "",
        "group": normalize_category_label(e.get("group") or "Bangladesh / Entertainment"),
        "url": e["url"],
        "source_url": JAGOBD_SOURCE_LABEL,
        "source_type": "jagobd_official",
        "referer": e.get("referer", ""),
        "user_agent": e.get("user_agent", ""),
    } for e in entries if e.get("url")]
    log(f"JagoBD playlist -> {len(items)} channel(s).")
    return bool(items), items, "jagobd_ok" if items else "jagobd_empty"


def main() -> int:
    ok, items, reason = load_jagobd_playlist()
    print(f"[JAGOBD] {len(items)} ({reason})")
    save_channels(f"playlists/jagobd.m3u", items)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
