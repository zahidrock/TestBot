#!/usr/bin/env python3
"""AynaOTT scraper + playlist merger (single-file edition).

Reads config.ini when present; all settings also have built-in defaults.
Discovery is based on the AynaOTT catalog/detail API responses. This script
validates URL syntax, not actual playback or subscription entitlement.
"""
from __future__ import annotations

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
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
CONFIG_FILE = ROOT / "config.ini"

BD_PRIORITY_ORDER = [
    "btv", "btv world", "btv chattogram", "somoy tv", "jamuna television",
    "ekattor tv", "dbc news", "channel 24", "news 24", "independent television",
    "atn news", "channel i", "channel 1", "ntv", "rtv", "atn bangla",
    "banglavision", "maasranga television", "deepto tv", "boishakhi tv",
    "desh tv", "nagorik tv", "gtv", "asian tv", "sa tv", "channel 9",
    "mohona tv", "my tv", "bijoy tv", "ananda tv", "global television",
    "t sports", "duronto tv", "gaan bangla", "nexus television",
]
KOLKATA_MARKERS = (
    "star jalsha", "zee bangla", "colors bangla", "sun bangla", "sony aath",
    "jalsha movies", "zee bangla cinema", "colors bangla cinema", "akash aath",
    "ruposhi bangla", "calcutta news", "abp ananda", "news18 bangla",
    "republic bangla", "zee 24 ghanta",
)
TITLE_CANONICAL_MAP = {
    "somoy": "Somoy TV", "jamuna": "Jamuna Television", "ekattor": "Ekattor TV",
    "dbc": "DBC News", "news24": "News 24", "independent": "Independent Television",
    "maasranga": "Maasranga Television", "deepto": "Deepto TV",
    "boishakhi": "Boishakhi TV", "desh": "Desh TV", "nagorik": "Nagorik TV",
    "g tv": "GTV", "gazi tv": "GTV", "global tv": "Global Television",
    "nexus tv": "Nexus Television",
}
STREAM_KEYS = {"url", "stream_url", "streamurl", "hls", "dash", "m3u8", "mpd", "playback_url", "playbackurl", "manifest"}


def timestamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def load_config():
    cp = configparser.ConfigParser()
    if CONFIG_FILE.exists():
        cp.read(CONFIG_FILE, encoding="utf-8")
    a = cp["AynaOTT"] if cp.has_section("AynaOTT") else {}
    n = cp["Network"] if cp.has_section("Network") else {}
    o = cp["Output"] if cp.has_section("Output") else {}

    def s(sec, key, default):
        return str(sec.get(key, default)).strip()
    def i(sec, key, default):
        try: return int(sec.get(key, default))
        except (TypeError, ValueError): return default
    def f(sec, key, default):
        try: return float(sec.get(key, default))
        except (TypeError, ValueError): return default
    def b(sec, key, default):
        val = str(sec.get(key, str(default))).strip().lower()
        return val in ("1", "true", "yes", "on")

    out = Path(s(o, "directory", "output"))
    if not out.is_absolute(): out = ROOT / out
    return {
        "base_url": s(a, "base_url", "https://web.aynaott.com").rstrip("/"),
        "tenant_id": s(a, "tenant_id", ""),
        "per_page": max(1, i(a, "per_page", 100)),
        "max_pages": max(1, i(a, "max_pages", 100)),
        "max_workers": max(1, i(n, "max_workers", 15)),
        "timeout": max(1, i(n, "timeout", 15)),
        "retries": max(1, i(n, "retries", 3)),
        "retry_delay": max(0, f(n, "retry_delay", 2.0)),
        # Keep the uploaded config's verify_ssl=false behavior unchanged.
        "verify_ssl": b(n, "verify_ssl", False),
        "user_agent": s(n, "user_agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/151.0.0.0 Safari/537.36"),
        "output_dir": out,
        "m3u_file": s(o, "m3u_file", "aynaott_live.m3u"),
        "json_file": s(o, "json_file", "aynaott_live.json"),
        "include_paid": b(o, "include_paid", True),
        "add_channel_number": b(o, "add_channel_number", True),
        "number_start": i(o, "number_start", 1),
        "paid_label": s(o, "paid_label", " [PAID]"),
        "developer": s(o, "developer", "Custom AynaOTT Scraper"),
        "source_url": s(o, "source_url", "https://web.aynaott.com"),
        "sort_bd_first": b(o, "sort_bd_first", True),
        "merge_file": s(o, "merge_file", "discovered_imported.m3u"),
    }


