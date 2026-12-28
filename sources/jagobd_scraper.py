"""JagoBD playlist collector and fallback scraper -> playlists/jagobd.m3u"""
from __future__ import annotations

import html
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Dict, Iterable, List, Optional, Set, Tuple

from auto_update import USER_AGENT, log, normalize_category_label, parse_m3u_to_channel_dicts
from merge_source_playlists import save_channels

JAGOBD_SOURCE_LABEL = "jagobd_official"
JAGOBD_SCRAPE_SOURCE_LABEL = "jagobd_scrape"

DEFAULT_JAGOBD_PAGES: Tuple[str, ...] = (
    "https://www.jagobd.com/",
    "https://jagobd.com/",
)

STREAM_URL_PATTERN = re.compile(
    r"""https?://[^\s"'<>\\)]+?\.(?:m3u8|m3u|mpd)(?:\?[^\s"'<>\\)]*)?""",
    re.IGNORECASE,
)
RELATIVE_STREAM_PATTERN = re.compile(
    r"""(?:src|file|url|hls|stream)["']?\s*[:=]\s*["']([^"']+?\.(?:m3u8|m3u|mpd)(?:\?[^"']*)?)["']""",
    re.IGNORECASE,
)
TITLE_TAG_PATTERN = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
ANCHOR_PATTERN = re.compile(
    r"""<a[^>]+href=["']([^"']+)["'][^>]*>(.*?)</a>""",
    re.IGNORECASE | re.DOTALL,
)


def _is_valid_http_url(url: str) -> bool:
    parsed = urllib.parse.urlparse(url.strip())
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def _fetch_text(url: str, referer: Optional[str] = None, max_bytes: int = 5_000_000) -> Tuple[Optional[str], str]:
    if not _is_valid_http_url(url):
        return None, "invalid_scheme"

    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/vnd.apple.mpegurl,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,bn;q=0.8",
    }
    if referer:
        headers["Referer"] = referer

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read(max_bytes)
            charset = resp.headers.get_content_charset() or "utf-8"
            return raw.decode(charset, errors="ignore"), "ok"
    except urllib.error.HTTPError as exc:
        return None, f"http_{exc.code}"
    except urllib.error.URLError as exc:
        reason = getattr(exc.reason, "args", [exc.reason])[0] if exc.reason else "url_error"
        return None, f"url_error:{reason}"
    except TimeoutError:
        return None, "timeout"
    except Exception as exc:
        return None, f"{type(exc).__name__}"


