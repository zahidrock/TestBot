#!/usr/bin/env python3
"""AynaOTT scraper -> playlists/aynaott.m3u"""
from __future__ import annotations

import json
import os
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import Future, ThreadPoolExecutor, as_completed
from concurrent.futures import TimeoutError as FuturesTimeoutError
from typing import Any, Dict, List, Optional, Set, Tuple

from auto_update import SSL_CTX, TOTAL_TIMEOUT, USER_AGENT, _ssrf_safe_urlopen, clean_url, log, normalize_category_label, normalize_url_key
from merge_source_playlists import save_channels

AYNAOTT_ENABLED = os.getenv("AYNAOTT_ENABLED", "true").lower() in ("1", "true", "yes", "on")


AYNAOTT_BASE_URL = os.getenv("AYNAOTT_BASE_URL", "https://web.aynaott.com").rstrip("/")


AYNAOTT_TENANT_ID = os.getenv("AYNAOTT_TENANT_ID", "").strip()


AYNAOTT_PER_PAGE = max(1, min(200, int(os.getenv("AYNAOTT_PER_PAGE", "100"))))


AYNAOTT_MAX_PAGES = max(1, min(500, int(os.getenv("AYNAOTT_MAX_PAGES", "100"))))


AYNAOTT_MAX_WORKERS = max(1, min(32, int(os.getenv("AYNAOTT_MAX_WORKERS", "12"))))


AYNAOTT_INCLUDE_PAID = os.getenv("AYNAOTT_INCLUDE_PAID", "true").lower() in ("1", "true", "yes", "on")


