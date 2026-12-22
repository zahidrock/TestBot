#!/usr/bin/env python3
"""
AynaOTT Live TV Scraper
- Normalizes channel titles and groups (BD vs Kolkata/Indian Bangla).
- Prioritizes core Bangladeshi channels in a predictable order.
- Fetches stream details concurrently and deduplicates stream URLs.
- Writes M3U + JSON atomically.
- Loads configuration from config.ini with safe defaults/fallbacks.
"""

import configparser
import json
import os
import re
import ssl
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, urljoin
from urllib.request import Request, urlopen


BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.ini"

BD_PRIORITY_ORDER = [
    "btv",
    "btv world",
    "btv chattogram",
    "somoy tv",
    "jamuna television",
    "ekattor tv",
    "dbc news",
    "channel 24",
    "news 24",
    "independent television",
    "atn news",
    "channel i",
    "channel 1",
    "ntv",
    "rtv",
    "atn bangla",
    "banglavision",
    "maasranga television",
    "deepto tv",
    "boishakhi tv",
    "desh tv",
    "nagorik tv",
    "gtv",
    "asian tv",
    "sa tv",
    "channel 9",
    "mohona tv",
    "my tv",
    "bijoy tv",
    "ananda tv",
    "global television",
    "t sports",
    "duronto tv",
    "gaan bangla",
    "nexus television",
]

KOLKATA_MARKERS = (
    "star jalsha",
    "zee bangla",
    "colors bangla",
    "sun bangla",
    "sony aath",
    "jalsha movies",
    "zee bangla cinema",
    "colors bangla cinema",
    "akash aath",
    "ruposhi bangla",
    "calcutta news",
    "abp ananda",
    "news18 bangla",
    "republic bangla",
    "zee 24 ghanta",
)

TITLE_CANONICAL_MAP = {
    "somoy": "Somoy TV",
    "jamuna": "Jamuna Television",
    "ekattor": "Ekattor TV",
    "dbc": "DBC News",
    "news24": "News 24",
    "independent": "Independent Television",
    "maasranga": "Maasranga Television",
    "deepto": "Deepto TV",
    "boishakhi": "Boishakhi TV",
    "desh": "Desh TV",
    "nagorik": "Nagorik TV",
    "g tv": "GTV",
    "gazi tv": "GTV",
    "global tv": "Global Television",
    "nexus tv": "Nexus Television",
}


def load_config():
    cfg = configparser.ConfigParser()
    if CONFIG_FILE.exists():
        cfg.read(CONFIG_FILE, encoding="utf-8")

    s = cfg["AynaOTT"] if "AynaOTT" in cfg else {}
    out = cfg["Output"] if "Output" in cfg else {}
    net = cfg["Network"] if "Network" in cfg else {}

    def get_str(section, key, default=""):
        return section.get(key, default)

    def get_int(section, key, default):
        try:
            if hasattr(section, "getint"):
                return section.getint(key, fallback=default)
            return int(section.get(key, default))
        except (TypeError, ValueError):
            return default

    def get_float(section, key, default):
        try:
            if hasattr(section, "getfloat"):
                return section.getfloat(key, fallback=default)
            return float(section.get(key, default))
        except (TypeError, ValueError):
            return default

    def get_bool(section, key, default=False):
        if hasattr(section, "getboolean"):
            return section.getboolean(key, fallback=default)
        val = str(section.get(key, default)).strip().lower()
        return val in ("1", "true", "yes", "on")

    raw_out_dir = get_str(out, "directory", "output").strip() or "output"
    out_dir_path = Path(raw_out_dir)
    if not out_dir_path.is_absolute():
        out_dir_path = BASE_DIR / out_dir_path

    return {
        "base_url": get_str(s, "base_url", "https://web.aynaott.com").rstrip("/"),
        "tenant_id": get_str(s, "tenant_id", "").strip(),
        "per_page": max(1, min(200, get_int(s, "per_page", 100))),
        "max_pages": max(1, min(500, get_int(s, "max_pages", 100))),
        "max_workers": max(1, min(32, get_int(net, "max_workers", 15))),
        "timeout": max(3, min(60, get_int(net, "timeout", 15))),
        "retries": max(1, min(8, get_int(net, "retries", 3))),
        "retry_delay": get_float(net, "retry_delay", 2.0),
        "verify_ssl": get_bool(net, "verify_ssl", False),
        "user_agent": get_str(
            net,
            "user_agent",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/151.0.0.0 Safari/537.36",
        ),
        "output_dir": out_dir_path,
        "m3u_file": get_str(out, "m3u_file", "aynaott_live.m3u").strip() or "aynaott_live.m3u",
        "json_file": get_str(out, "json_file", "aynaott_live.json").strip() or "aynaott_live.json",
        "include_paid": get_bool(out, "include_paid", True),
        "add_channel_number": get_bool(out, "add_channel_number", True),
        "number_start": get_int(out, "number_start", 1),
        "paid_label": get_str(out, "paid_label", " [PAID]"),
        "developer": get_str(out, "developer", "Custom AynaOTT Scraper"),
        "source_url": get_str(
            out,
            "source_url",
            "https://github.com/MohammadKobirShah/AynaOTT-M3U",
        ),
        "sort_bd_first": get_bool(out, "sort_bd_first", True),
    }


def timestamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def make_ssl_context(verify_ssl):
    if verify_ssl:
        return ssl.create_default_context()

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def sanitize_line(value):
    return str(value or "").replace("\r", "").replace("\n", "").strip()


def attr_escape(value):
    return str(value or "").replace('"', "'").replace("\r", " ").replace("\n", " ").strip()


def normalize_url_key(url):
    return "".join(str(url or "").strip().split())


def normalize_title(raw_title: str) -> str:
    cleaned = re.sub(r"\s+", " ", str(raw_title or "")).strip()
    cleaned = re.sub(r"\s*[\(\[]\s*(hd|fhd|sd|4k|live|bd)\s*[\)\]]\s*$", "", cleaned, flags=re.I)
    cleaned = cleaned.strip(" -|")
    if not cleaned:
        return "Unknown"

    lowered = cleaned.casefold()
    if lowered in TITLE_CANONICAL_MAP:
        return TITLE_CANONICAL_MAP[lowered]

    acronyms = {
        "btv": "BTV",
        "ntv": "NTV",
        "rtv": "RTV",
        "gtv": "GTV",
        "dbc": "DBC",
        "atn": "ATN",
        "tv": "TV",
        "hd": "HD",
        "fhd": "FHD",
        "sd": "SD",
    }
    words = []
    for token in cleaned.split(" "):
        t_low = token.casefold()
        if t_low in acronyms:
            words.append(acronyms[t_low])
        elif token.isupper() and len(token) <= 4:
            words.append(token)
        else:
            words.append(token.capitalize() if token.islower() else token)
    return " ".join(words)


def classify_group(title: str, categories: list[str]) -> str:
    t_low = title.casefold()
    cats_clean = sorted({re.sub(r"\s+", " ", c).strip() for c in categories if c and c.strip()})
    cats_low = " ".join(cats_clean).casefold()

    if any(marker in t_low for marker in KOLKATA_MARKERS) or "kolkata" in cats_low:
        return "Kolkata Bangla"

    if (
        any(name in t_low for name in BD_PRIORITY_ORDER)
        or "bangladesh" in cats_low
        or "bangladeshi" in cats_low
    ):
        return "Bangladesh TV"

    if cats_clean:
        return cats_clean[0]
    return "Live TV"


def bd_priority_index(title: str) -> int:
    t_low = title.casefold()
    for idx, marker in enumerate(BD_PRIORITY_ORDER):
        if marker == t_low or marker in t_low:
            return idx
    return len(BD_PRIORITY_ORDER)


