#!/usr/bin/env python3
# ENGINE: {"output": "playlists/aynaott.m3u", "priority": 10, "timeout": 10}
"""AynaOTT scraper -> playlists/aynaott.m3u (standalone, no auto_update dependency)"""
from __future__ import annotations

import datetime
import html
import ipaddress
import json
import os
import re
import socket
import ssl
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from concurrent.futures import TimeoutError as FuturesTimeoutError
from typing import Any, Dict, List, Optional, Set, Tuple
from urllib.parse import urlparse

from engine import save_channels

AYNAOTT_ENABLED = os.getenv("AYNAOTT_ENABLED", "true").lower() in ("1", "true", "yes", "on")
AYNAOTT_BASE_URL = os.getenv("AYNAOTT_BASE_URL", "https://web.aynaott.com").rstrip("/")
AYNAOTT_TENANT_ID = os.getenv("AYNAOTT_TENANT_ID", "").strip()
AYNAOTT_PER_PAGE = max(1, min(200, int(os.getenv("AYNAOTT_PER_PAGE", "100"))))
AYNAOTT_MAX_PAGES = max(1, min(500, int(os.getenv("AYNAOTT_MAX_PAGES", "100"))))
AYNAOTT_MAX_WORKERS = max(1, min(32, int(os.getenv("AYNAOTT_MAX_WORKERS", "12"))))
AYNAOTT_INCLUDE_PAID = os.getenv("AYNAOTT_INCLUDE_PAID", "true").lower() in ("1", "true", "yes", "on")
AYNAOTT_WORKER_TIMEOUT = max(60, int(os.getenv("AYNAOTT_WORKER_TIMEOUT", "180")))
AYNAOTT_DEBUG_SAMPLE_LIMIT = max(0, int(os.getenv("AYNAOTT_DEBUG_SAMPLE_LIMIT", "5")))

TOTAL_TIMEOUT = float(os.getenv("HTTP_TIMEOUT", "10"))
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0.0.0 Safari/537.36"
)

_SSL_VERIFY = os.getenv("SSL_VERIFY", "1").strip().lower() not in ("0", "false", "no", "off")
SSL_CTX = ssl.create_default_context()
if not _SSL_VERIFY:
    SSL_CTX.check_hostname = False
    SSL_CTX.verify_mode = ssl.CERT_NONE


def log(msg: str) -> None:
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {msg}")


def clean_url(raw_url: str) -> str:
    url = html.unescape((raw_url or "").strip()).replace("\\/", "/")
    if "|" in url:
        url = url.split("|", 1)[0].strip()
    return url.strip()


def normalize_url_key(raw_url: str) -> str:
    cleaned = clean_url(raw_url)
    parsed = urlparse(cleaned)
    if not parsed.scheme or not parsed.netloc:
        return cleaned.lower()
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}{parsed.path}"


def normalize_category_label(label: str) -> str:
    cleaned = re.sub(r"\s+", " ", (label or "").strip())
    return cleaned or "Bangladesh / Entertainment"


def _is_private_or_loopback_ip(ip_str: str) -> bool:
    try:
        addr = ipaddress.ip_address(ip_str)
        return (
            addr.is_private
            or addr.is_loopback
            or addr.is_link_local
            or addr.is_multicast
            or addr.is_reserved
            or addr.is_unspecified
        )
    except ValueError:
        return True