def ssl_context(verify):
    if verify: return ssl.create_default_context()
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def normalize_title(raw):
    value = re.sub(r"\s+", " ", str(raw or "")).strip()
    value = re.sub(r"\s*[\(\[]\s*(hd|fhd|sd|4k|live|bd)\s*[\)\]]\s*$", "", value, flags=re.I).strip(" -|")
    if not value: return "Unknown"
    if value.casefold() in TITLE_CANONICAL_MAP: return TITLE_CANONICAL_MAP[value.casefold()]
    acronyms = {"btv":"BTV", "ntv":"NTV", "rtv":"RTV", "gtv":"GTV", "dbc":"DBC", "atn":"ATN", "tv":"TV"}
    return " ".join(acronyms.get(w.casefold(), w.capitalize() if w.islower() else w) for w in value.split())


def classify_group(title, categories):
    low = title.casefold()
    cats = " ".join(str(x).casefold() for x in categories)
    if any(x in low for x in KOLKATA_MARKERS) or "kolkata" in cats: return "Kolkata Bangla"
    if any(x in low for x in BD_PRIORITY_ORDER) or "bangladesh" in cats or "bangladeshi" in cats: return "Bangladesh TV"
    return categories[0] if categories else "Live TV"


def bd_priority_index(title):
    low = title.casefold()
    for idx, marker in enumerate(BD_PRIORITY_ORDER):
        if marker == low or marker in low: return idx
    return len(BD_PRIORITY_ORDER)


def valid_stream_url(value):
    if not isinstance(value, str): return False
    value = value.strip()
    if not value or any(ch.isspace() for ch in value): return False
    if value.startswith("//"): return False
    try:
        p = urlparse(value)
        return p.scheme in ("http", "https") and bool(p.netloc) and not any(x in value.lower() for x in ("window.location", "javascript:", "undefined", "null"))
    except Exception:
        return False


def extract_stream_url(data):
    """Prefer URLs nested under stream/playback objects over unrelated media URLs."""
    candidates = []
    def walk(obj, path=(), depth=0):
        if depth > 8: return
        if isinstance(obj, dict):
            for key, value in obj.items():
                k = re.sub(r"[^a-z0-9_]", "", str(key).lower())
                if k in STREAM_KEYS and isinstance(value, str):
                    context = " ".join(path).lower()
                    score = 0
                    if any(x in context for x in ("stream", "playback", "manifest")): score += 10
                    if k in ("stream_url", "streamurl", "hls", "dash", "m3u8", "mpd", "playback_url", "playbackurl", "manifest"): score += 5
                    candidates.append((score, value.strip()))
                walk(value, path + (k,), depth + 1)
        elif isinstance(obj, list):
            for value in obj[:500]: walk(value, path, depth + 1)
    walk(data)
    for _, candidate in sorted(candidates, key=lambda x: x[0], reverse=True):
        if valid_stream_url(candidate): return candidate
    return ""