class AynaOTTScraper:
    def __init__(self, cfg):
        self.cfg = cfg
        self.ssl_ctx = make_ssl_context(cfg["verify_ssl"])

    def fetch_json(self, url):
        headers = {
            "User-Agent": self.cfg["user_agent"],
            "Accept": "application/json, text/plain, */*",
            "Cache-Control": "no-cache",
        }
        if self.cfg["tenant_id"]:
            headers["X-Tenant-Id"] = self.cfg["tenant_id"]

        for attempt in range(1, self.cfg["retries"] + 1):
            try:
                req = Request(url, headers=headers, method="GET")
                with urlopen(
                    req,
                    context=self.ssl_ctx,
                    timeout=self.cfg["timeout"],
                ) as resp:
                    raw = resp.read()
                    return json.loads(raw.decode("utf-8"))

            except KeyboardInterrupt:
                raise
            except Exception as exc:
                if attempt < self.cfg["retries"]:
                    delay = self.cfg["retry_delay"] * attempt
                    print(
                        f"[{timestamp()}] Retry {attempt}/{self.cfg['retries'] - 1}: "
                        f"{url} -> {exc}"
                    )
                    time.sleep(delay)
                else:
                    print(f"[{timestamp()}] FAILED: {url} -> {exc}")

        return None

    def get_all_channels(self):
        channels = []
        seen = set()

        for page in range(1, self.cfg["max_pages"] + 1):
            url = (
                f"{self.cfg['base_url']}/api/v5/catalog/contents"
                f"?type=live-tvs&per_page={self.cfg['per_page']}&page={page}"
            )

            data = self.fetch_json(url)
            if not data:
                break

            records = data.get("records", [])
            if not isinstance(records, list) or not records:
                break

            for record in records:
                if not isinstance(record, dict):
                    continue
                slug = str(record.get("slug", "")).strip()
                if slug and slug not in seen:
                    seen.add(slug)
                    channels.append(
                        {
                            "order": len(channels),
                            "slug": slug,
                            "data": record,
                        }
                    )

            print(
                f"[{timestamp()}] Catalog page {page}: "
                f"{len(records)} records, {len(channels)} unique channels"
            )

            if len(records) < self.cfg["per_page"]:
                break

        return channels

    def fetch_channel_stream(self, item):
        slug = item["slug"]
        channel_data = item["data"]

        raw_title = str(channel_data.get("title", "Unknown")).strip() or "Unknown"
        title = normalize_title(raw_title)
        ch_id = str(channel_data.get("id", "")).strip()

        thumbnail = channel_data.get("images", {})
        if not isinstance(thumbnail, dict):
            thumbnail = {}
        thumbnail = str(thumbnail.get("thumbnail_url", "") or "").strip()

        access = channel_data.get("access", {})
        if not isinstance(access, dict):
            access = {}
        access = str(access.get("level", "free") or "free").strip().lower()

        description = str(channel_data.get("description", "") or "").strip()

        if thumbnail and not thumbnail.startswith(("http://", "https://")):
            thumbnail = f"{self.cfg['base_url']}{thumbnail}"

        url = f"{self.cfg['base_url']}/api/v5/browse/live-tvs/{quote(slug, safe='')}"
        data = self.fetch_json(url)
        if not data:
            return None

        rec = data.get("record", data)
        if not isinstance(rec, dict):
            return None

        stream = rec.get("stream", {})
        stream_url = ""
        if isinstance(stream, dict):
            stream_url = sanitize_line(stream.get("url", ""))

        if not stream_url:
            for key in ("stream_url", "hls", "dash", "m3u8", "mpd"):
                value = rec.get(key)
                if value:
                    stream_url = sanitize_line(value)
                    break

        if not stream_url:
            return None
        stream_url = sanitize_line(urljoin(self.cfg["base_url"] + "/", stream_url))

        stream_headers = {}
        if isinstance(stream, dict) and isinstance(stream.get("headers"), dict):
            stream_headers.update(stream.get("headers") or {})
        if isinstance(rec.get("headers"), dict):
            stream_headers.update(rec.get("headers") or {})
        referer = sanitize_line(
            stream_headers.get("Referer") or stream_headers.get("referer")
            or rec.get("referer") or rec.get("referrer") or ""
        )
        stream_user_agent = sanitize_line(
            stream_headers.get("User-Agent") or stream_headers.get("user-agent")
            or rec.get("user_agent") or ""
        )

        taxonomies = rec.get("taxonomies", {})
        categories = []
        if isinstance(taxonomies, dict):
            cat_list = taxonomies.get("category", [])
            if isinstance(cat_list, list):
                for cat in cat_list:
                    if isinstance(cat, dict):
                        name = str(cat.get("title", "") or "").strip()
                        if name:
                            categories.append(name)

        categories = sorted(set(categories))
        group = classify_group(title, categories)

        return {
            "order": item["order"],
            "id": ch_id,
            "slug": slug,
            "title": title,
            "raw_title": raw_title,
            "group": group,
            "description": description,
            "logo": thumbnail,
            "stream_url": stream_url,
            "referer": referer,
            "user_agent": stream_user_agent,
            "access_level": access,
            "categories": categories,
            "nav_path": f"{self.cfg['base_url']}/live-tvs/{slug}",
        }

    def scrape(self):
        print("=" * 72)
        print("AynaOTT Live TV Scraper")
        print("=" * 72)
        print(f"[{timestamp()}] Starting...")

        catalog = self.get_all_channels()
        print(f"[{timestamp()}] Found {len(catalog)} unique channels")

        if not catalog:
            raise RuntimeError("No channels found from AynaOTT catalog.")

        results = []
        seen_urls = set()
        total = len(catalog)
        completed = 0

        with ThreadPoolExecutor(max_workers=self.cfg["max_workers"]) as executor:
            future_map = {
                executor.submit(self.fetch_channel_stream, item): item["order"]
                for item in catalog
            }

            for future in as_completed(future_map):
                completed += 1
                try:
                    result = future.result()
                except Exception as exc:
                    result = None
                    print(f"[{timestamp()}] Worker error: {exc}")

                if result:
                    if self.cfg["include_paid"] or result["access_level"] != "subscription":
                        url_key = normalize_url_key(result["stream_url"])
                        if url_key and url_key not in seen_urls:
                            seen_urls.add(url_key)
                            results.append(result)

                if completed == total or completed % 25 == 0:
                    print(
                        f"[{timestamp()}] Progress: {completed}/{total} | "
                        f"unique valid streams: {len(results)}"
                    )

        if self.cfg["sort_bd_first"]:
            def sort_key(ch):
                group = ch.get("group", "Live TV")
                if group == "Bangladesh TV":
                    tier = 0
                    rank = bd_priority_index(ch["title"])
                elif group == "Kolkata Bangla":
                    tier = 1
                    rank = 0
                else:
                    tier = 2
                    rank = 0
                return (tier, rank, ch["title"].casefold())

            results.sort(key=sort_key)
        else:
            results.sort(key=lambda ch: ch["order"])

        for number, channel in enumerate(results, start=self.cfg["number_start"]):
            channel["channel_number"] = number

        print(f"[{timestamp()}] Scraping complete: {len(results)} unique streams")
        return results