def _clean_channel_name(raw_name: str, fallback_url: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", " ", raw_name or ""))
    text = re.sub(r"\s+", " ", text).strip(" -|:/")
    if text:
        return text
    parsed = urllib.parse.urlparse(fallback_url)
    slug = os.path.basename(parsed.path) or parsed.netloc
    return slug.replace("_", " ").replace("-", " ").strip() or "JagoBD Channel"


def _build_channel_record(
    name: str,
    url: str,
    group: str = "Bangladesh / Entertainment",
    source_url: str = JAGOBD_SOURCE_LABEL,
    source_type: str = "jagobd_official",
    referer: str = "",
    user_agent: str = "",
) -> Dict[str, str]:
    clean_name = _clean_channel_name(name, url)
    return {
        "name": clean_name,
        "epg_name": clean_name,
        "group": normalize_category_label(group or "Bangladesh / Entertainment"),
        "url": url.strip(),
        "source_url": source_url,
        "source_type": source_type,
        "referer": referer,
        "user_agent": user_agent or USER_AGENT,
    }


def load_jagobd_playlist() -> Tuple[bool, List[Dict[str, str]], str]:
    """Read the M3U supplied via JAGOBD_PLAYLIST_URL without logging secrets."""
    feed_url = (os.getenv("JAGOBD_PLAYLIST_URL") or "").strip()
    if not feed_url:
        return False, [], "jagobd_not_configured"

    text, status = _fetch_text(feed_url, max_bytes=5_000_000)
    if text is None:
        log(f"JagoBD playlist fetch failed ({status}).")
        return False, [], f"jagobd_fetch_failed:{status}"

    try:
        _, entries = parse_m3u_to_channel_dicts(text)
    except Exception as exc:
        log(f"JagoBD playlist parse failed ({type(exc).__name__}).")
        return False, [], f"jagobd_parse_failed:{type(exc).__name__}"

    items = [
        _build_channel_record(
            name=e.get("name") or "",
            url=e["url"],
            group=e.get("group") or "Bangladesh / Entertainment",
            source_url=JAGOBD_SOURCE_LABEL,
            source_type="jagobd_official",
            referer=e.get("referer", ""),
            user_agent=e.get("user_agent", ""),
        )
        for e in entries
        if e.get("url") and _is_valid_http_url(e["url"])
    ]
    log(f"JagoBD playlist -> {len(items)} channel(s).")
    return bool(items), items, "jagobd_ok" if items else "jagobd_empty"


def _extract_json_streams(obj: object, base_url: str, out: List[Tuple[str, str, str]]) -> None:
    if isinstance(obj, dict):
        title = str(obj.get("title") or obj.get("name") or obj.get("channel") or "")
        group = str(obj.get("group") or obj.get("category") or "Bangladesh / Entertainment")
        for _, val in obj.items():
            if isinstance(val, str) and re.search(r"\.(?:m3u8|m3u|mpd)(?:\?|$)", val, re.IGNORECASE):
                full_url = urllib.parse.urljoin(base_url, val)
                if _is_valid_http_url(full_url):
                    out.append((title, full_url, group))
            elif isinstance(val, (dict, list)):
                _extract_json_streams(val, base_url, out)
    elif isinstance(obj, list):
        for item in obj:
            _extract_json_streams(item, base_url, out)


def _get_scrape_targets() -> List[str]:
    env_urls = (os.getenv("JAGOBD_SCRAPE_URLS") or "").strip()
    if not env_urls:
        return list(DEFAULT_JAGOBD_PAGES)
    targets = [u.strip() for u in re.split(r"[\s,;]+", env_urls) if u.strip()]
    return [u for u in targets if _is_valid_http_url(u)]


def scrape_jagobd_pages() -> Tuple[bool, List[Dict[str, str]], str]:
    """Fallback HTML/JSON/manifest scraper for JagoBD pages."""
    targets = _get_scrape_targets()
    if not targets:
        return False, [], "jagobd_no_scrape_targets"

    collected: List[Dict[str, str]] = []
    visited_pages: Set[str] = set()
    sub_pages: List[Tuple[str, str]] = []
    errors: List[str] = []

    for page_url in targets:
        if page_url in visited_pages:
            continue
        visited_pages.add(page_url)

        body, status = _fetch_text(page_url, max_bytes=3_000_000)
        if body is None:
            errors.append(f"{page_url}:{status}")
            continue

        page_title_match = TITLE_TAG_PATTERN.search(body)
        page_title = page_title_match.group(1) if page_title_match else "JagoBD"

        # 1. Direct stream URLs in HTML/inline scripts
        for match in STREAM_URL_PATTERN.finditer(body):
            stream_url = html.unescape(match.group(0))
            if stream_url.lower().endswith(".m3u"):
                m3u_text, m3u_status = _fetch_text(stream_url, referer=page_url, max_bytes=5_000_000)
                if m3u_text:
                    _, entries = parse_m3u_to_channel_dicts(m3u_text)
                    for e in entries:
                        if e.get("url") and _is_valid_http_url(e["url"]):
                            collected.append(
                                _build_channel_record(
                                    name=e.get("name") or page_title,
                                    url=e["url"],
                                    group=e.get("group") or "Bangladesh / Entertainment",
                                    source_url=JAGOBD_SCRAPE_SOURCE_LABEL,
                                    source_type="jagobd_scrape",
                                    referer=page_url,
                                )
                            )
                else:
                    errors.append(f"m3u:{m3u_status}")
            else:
                collected.append(
                    _build_channel_record(
                        name=page_title,
                        url=stream_url,
                        group="Bangladesh / Entertainment",
                        source_url=JAGOBD_SCRAPE_SOURCE_LABEL,
                        source_type="jagobd_scrape",
                        referer=page_url,
                    )
                )

        # 2. Relative stream URLs inside JS configs
        for match in RELATIVE_STREAM_PATTERN.finditer(body):
            full_url = urllib.parse.urljoin(page_url, html.unescape(match.group(1)))
            if _is_valid_http_url(full_url):
                collected.append(
                    _build_channel_record(
                        name=page_title,
                        url=full_url,
                        group="Bangladesh / Entertainment",
                        source_url=JAGOBD_SCRAPE_SOURCE_LABEL,
                        source_type="jagobd_scrape",
                        referer=page_url,
                    )
                )

        # 3. JSON / Next.js / Nuxt embedded payloads
        for script_match in re.finditer(
            r"""<script[^>]+type=["']application/(?:json|ld\+json)["'][^>]*>(.*?)</script>""",
            body,
            re.IGNORECASE | re.DOTALL,
        ):
            raw_json = script_match.group(1).strip()
            if not raw_json:
                continue
            try:
                parsed_json = json.loads(raw_json)
                json_streams: List[Tuple[str, str, str]] = []
                _extract_json_streams(parsed_json, page_url, json_streams)
                for title, stream_url, group in json_streams:
                    collected.append(
                        _build_channel_record(
                            name=title or page_title,
                            url=stream_url,
                            group=group,
                            source_url=JAGOBD_SCRAPE_SOURCE_LABEL,
                            source_type="jagobd_scrape",
                            referer=page_url,
                        )
                    )
            except Exception:
                continue

        # 4. Collect same-domain channel sub-pages (capped for speed)
        base_host = urllib.parse.urlparse(page_url).netloc.lower()
        for href, anchor_text in ANCHOR_PATTERN.findall(body):
            full_href = urllib.parse.urljoin(page_url, html.unescape(href.strip()))
            parsed = urllib.parse.urlparse(full_href)
            if parsed.netloc.lower() == base_host and full_href not in visited_pages:
                if any(k in parsed.path.lower() for k in ("tv", "live", "channel", "watch", "stream")):
                    sub_pages.append((full_href, anchor_text))
            if len(sub_pages) >= 25:
                break

    # Shallow scan of discovered channel pages
    for sub_url, anchor_text in sub_pages[:25]:
        if sub_url in visited_pages:
            continue
        visited_pages.add(sub_url)
        body, status = _fetch_text(sub_url, referer=targets[0], max_bytes=2_000_000)
        if body is None:
            errors.append(f"{sub_url}:{status}")
            continue
        for match in STREAM_URL_PATTERN.finditer(body):
            stream_url = html.unescape(match.group(0))
            collected.append(
                _build_channel_record(
                    name=anchor_text or "JagoBD Live",
                    url=stream_url,
                    group="Bangladesh / Entertainment",
                    source_url=JAGOBD_SCRAPE_SOURCE_LABEL,
                    source_type="jagobd_scrape",
                    referer=sub_url,
                )
            )

    deduped = _dedupe_channels(collected)
    if deduped:
        log(f"JagoBD scrape -> {len(deduped)} channel(s).")
        return True, deduped, "jagobd_scrape_ok"

    err_summary = ",".join(errors[:3]) if errors else "no_streams_found"
    log(f"JagoBD scrape returned 0 channels ({err_summary}).")
    return False, [], f"jagobd_scrape_empty:{err_summary}"


def _dedupe_channels(items: Iterable[Dict[str, str]]) -> List[Dict[str, str]]:
    seen: Set[Tuple[str, str]] = set()
    result: List[Dict[str, str]] = []
    for item in items:
        url = (item.get("url") or "").strip()
        if not url:
            continue
        key = (url, (item.get("referer") or "").strip())
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


def collect_jagobd_channels() -> Tuple[bool, List[Dict[str, str]], str]:
    ok, items, reason = load_jagobd_playlist()
    if ok and items:
        return True, _dedupe_channels(items), reason

    scrape_ok, scraped_items, scrape_reason = scrape_jagobd_pages()
    if scrape_ok and scraped_items:
        return True, scraped_items, f"{reason}->{scrape_reason}"

    return False, [], f"{reason}|{scrape_reason}"


def main() -> int:
    os.makedirs("playlists", exist_ok=True)
    ok, items, reason = collect_jagobd_channels()
    print(f"[JAGOBD] {len(items)} ({reason})")
    output_path = "playlists/jagobd.m3u"
    if not ok or not items:
        log(f"Keeping existing {output_path}; no new JagoBD channels ({reason}).")
        return 0
    try:
        save_channels(output_path, items)
    except Exception as exc:
        log(f"Failed saving {output_path}: {type(exc).__name__}: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