def atomic_write(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(content, encoding="utf-8", newline="\n")
    os.replace(tmp, path)


class AynaOTTScraper:
    def __init__(self, cfg):
        self.cfg = cfg
        self.ctx = ssl_context(cfg["verify_ssl"])
        self.stats = {"catalog_records": 0, "unique_catalog": 0, "detail_success": 0, "rejected_urls": 0, "failed_details": 0}

    def fetch_json(self, url):
        headers = {"User-Agent": self.cfg["user_agent"], "Accept": "application/json, text/plain, */*", "Cache-Control": "no-cache"}
        if self.cfg["tenant_id"]: headers["X-Tenant-Id"] = self.cfg["tenant_id"]
        for attempt in range(1, self.cfg["retries"] + 1):
            try:
                req = Request(url, headers=headers, method="GET")
                with urlopen(req, context=self.ctx, timeout=self.cfg["timeout"]) as response:
                    raw = response.read()
                data = json.loads(raw.decode("utf-8-sig"))
                return data
            except KeyboardInterrupt:
                raise
            except (HTTPError, URLError, TimeoutError, json.JSONDecodeError, OSError, ValueError) as exc:
                if attempt < self.cfg["retries"]:
                    delay = self.cfg["retry_delay"] * attempt
                    print(f"[{timestamp()}] Retry {attempt}/{self.cfg['retries']-1}: {exc}")
                    time.sleep(delay)
                else:
                    print(f"[{timestamp()}] FAILED {url}: {exc}")
        return None

    def get_all_channels(self):
        found, seen_slugs, seen_pages = [], set(), set()
        for page in range(1, self.cfg["max_pages"] + 1):
            url = f"{self.cfg['base_url']}/api/v5/catalog/contents?type=live-tvs&per_page={self.cfg['per_page']}&page={page}"
            data = self.fetch_json(url)
            if not isinstance(data, dict):
                print(f"[{timestamp()}] Catalog page {page}: invalid/empty JSON response; stopping pagination")
                break
            records = data.get("records")
            if not isinstance(records, list) or not records: break
            self.stats["catalog_records"] += len(records)
            # Detect APIs that ignore page and return the same content repeatedly.
            page_signature = tuple(str(r.get("slug", "")) for r in records if isinstance(r, dict))
            if page_signature in seen_pages:
                print(f"[{timestamp()}] Repeated catalog page detected at page {page}; stopping")
                break
            seen_pages.add(page_signature)
            for rec in records:
                if not isinstance(rec, dict): continue
                slug = str(rec.get("slug", "")).strip()
                if slug and slug not in seen_slugs:
                    seen_slugs.add(slug)
                    found.append({"order": len(found), "slug": slug, "data": rec})
            print(f"[{timestamp()}] Catalog page {page}: {len(records)} records, {len(found)} unique")
            if len(records) < self.cfg["per_page"]: break
        self.stats["unique_catalog"] = len(found)
        return found

    def fetch_channel_stream(self, item):
        rec0 = item["data"]
        raw_title = str(rec0.get("title") or "Unknown").strip()
        detail_url = f"{self.cfg['base_url']}/api/v5/browse/live-tvs/{item['slug']}"
        detail = self.fetch_json(detail_url)
        if not isinstance(detail, dict): return None, "detail_api_failed"
        record = detail.get("record", detail)
        if not isinstance(record, dict): return None, "invalid_detail_record"
        stream_url = extract_stream_url(record)
        if not stream_url:
            return None, "missing_or_invalid_stream_url"
        images = record.get("images", rec0.get("images", {}))
        if not isinstance(images, dict): images = {}
        logo = str(images.get("thumbnail_url") or "").strip()
        if logo and logo.startswith("/"): logo = self.cfg["base_url"] + logo
        access = record.get("access", rec0.get("access", {}))
        if not isinstance(access, dict): access = {}
        access = str(access.get("level", "free") or "free").lower()
        tax = record.get("taxonomies", {})
        categories = []
        if isinstance(tax, dict) and isinstance(tax.get("category", []), list):
            categories = sorted({str(x.get("title", "")).strip() for x in tax["category"] if isinstance(x, dict) and x.get("title")})
        title = normalize_title(raw_title)
        return ({"order": item["order"], "id": str(record.get("id", rec0.get("id", ""))), "slug": item["slug"], "title": title, "raw_title": raw_title, "group": classify_group(title, categories), "description": str(record.get("description", rec0.get("description", "")) or ""), "logo": logo, "stream_url": stream_url, "access_level": access, "categories": categories, "nav_path": f"{self.cfg['base_url']}/live-tvs/{item['slug']}"}, "ok")

    def scrape(self):
        catalog = self.get_all_channels()
        if not catalog: raise RuntimeError("No channels found from AynaOTT catalog; existing outputs preserved.")
        results = []
        with ThreadPoolExecutor(max_workers=self.cfg["max_workers"]) as pool:
            futures = [pool.submit(self.fetch_channel_stream, item) for item in catalog]
            for idx, future in enumerate(as_completed(futures), 1):
                try: result, status = future.result()
                except Exception as exc:
                    result, status = None, "worker_exception"
                    print(f"[{timestamp()}] Worker error: {exc}")
                if result:
                    self.stats["detail_success"] += 1
                    if self.cfg["include_paid"] or result["access_level"] != "subscription": results.append(result)
                else:
                    if status == "missing_or_invalid_stream_url": self.stats["rejected_urls"] += 1
                    else: self.stats["failed_details"] += 1
                if idx == len(catalog) or idx % 25 == 0:
                    print(f"[{timestamp()}] Detail progress {idx}/{len(catalog)} | accepted {len(results)}")
        if self.cfg["sort_bd_first"]:
            def key(ch):
                group = ch["group"]
                return (0, bd_priority_index(ch["title"]), ch["title"].casefold()) if group == "Bangladesh TV" else ((1, 0, ch["title"].casefold()) if group == "Kolkata Bangla" else (2, 0, ch["title"].casefold()))
            results.sort(key=key)
        else: results.sort(key=lambda x: x["order"])
        for no, ch in enumerate(results, start=self.cfg["number_start"]): ch["channel_number"] = no
        return results


def attr_escape(value):
    return str(value).replace('"', "'").replace("\r", " ").replace("\n", " ").strip()


def generate_m3u(channels, cfg):
    lines = ["#EXTM3U", f"# Generated: {timestamp()}", f"# Developer: {cfg['developer']}", f"# Source: {cfg['source_url']}", f"# Total Channels: {len(channels)}", ""]
    for ch in channels:
        attrs = [f'tvg-id="{attr_escape(ch["id"])}"', f'tvg-name="{attr_escape(ch["title"])}"']
        if ch["logo"]: attrs.append(f'tvg-logo="{attr_escape(ch["logo"])}"')
        if cfg["add_channel_number"]: attrs.append(f'tvg-chno="{ch["channel_number"]}"')
        title = ch["title"] + (cfg["paid_label"] if ch["access_level"] == "subscription" else "")
        lines += [f'#EXTINF:-1 {" ".join(attrs)} group-title="{attr_escape(ch["group"])}",{title}', ch["stream_url"], ""]
    return "\n".join(lines)


def generate_json(channels, cfg, stats):
    return {"metadata": {"title": "AynaOTT Live TV Playlist", "generated_at": timestamp(), "developer": cfg["developer"], "source": cfg["source_url"], "total_channels": len(channels), "free_channels": sum(x["access_level"] != "subscription" for x in channels), "paid_channels": sum(x["access_level"] == "subscription" for x in channels), "discovery_stats": stats, "order": "BD priority + Kolkata Bangla + others" if cfg["sort_bd_first"] else "AynaOTT catalog order"}, "channels": channels}


def parse_m3u_entries(text, validate_urls=True):
    entries, current = [], None
    for raw in text.splitlines():
        line = raw.strip()
        if not line: continue
        if line.startswith("#EXTINF"): current = line
        elif line.startswith("#"): continue
        else:
            if (valid_stream_url(line) or not validate_urls):
                entries.append((current or '#EXTINF:-1 group-title="Bangladesh TV",AynaOTT Channel', line))
            current = None
    return entries


def merge_into_imported(source_path, cfg):
    target = Path(cfg["merge_file"])
    if not target.is_absolute(): target = ROOT / target
    old = target.read_text(encoding="utf-8", errors="ignore") if target.exists() else ""
    existing = parse_m3u_entries(old, validate_urls=False)
    seen = {re.sub(r"\s+", "", url).casefold() for _, url in existing}
    source = parse_m3u_entries(source_path.read_text(encoding="utf-8", errors="ignore"))
    added = 0
    merged = list(existing)
    for extinf, url in source:
        key = re.sub(r"\s+", "", url).casefold()
        if key in seen: continue
        seen.add(key); merged.append((extinf, url)); added += 1
    if not merged:
        print(f"[{timestamp()}] Merge skipped: no valid entries; existing imported playlist preserved")
        return 0
    out = ["#EXTM3U"]
    for extinf, url in merged: out += [extinf, url]
    atomic_write(target, "\n".join(out) + "\n")
    print(f"[{timestamp()}] Merge complete: added {added}, duplicates/skipped {len(source)-added}, total {len(merged)} -> {target}")
    return added


def main():
    try:
        cfg = load_config()
        cfg["output_dir"].mkdir(parents=True, exist_ok=True)
        print("=" * 72 + "\nAynaOTT Single-File Discovery + Merge\n" + "=" * 72)
        scraper = AynaOTTScraper(cfg)
        channels = scraper.scrape()
        if not channels: raise RuntimeError("No valid stream URLs found; previous output files were not replaced.")
        m3u_path = cfg["output_dir"] / cfg["m3u_file"]
        json_path = cfg["output_dir"] / cfg["json_file"]
        atomic_write(m3u_path, generate_m3u(channels, cfg))
        atomic_write(json_path, json.dumps(generate_json(channels, cfg, scraper.stats), ensure_ascii=False, indent=2))
        added = merge_into_imported(m3u_path, cfg)
        print("-" * 72)
        print(f"Catalog records : {scraper.stats['catalog_records']}")
        print(f"Unique catalog  : {scraper.stats['unique_catalog']}")
        print(f"Detail success  : {scraper.stats['detail_success']}")
        print(f"Rejected URLs   : {scraper.stats['rejected_urls']}")
        print(f"Detail failures : {scraper.stats['failed_details']}")
        print(f"Playlist output : {m3u_path}")
        print(f"JSON report     : {json_path}")
        print(f"Merged new URLs : {added}")
        print("NOTE: URL syntax was checked; live playback was NOT verified.")
        return 0
    except KeyboardInterrupt:
        print("\nStopped by user."); return 130
    except Exception as exc:
        print(f"[{timestamp()}] ERROR: {exc}"); return 1


if __name__ == "__main__":
    sys.exit(main())