def generate_m3u(channels, cfg):
    lines = [
        "#EXTM3U",
        f"# Generated: {timestamp()}",
        f"# Developer: {cfg['developer']}",
        f"# Source: {cfg['source_url']}",
        f"# Total Channels: {len(channels)}",
        "",
    ]

    for ch in channels:
        title = attr_escape(ch["title"])
        ch_id = attr_escape(ch["id"])
        logo = attr_escape(ch["logo"])
        group = attr_escape(ch.get("group") or "Live TV")

        attrs = [
            f'tvg-id="{ch_id}"',
            f'tvg-name="{title}"',
        ]
        if logo:
            attrs.append(f'tvg-logo="{logo}"')
        if cfg["add_channel_number"]:
            attrs.append(f'tvg-chno="{ch["channel_number"]}"')

        display_title = sanitize_line(ch["title"])
        if ch["access_level"] == "subscription":
            display_title += cfg["paid_label"]

        lines.append(
            f'#EXTINF:-1 {" ".join(attrs)} group-title="{group}",{display_title}'
        )
        referer = sanitize_line(ch.get("referer"))
        user_agent = sanitize_line(ch.get("user_agent"))
        stream_url = sanitize_line(ch.get("stream_url"))
        if referer:
            lines.append(f"#EXTVLCOPT:http-referrer={referer}")
        if user_agent:
            lines.append(f"#EXTVLCOPT:http-user-agent={user_agent}")
        lines.append(stream_url)
        lines.append("")

    return "\n".join(lines)


def generate_json(channels, cfg):
    free_count = sum(ch["access_level"] != "subscription" for ch in channels)
    paid_count = sum(ch["access_level"] == "subscription" for ch in channels)

    categories = sorted(
        {
            cat
            for ch in channels
            for cat in ch.get("categories", [])
            if cat
        }
    )

    return {
        "metadata": {
            "title": "AynaOTT Live TV Playlist",
            "generated_at": timestamp(),
            "developer": cfg["developer"],
            "source": cfg["source_url"],
            "total_channels": len(channels),
            "free_channels": free_count,
            "paid_channels": paid_count,
            "categories": categories,
            "order": "BD priority + Kolkata Bangla + others" if cfg["sort_bd_first"] else "AynaOTT catalog order",
        },
        "channels": channels,
    }


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(content, encoding="utf-8", newline="\n")
    os.replace(temp, path)


def resolve_output_path(filename, output_dir):
    path = Path(filename)
    if path.is_absolute():
        return path
    try:
        output_rel = output_dir.relative_to(BASE_DIR)
    except ValueError:
        output_rel = Path()
    if output_rel.parts and path.parts[: len(output_rel.parts)] == output_rel.parts:
        return BASE_DIR / path
    return output_dir / path


def main():
    try:
        cfg = load_config()
        cfg["output_dir"].mkdir(parents=True, exist_ok=True)

        scraper = AynaOTTScraper(cfg)
        channels = scraper.scrape()

        if not channels:
            raise RuntimeError("No playable channels were found. Existing output was not replaced.")

        m3u = generate_m3u(channels, cfg)
        data = generate_json(channels, cfg)

        m3u_path = resolve_output_path(cfg["m3u_file"], cfg["output_dir"])
        json_path = resolve_output_path(cfg["json_file"], cfg["output_dir"])

        atomic_write(m3u_path, m3u)
        atomic_write(json_path, json.dumps(data, ensure_ascii=False, indent=2))

        print("=" * 72)
        print(f"[{timestamp()}] DONE")
        print(f"M3U : {m3u_path}")
        print(f"JSON: {json_path}")
        print(f"Channels: {len(channels)}")
        print("=" * 72)
        return 0

    except KeyboardInterrupt:
        print("\nStopped by user.")
        return 130
    except Exception as exc:
        print(f"[{timestamp()}] ERROR: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