def _ssrf_safe_urlopen(req: urllib.request.Request, timeout: float = 15.0, ssl_ctx: Optional[ssl.SSLContext] = None):
    parsed = urlparse(req.full_url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError(f"Unsupported URL scheme or host: {req.full_url}")

    host = parsed.hostname
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    for info in infos:
        ip_str = info[4][0]
        if _is_private_or_loopback_ip(ip_str):
            raise ValueError(f"Blocked private/loopback IP for {host}: {ip_str}")

    return urllib.request.urlopen(req, timeout=timeout, context=ssl_ctx or SSL_CTX)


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
        with _ssrf_safe_urlopen(req, timeout=max(8.0, TOTAL_TIMEOUT + 5.0), ssl_ctx=SSL_CTX) as resp:
            raw = resp.read(2_000_000)
            data = json.loads(raw.decode("utf-8", errors="ignore"))
            return data if isinstance(data, dict) else None
    except Exception as exc:
        log(f"AynaOTT fetch failed: {url} -> {exc}")
        return None


def _extract_stream_url(rec: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    stream_headers: Dict[str, Any] = {}
    stream_url = ""

    stream = rec.get("stream")
    if isinstance(stream, dict):
        if isinstance(stream.get("headers"), dict):
            stream_headers.update(stream["headers"])
        for key in ("url", "hls", "m3u8", "dash", "mpd", "src", "file"):
            val = stream.get(key)
            if isinstance(val, str) and val.strip():
                stream_url = val.strip()
                break

    if not stream_url:
        playback = rec.get("playback")
        if isinstance(playback, dict):
            if isinstance(playback.get("headers"), dict):
                stream_headers.update(playback["headers"])
            for key in ("url", "hls", "m3u8", "dash", "mpd", "src"):
                val = playback.get(key)
                if isinstance(val, str) and val.strip():
                    stream_url = val.strip()
                    break

    if not stream_url:
        sources = rec.get("sources")
        if isinstance(sources, list):
            for s in sources:
                if isinstance(s, dict):
                    val = s.get("url") or s.get("src") or s.get("file")
                    if isinstance(val, str) and val.strip():
                        stream_url = val.strip()
                        if isinstance(s.get("headers"), dict):
                            stream_headers.update(s["headers"])
                        break

    if not stream_url:
        for key in ("stream_url", "hls", "dash", "m3u8", "mpd", "url", "playback_url"):
            val = rec.get(key)
            if isinstance(val, str) and val.strip():
                stream_url = val.strip()
                break

    if isinstance(rec.get("headers"), dict):
        stream_headers.update(rec["headers"])

    return stream_url, stream_headers


def _extract_catalog_records(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    records = data.get("records")
    if isinstance(records, list):
        return records
    for key in ("data", "items", "channels", "results"):
        val = data.get(key)
        if isinstance(val, list):
            return val
    result = data.get("result")
    if isinstance(result, dict):
        for key in ("records", "data", "items", "channels"):
            val = result.get(key)
            if isinstance(val, list):
                return val
    return []


def _aynaott_fetch_channel_stream(
    item: Dict[str, Any],
) -> Tuple[str, Optional[Dict[str, str]], Optional[str]]:
    slug = str(item.get("slug") or "").strip()
    channel_data = item.get("data") or {}
    if not slug or not isinstance(channel_data, dict):
        return "invalid_item", None, None

    access = channel_data.get("access") if isinstance(channel_data.get("access"), dict) else {}
    access_level = str(access.get("level") or "free").strip().lower()
    if not AYNAOTT_INCLUDE_PAID and access_level == "subscription":
        return "skipped_paid", None, None

    raw_title = str(channel_data.get("title") or "Unknown").strip() or "Unknown"
    detail_url = f"{AYNAOTT_BASE_URL}/api/v5/browse/live-tvs/{urllib.parse.quote(slug, safe='')}"
    data = _aynaott_fetch_json(detail_url)
    if not data:
        return "empty_detail", None, None

    rec = data.get("record") or data.get("data") or data
    if not isinstance(rec, dict):
        return "invalid_record", None, None

    stream_url, stream_headers = _extract_stream_url(rec)
    if not stream_url:
        detail_info = f"slug={slug} access={access_level} keys={list(rec.keys())}"
        return "no_stream_url", None, detail_info

    stream_url = clean_url(urllib.parse.urljoin(AYNAOTT_BASE_URL + "/", stream_url))
    if not stream_url:
        return "invalid_stream_url", None, f"slug={slug}"

    referer = str(
        stream_headers.get("Referer")
        or stream_headers.get("referer")
        or rec.get("referer")
        or rec.get("referrer")
        or f"{AYNAOTT_BASE_URL}/"
    ).strip()
    user_agent = str(
        stream_headers.get("User-Agent")
        or stream_headers.get("user-agent")
        or rec.get("user_agent")
        or USER_AGENT
    ).strip()

    taxonomies = rec.get("taxonomies") if isinstance(rec.get("taxonomies"), dict) else {}
    cat_list = taxonomies.get("category") if isinstance(taxonomies.get("category"), list) else []
    categories = [str(c.get("title") or "").strip() for c in cat_list if isinstance(c, dict) and c.get("title")]
    raw_group = normalize_category_label(categories[0] if categories else "Bangladesh / Entertainment")

    return (
        "ok",
        {
            "name": raw_title,
            "tvg_id": str(channel_data.get("id") or slug).strip(),
            "epg_name": raw_title,
            "group": raw_group,
            "url": stream_url,
            "source_url": f"{AYNAOTT_BASE_URL}/live-tvs/{slug}",
            "source_type": "aynaott_live",
            "referer": referer,
            "user_agent": user_agent,
        },
        None,
    )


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
        records = _extract_catalog_records(data)
        if not records:
            break
        for record in records:
            if not isinstance(record, dict):
                continue
            slug = str(record.get("slug") or "").strip()
            if slug and slug not in seen_slugs:
                seen_slugs.add(slug)
                catalog.append({"slug": slug, "data": record})

        meta = data.get("meta") or data.get("pagination") or {}
        last_page = meta.get("last_page") or meta.get("total_pages")
        if last_page is not None:
            try:
                if page >= int(last_page):
                    break
            except (TypeError, ValueError):
                pass
        elif len(records) < AYNAOTT_PER_PAGE:
            break

    if not catalog:
        return False, [], "aynaott_empty_catalog"

    log(f"AynaOTT inline scraper -> {len(catalog)} catalog channel(s) found; fetching stream URLs...")
    results: List[Dict[str, str]] = []
    seen_urls: Set[str] = set()
    stats: Counter[str] = Counter()
    debug_samples: List[str] = []

    with ThreadPoolExecutor(max_workers=AYNAOTT_MAX_WORKERS) as pool:
        fmap = {pool.submit(_aynaott_fetch_channel_stream, item): item["slug"] for item in catalog}
        try:
            for fut in as_completed(fmap, timeout=AYNAOTT_WORKER_TIMEOUT):
                try:
                    status, res, debug_info = fut.result(timeout=15)
                except Exception as exc:
                    stats["worker_error"] += 1
                    log(f"AynaOTT worker error ({fmap[fut]}): {exc}")
                    continue
                stats[status] += 1
                if debug_info and len(debug_samples) < AYNAOTT_DEBUG_SAMPLE_LIMIT:
                    debug_samples.append(debug_info)
                if status == "ok" and res and res.get("url"):
                    u_key = normalize_url_key(res["url"])
                    if u_key and u_key not in seen_urls:
                        seen_urls.add(u_key)
                        results.append(res)
                    else:
                        stats["duplicate_url"] += 1
        except FuturesTimeoutError:
            stats["pool_timeout"] += 1
            log("AynaOTT inline scraper timed out; using partial results.")

    log(f"AynaOTT stats -> {dict(stats)}")
    for sample in debug_samples:
        log(f"AynaOTT debug sample -> {sample}")

    log(f"AynaOTT inline scraper -> extracted {len(results)} unique stream(s).")
    return bool(results), results, "aynaott_inline_ok" if results else "aynaott_no_streams"


def main() -> int:
    ok, items, reason = scrape_aynaott_candidates()
    print(f"[AYNAOTT] {len(items)} ({reason})")
    save_channels("playlists/aynaott.m3u", items)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
