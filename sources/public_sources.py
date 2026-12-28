#!/usr/bin/env python3
"""সব পাবলিক source -> playlists/public.m3u"""
from auto_update import _parse_json_api_items, _parse_m3u_feed_items
from merge_source_playlists import save_channels

# নতুন পাবলিক M3U source যোগ করতে এই তালিকায় এক লাইন করে URL দিন
M3U_SOURCES = [
    "https://iptv-org.github.io/iptv/index.m3u",
    "https://iptv-org.github.io/iptv/countries/bd.m3u",
    "https://iptv-org.github.io/iptv/countries/in.m3u",
    "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
]
JSON_SOURCES = [
    "https://iptv-org.github.io/api/streams.json",
]


def main() -> int:
    collected = []
    jobs = [(_parse_m3u_feed_items, u) for u in M3U_SOURCES]
    jobs += [(_parse_json_api_items, u) for u in JSON_SOURCES]
    for parse, url in jobs:
        try:
            _, items, reason = parse(url, "Unsorted")
        except Exception as exc:
            items, reason = [], type(exc).__name__
        print(f"[PUBLIC] {url}: {len(items)} ({reason})")
        collected += items
    unique = {}
    for item in collected:
        unique.setdefault(item["url"], item)
    save_channels("playlists/public.m3u", list(unique.values()))
    print(f"[PUBLIC] public.m3u: {len(unique)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