def _aynaott_fetch_json(url: str) -> Optional[Dict[str, Any]]:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json, text/plain, */*",
        "Cache-Control": "no-cache",
        "Referer": f"{AYNAOTT_BASE_URL}/",
        "Origin": AYNAOTT_BASE_URL,
    }
    if AYNAOTT_TENANT_ID:
        headers["X-Tenant-Id"] = AYNAOTT_TENANT_ID
    try:
        req = urllib.request.Request(url, headers=headers, method="GET")
        with _ssrf_safe_urlopen(req, timeout=max(5.0, TOTAL_TIMEOUT + 3.0), ssl_ctx=SSL_CTX) as resp:
            raw = resp.read(2_000_000)
            data = json.loads(raw.decode("utf-8", errors="ignore"))
            return data if isinstance(data, dict) else None
    except Exception as exc:
        log(f"AynaOTT fetch failed: {url} -> {exc}")
        return None


def _aynaott_fetch_channel_stream(item: Dict[str, Any]) -> Optional[Dict[str, str]]:
    slug = str(item.get("slug") or "").strip()
    channel_data = item.get("data") or {}
    if not slug or not isinstance(channel_data, dict):
        return None

    access = channel_data.get("access") if isinstance(channel_data.get("access"), dict) else {}
    access_level = str(access.get("level") or "free").strip().lower()
    if not AYNAOTT_INCLUDE_PAID and access_level == "subscription":
        return None

    raw_title = str(channel_data.get("title") or "Unknown").strip() or "Unknown"
    detail_url = f"{AYNAOTT_BASE_URL}/api/v5/browse/live-tvs/{urllib.parse.quote(slug, safe='')}"
    data = _aynaott_fetch_json(detail_url)
    if not data:
        return None

    rec = data.get("record", data)
    if not isinstance(rec, dict):
        return None

    stream = rec.get("stream") if isinstance(rec.get("stream"), dict) else {}
    stream_url = str(stream.get("url") or "").strip()
    if not stream_url:
        for key in ("stream_url", "hls", "dash", "m3u8", "mpd"):
            val = rec.get(key)
            if val:
                stream_url = str(val).strip()
                break
    if not stream_url:
        return None

    stream_url = clean_url(urllib.parse.urljoin(AYNAOTT_BASE_URL + "/", stream_url))
    if not stream_url:
        return None

    stream_headers: Dict[str, Any] = {}
    if isinstance(stream.get("headers"), dict):
        stream_headers.update(stream["headers"])
    if isinstance(rec.get("headers"), dict):
        stream_headers.update(rec["headers"])

    referer = str(
        stream_headers.get("Referer") or stream_headers.get("referer")
        or rec.get("referer") or rec.get("referrer") or f"{AYNAOTT_BASE_URL}/"
    ).strip()
    user_agent = str(
        stream_headers.get("User-Agent") or stream_headers.get("user-agent")
        or rec.get("user_agent") or USER_AGENT
    ).strip()

    taxonomies = rec.get("taxonomies") if isinstance(rec.get("taxonomies"), dict) else {}
    cat_list = taxonomies.get("category") if isinstance(taxonomies.get("category"), list) else []
    categories = [str(c.get("title") or "").strip() for c in cat_list if isinstance(c, dict) and c.get("title")]
    raw_group = normalize_category_label(categories[0] if categories else "Bangladesh / Entertainment")

    return {
        "name": raw_title,
        "tvg_id": str(channel_data.get("id") or slug).strip(),
        "epg_name": raw_title,
        "group": raw_group,
        "url": stream_url,
        "source_url": f"{AYNAOTT_BASE_URL}/live-tvs/{slug}",
        "source_type": "aynaott_live",
        "referer": referer,
        "user_agent": user_agent,
    }


def scrape_aynaott_candidates() -> Tuple[bool, List[Dict[str, str]], str]:
    if not AYNAOTT_ENABLED:
        return False, [], "aynaott_disabled"

    catalog: List[Dict[str, Any]] = []
    seen_slugs: Set[str] = set()
    for page in range(1, AYNAOTT_MAX_PAGES + 1):
        cat_url = (
            f"{AYNAOTT_BASE_URL}/api/v5/catalog/contents"
            f"?type=live-tvs&per_page={AYNAOTT_PER_PAGE}&page={page}"
        )
        data = _aynaott_fetch_json(cat_url)
        if not data:
            break
        records = data.get("records")
        if not isinstance(records, list) or not records:
            break
        for record in records:
            if not isinstance(record, dict):
                continue
            slug = str(record.get("slug") or "").strip()
            if slug and slug not in seen_slugs:
                seen_slugs.add(slug)
                catalog.append({"slug": slug, "data": record})
        if len(records) < AYNAOTT_PER_PAGE:
            break

    if not catalog:
        return False, [], "aynaott_empty_catalog"

    log(f"AynaOTT inline scraper -> {len(catalog)} catalog channel(s) found; fetching stream URLs...")
    results: List[Dict[str, str]] = []
    seen_urls: Set[str] = set()
    with ThreadPoolExecutor(max_workers=AYNAOTT_MAX_WORKERS) as pool:
        fmap = {pool.submit(_aynaott_fetch_channel_stream, item): item["slug"] for item in catalog}
        try:
            for fut in as_completed(fmap, timeout=60):
                try:
                    res = fut.result(timeout=10)
                except Exception as exc:
                    log(f"AynaOTT worker error ({fmap[fut]}): {exc}")
                    continue
                if res and res.get("url"):
                    u_key = normalize_url_key(res["url"])
                    if u_key and u_key not in seen_urls:
                        seen_urls.add(u_key)
                        results.append(res)
        except FuturesTimeoutError:
            log("AynaOTT inline scraper timed out; using partial results.")

    log(f"AynaOTT inline scraper -> extracted {len(results)} unique stream(s).")
    return bool(results), results, "aynaott_inline_ok" if results else "aynaott_no_streams"


def main() -> int:
    ok, items, reason = scrape_aynaott_candidates()
    print(f"[AYNAOTT] {len(items)} ({reason})")
    save_channels(f"playlists/aynaott.m3u", items)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
