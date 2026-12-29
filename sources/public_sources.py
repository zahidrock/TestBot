#!/usr/bin/env python3
"""সব পাবলিক source -> playlists/public.m3u (standalone, no auto_update dependency)"""
from __future__ import annotations

import datetime
import html
import ipaddress
import json
import os
import re
import socket
import ssl
import urllib.error
import urllib.parse
import urllib.request
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse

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

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0.0.0 Safari/537.36"
)
TOTAL_TIMEOUT = float(os.getenv("HTTP_TIMEOUT", "15"))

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


def normalize_category_label(label: str) -> str:
    cleaned = re.sub(r"\s+", " ", (label or "").strip())
    return cleaned or "Unsorted"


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


def _fetch_text(url: str, timeout: float = TOTAL_TIMEOUT) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "*/*",
            "Cache-Control": "no-cache",
        },
        method="GET",
    )
    with _ssrf_safe_urlopen(req, timeout=timeout, ssl_ctx=SSL_CTX) as resp:
        raw = resp.read(25_000_000)
        return raw.decode("utf-8", errors="ignore")


def _extract_attr(extinf: str, key: str) -> str:
    m = re.search(rf'{re.escape(key)}="([^"]*)"', extinf)
    return html.unescape(m.group(1)).strip() if m else ""


def _parse_m3u_feed_items(url: str, default_group: str = "Unsorted") -> Tuple[Dict[str, str], List[Dict[str, str]], str]:
    text = _fetch_text(url)
    lines = text.splitlines()
    items: List[Dict[str, str]] = []
    pending_extinf = ""
    pending_headers: Dict[str, str] = {}

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF:"):
            pending_extinf = line
            pending_headers = {}
            continue
        if line.startswith("#EXTVLCOPT:"):
            opt = line.split(":", 1)[1].strip()
            if opt.lower().startswith("http-referrer="):
                pending_headers["referer"] = opt.split("=", 1)[1].strip()
            elif opt.lower().startswith("http-user-agent="):
                pending_headers["user_agent"] = opt.split("=", 1)[1].strip()
            continue
        if line.startswith("#"):
            continue

        stream_url = clean_url(line)
        if not stream_url.startswith(("http://", "https://")):
            pending_extinf = ""
            pending_headers = {}
            continue

        name = "Channel"
        group = default_group
        logo = ""
        tvg_id = ""
        if pending_extinf:
            tvg_id = _extract_attr(pending_extinf, "tvg-id")
            logo = _extract_attr(pending_extinf, "tvg-logo")
            group = normalize_category_label(_extract_attr(pending_extinf, "group-title") or default_group)
            title = re.sub(r'[\w-]+="[^"]*"', "", pending_extinf).partition(",")[2].strip()
            name = html.unescape(title) or _extract_attr(pending_extinf, "tvg-name") or "Channel"

        items.append({
            "name": name or "Channel",
            "tvg_id": tvg_id,
            "epg_name": name or "Channel",
            "logo": logo,
            "group": group,
            "url": stream_url,
            "source_url": url,
            "source_type": "public_m3u",
            "referer": pending_headers.get("referer", ""),
            "user_agent": pending_headers.get("user_agent", USER_AGENT),
        })
        pending_extinf = ""
        pending_headers = {}

    return {}, items, "ok" if items else "empty"


def _parse_json_api_items(url: str, default_group: str = "Unsorted") -> Tuple[Dict[str, str], List[Dict[str, str]], str]:
    text = _fetch_text(url)
    data = json.loads(text)
    records = data if isinstance(data, list) else (data.get("streams") or data.get("data") or [])
    if not isinstance(records, list):
        return {}, [], "invalid_json"

    items: List[Dict[str, str]] = []
    for rec in records:
        if not isinstance(rec, dict):
            continue
        stream_url = clean_url(str(rec.get("url") or rec.get("stream_url") or ""))
        if not stream_url.startswith(("http://", "https://")):
            continue
        name = str(rec.get("title") or rec.get("name") or rec.get("channel") or "Channel").strip() or "Channel"
        group = normalize_category_label(str(rec.get("group") or rec.get("category") or default_group))
        headers = rec.get("http_headers") if isinstance(rec.get("http_headers"), dict) else {}
        items.append({
            "name": name,
            "tvg_id": str(rec.get("id") or rec.get("channel") or "").strip(),
            "epg_name": name,
            "logo": str(rec.get("logo") or "").strip(),
            "group": group,
            "url": stream_url,
            "source_url": url,
            "source_type": "public_json",
            "referer": str(headers.get("Referer") or rec.get("referrer") or ""),
            "user_agent": str(headers.get("User-Agent") or rec.get("user_agent") or USER_AGENT),
        })

    return {}, items, "ok" if items else "empty"


def main() -> int:
    collected: List[Dict[str, str]] = []
    jobs = [(_parse_m3u_feed_items, u) for u in M3U_SOURCES]
    jobs += [(_parse_json_api_items, u) for u in JSON_SOURCES]
    for parse, url in jobs:
        try:
            _, items, reason = parse(url, "Unsorted")
        except Exception as exc:
            items, reason = [], type(exc).__name__
        print(f"[PUBLIC] {url}: {len(items)} ({reason})")
        collected.extend(items)
    unique: Dict[str, Dict[str, str]] = {}
    for item in collected:
        unique.setdefault(item["url"], item)
    save_channels("playlists/public.m3u", list(unique.values()))
    print(f"[PUBLIC] public.m3u: {len(unique)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
