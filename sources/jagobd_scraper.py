# ENGINE: {"output": "playlists/jagobd.m3u", "priority": 30, "timeout": 5, "data": ["data/jagobd_channels.json"]}
"""Standalone JagoBD scraper test -> playlists/jagobd.m3u"""
from __future__ import annotations

import ast
import base64
import datetime
import html
import json
import os
import re
import time
import warnings
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, List, Optional, Tuple
from urllib.parse import urljoin, urlparse

import requests
import urllib3
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

warnings.filterwarnings("ignore")
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE = "https://www.jagobd.com"
JAGOBD_SOURCE_LABEL = "jagobd_scraper"

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0.0.0 Safari/537.36"
)

DEFAULT_CATEGORIES = [
    f"{BASE}/category/bangla-channel",
]

SKIP_URL_KEYWORDS = [
    "radio.php", "/radio", "radio-", "-radio",
    "newspaper", "news-paper", "epaper", "e-paper",
    "prothom-alo", "jugantor", "shamokal", "inqilab",
    "janakantha", "manobjomin", "jaijaidin", "kalerkantho",
    "bdnews24", "daily", "dainik", "somoy-sangbad",
    "newyork-somoy", "asianpost", "dhaka18",
]

EXCLUDED_HREFS = [
    "contact-us", "faq", "privacy-policy", "terms.html",
    "technical-help", "facebook.com", "twitter.com",
    "youtube.com", "instagram.com", "play.google.com",
    "apps.apple.com", "mailto:", "javascript:",
    "/category/", "/tag/", "/page/", "/author/",
    "/wp-", "feed", "sitemap",
]

WORKERS = 6
TIMEOUT = 25
RETRY_COUNT = 3
OUTPUT_M3U = "playlists/jagobd.m3u"
OUTPUT_JSON = "data/jagobd_channels.json"


def log(msg: str) -> None:
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {msg}")


def normalize_category_label(label: str) -> str:
    cleaned = re.sub(r"\s+", " ", (label or "").strip())
    return cleaned or "Bangladesh / Entertainment"


def clean_channel_name(name: str) -> str:
    """Remove trailing Live / Live TV suffixes, including glued variants like Ananda TVLive TV."""
    cleaned = html.unescape((name or "").strip())
    cleaned = re.sub(r"\s+", " ", cleaned)

    # Repeatedly strip trailing live suffixes (with or without space/separator)
    patterns = [
        r"(?:[\s\-–—|:]+)?(?:watch\s+live|online\s+tv|live\s*tv|tv\s*live)\s*$",
        r"(?:[\s\-–—|:]+)?live\s*$",
        r"(?:tv)(?:live(?:\s*tv)?)\s*$",
    ]
    while True:
        prev = cleaned
        for pat in patterns:
            cleaned = re.sub(pat, lambda m: "TV" if m.group(0).lower().startswith("tvlive") else "", cleaned, flags=re.IGNORECASE).strip(" -–—|:")
            cleaned = re.sub(r"\s+", " ", cleaned).strip()
        if cleaned == prev:
            break

    # Fix cases like "Ananda TVLive TV" -> "Ananda TV"
    cleaned = re.sub(r"\b(TV)(?:live(?:\s*tv)?)\b", r"\1", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned or "JagoBD Channel"


def parse_m3u_to_channel_dicts(m3u_text: str) -> Tuple[Dict[str, str], List[Dict[str, str]]]:
    header: Dict[str, str] = {}
    entries: List[Dict[str, str]] = []
    current_name = ""
    current_group = "Bangladesh / Entertainment"
    current_logo = ""

    for raw_line in (m3u_text or "").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#EXTM3U"):
            continue
        if line.startswith("#EXTINF:"):
            group_m = re.search(r'group-title="([^"]*)"', line)
            logo_m = re.search(r'tvg-logo="([^"]*)"', line)
            current_group = group_m.group(1).strip() if group_m else "Bangladesh / Entertainment"
            current_logo = logo_m.group(1).strip() if logo_m else ""
            raw_name = line.split(",", 1)[1].strip() if "," in line else "JagoBD Channel"
            current_name = clean_channel_name(raw_name)
        elif not line.startswith("#"):
            entries.append({
                "name": current_name or "JagoBD Channel",
                "group": current_group,
                "logo": current_logo,
                "url": line,
            })
            current_name = ""
            current_group = "Bangladesh / Entertainment"
            current_logo = ""
    return header, entries


def _escape_m3u_attr(value: str) -> str:
    return (value or "").replace('"', "").replace("\n", " ").replace("\r", " ").strip()


def save_channels_m3u(output_path: str, items: List[Dict[str, str]]) -> None:
    out_dir = os.path.dirname(output_path) or "."
    os.makedirs(out_dir, exist_ok=True)
    lines: List[str] = ["#EXTM3U"]
    for item in items:
        name = _escape_m3u_attr(clean_channel_name(item.get("name") or "JagoBD Channel"))
        group = _escape_m3u_attr(item.get("group") or "Bangladesh / Entertainment")
        logo = _escape_m3u_attr(item.get("logo") or "")
        url = (item.get("url") or "").strip()
        if not url:
            continue
        extinf = f'#EXTINF:-1 tvg-name="{name}" tvg-logo="{logo}" group-title="{group}",{name}'
        lines.append(extinf)
        lines.append(url)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def get_categories() -> List[str]:
    raw = (os.getenv("JAGOBD_CATEGORIES") or "").strip()
    if not raw:
        return list(DEFAULT_CATEGORIES)
    cats: List[str] = []
    for part in raw.split(","):
        u = part.strip()
        if not u:
            continue
        if not u.startswith("http"):
            u = f"{BASE}/{u.lstrip('/')}"
        cats.append(u)
    return cats or list(DEFAULT_CATEGORIES)


def clean_stream_url(raw_url: str) -> str:
    """Remove pipe header suffixes; keep query auth tokens."""
    url = html.unescape((raw_url or "").strip()).replace("\\/", "/")
    if "|" in url:
        url = url.split("|", 1)[0].strip()
    return url.strip()


def _is_valid_http_url(url: str) -> bool:
    parsed = urlparse((url or "").strip())
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def make_session(warm_base: bool = True) -> requests.Session:
    s = requests.Session()
    retry = Retry(
        total=RETRY_COUNT,
        backoff_factor=1.5,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET", "POST"],
    )
    adapter = HTTPAdapter(max_retries=retry, pool_connections=WORKERS, pool_maxsize=WORKERS)
    s.mount("http://", adapter)
    s.mount("https://", adapter)
    s.headers.update({
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Connection": "keep-alive",
    })
    if warm_base:
        try:
            s.get(BASE, timeout=TIMEOUT, verify=False)
        except Exception:
            pass
    return s


def fetch(session: requests.Session, url: str, referer: Optional[str] = None) -> str:
    headers = {}
    if referer:
        headers["Referer"] = referer
    resp = session.get(url, headers=headers, timeout=TIMEOUT, verify=False, allow_redirects=True)
    resp.raise_for_status()
    return resp.text


def is_skip_url(url: str) -> bool:
    lower = (url or "").lower()
    return any(kw in lower for kw in SKIP_URL_KEYWORDS)


def is_excluded_href(href: str) -> bool:
    lower = (href or "").lower()
    return any(ex in lower for ex in EXCLUDED_HREFS)


def is_valid_channel_url(href: str) -> bool:
    if not href or not href.startswith("http"):
        return False
    if "jagobd.com/" not in href:
        return False
    if href.rstrip("/") == BASE:
        return False
    if is_excluded_href(href) or is_skip_url(href):
        return False
    return True


def get_channels_from_category(session: requests.Session, cat_url: str) -> Tuple[Dict[str, Tuple[str, str]], bool]:
    channels: Dict[str, Tuple[str, str]] = {}
    ok = False
    try:
        html_text = fetch(session, cat_url, referer=BASE + "/")
        ok = True
        soup = BeautifulSoup(html_text, "html.parser")

        for aside in soup.select("aside.widget_ccr_channel_list"):
            for li in aside.select("ul > li"):
                a_tags = li.select("a[href]")
                if not a_tags:
                    continue
                href = html.unescape(a_tags[-1].get("href", "")).strip()
                if not is_valid_channel_url(href):
                    continue
                name = clean_channel_name(a_tags[-1].get("title") or a_tags[-1].get_text(strip=True) or "")
                img = li.select_one("img")
                logo = ""
                if img:
                    logo = html.unescape((img.get("src") or img.get("data-src") or "")).strip()
                    if not name:
                        name = clean_channel_name(img.get("alt") or "")
                    if logo and not logo.startswith("http"):
                        logo = BASE + "/" + logo.lstrip("/")
                if name and href not in channels:
                    channels[href] = (name, logo)

        if not channels:
            for a in soup.find_all("a", href=True):
                href = html.unescape(a["href"]).strip()
                if not is_valid_channel_url(href) or href in channels:
                    continue
                title = clean_channel_name(a.get("title") or a.get_text(strip=True) or "")
                img = a.find("img")
                logo = ""
                if img:
                    if not title:
                        title = clean_channel_name(img.get("alt") or "")
                    logo = html.unescape((img.get("src") or img.get("data-src") or "")).strip()
                    if logo and not logo.startswith("http"):
                        logo = BASE + "/" + logo.lstrip("/")
                if title:
                    channels[href] = (title, logo)
    except Exception as exc:
        log(f"JagoBD category fetch error ({cat_url}): {exc}")
    return channels, ok


def collect_all_channels(session: requests.Session) -> List[Dict]:
    merged: Dict[str, Dict] = {}
    categories = get_categories()
    any_category_ok = False

    for cat_url in categories:
        cat_name = cat_url.rstrip("/").split("/")[-1]
        ch, ok = get_channels_from_category(session, cat_url)
        if ok:
            any_category_ok = True
        for url, (name, logo) in ch.items():
            clean_name = clean_channel_name(name)
            if url not in merged:
                merged[url] = {"name": clean_name, "logo": logo, "categories": [cat_name]}
            else:
                if cat_name not in merged[url]["categories"]:
                    merged[url]["categories"].append(cat_name)
                if len(clean_name) > len(merged[url]["name"]):
                    merged[url]["name"] = clean_name
                if logo and not merged[url]["logo"]:
                    merged[url]["logo"] = logo

    if not any_category_ok:
        log("JagoBD all configured categories failed; skipping page extraction.")
        return []

    result = [
        {"name": v["name"], "page_url": k, "logo": v["logo"], "categories": v["categories"]}
        for k, v in merged.items()
        if not is_skip_url(k)
    ]
    result.sort(key=lambda x: x["name"].lower())
    return result


def split_on_plus(expr: str) -> List[str]:
    segments: List[str] = []
    depth = 0
    in_sq = False
    in_dq = False
    cur: List[str] = []
    i = 0
    while i < len(expr):
        c = expr[i]
        if c == "'" and not in_dq:
            in_sq = not in_sq
        elif c == '"' and not in_sq:
            in_dq = not in_dq
        elif not in_sq and not in_dq:
            if c in "([{":
                depth += 1
            elif c in ")]}":
                depth -= 1
            elif c == "+" and depth == 0:
                segments.append("".join(cur).strip())
                cur = []
                i += 1
                continue
        cur.append(c)
        i += 1
    if cur:
        segments.append("".join(cur).strip())
    return segments


def resolve_js_url(func_name: str, html_text: str, _depth: int = 0) -> str:
    if _depth > 5:
        return ""
    body = ""
    pats = [
        rf"function\s+{re.escape(func_name)}\s*\(\s*\)\s*\{{\s*[^{{}}]*?return\s*\(([\s\S]*?)\)\s*;",
        rf"function\s+{re.escape(func_name)}\s*\(\s*\)\s*\{{\s*[^{{}}]*?return\s+([\s\S]*?)\s*;",
        rf"(?:var|let|const)\s+{re.escape(func_name)}\s*=\s*function\s*\(\s*\)\s*\{{\s*[^{{}}]*?return\s*\(([\s\S]*?)\)\s*;",
        rf"(?:var|let|const)\s+{re.escape(func_name)}\s*=\s*function\s*\(\s*\)\s*\{{\s*[^{{}}]*?return\s+([\s\S]*?)\s*;",
        rf"(?:var|let|const)\s+{re.escape(func_name)}\s*=\s*\(\s*\)\s*=>\s*\(([\s\S]*?)\)\s*;",
        rf"(?:var|let|const)\s+{re.escape(func_name)}\s*=\s*\(\s*\)\s*=>\s*([\s\S]*?)\s*;",
    ]
    for pat in pats:
        m = re.search(pat, html_text, re.DOTALL)
        if m:
            body = m.group(1).strip()
            break
    if not body:
        return ""
    body = body.strip().rstrip(";").strip()
    if body.startswith("(") and body.endswith(")"):
        body = body[1:-1].strip()

    parts: List[str] = []
    for seg in split_on_plus(body):
        seg = seg.strip()
        if not seg:
            continue
        m = re.match(r"""^(\[[\s\S]*?\])\.join\(['"]?['"]?\)""", seg)
        if m:
            try:
                arr = ast.literal_eval(m.group(1))
                parts.append("".join(str(x) for x in arr))
                continue
            except Exception:
                pass
        m = re.match(r"""^([a-zA-Z_$][\w$]*)\.join\(['"]?['"]?\)""", seg)
        if m:
            vn = m.group(1)
            vm = re.search(
                rf"(?:var|let|const)\s+{re.escape(vn)}\s*=\s*(\[[\s\S]*?\])\s*;",
                html_text,
                re.DOTALL,
            )
            if vm:
                try:
                    arr = ast.literal_eval(vm.group(1))
                    parts.append("".join(str(x) for x in arr))
                    continue
                except Exception:
                    pass
        m = re.match(
            r"""^document\.getElementById\(\s*['"]?([a-zA-Z0-9_\-]+)['"]?\s*\)\.innerHTML""",
            seg,
        )
        if m:
            eid = m.group(1)
            em = re.search(
                rf"""<(?:span|div|p|b|i|strong|a)[^>]*\bid\s*=\s*['"]?{re.escape(eid)}['"]?[^>]*>([\s\S]*?)<\/""",
                html_text,
                re.IGNORECASE,
            )
            if em:
                parts.append(em.group(1).strip())
                continue
        m = re.match(r"""^['"]([^'"]*)['"]$""", seg)
        if m:
            parts.append(m.group(1))
            continue
        m = re.match(r"^([a-zA-Z_$][\w$]*)\s*\(\s*\)$", seg)
        if m:
            nested = resolve_js_url(m.group(1), html_text, _depth + 1)
            if nested:
                parts.append(nested)
                continue
        m = re.match(r"^([a-zA-Z_$][\w$]*)$", seg)
        if m:
            vn = m.group(1)
            vm = re.search(
                rf"""(?:var|let|const)\s+{re.escape(vn)}\s*=\s*['"]([^'"]+)['"]""",
                html_text,
            )
            if vm:
                parts.append(vm.group(1))
                continue
            vm = re.search(
                rf"(?:var|let|const)\s+{re.escape(vn)}\s*=\s*(\[[\s\S]*?\])\s*;",
                html_text,
                re.DOTALL,
            )
            if vm:
                try:
                    arr = ast.literal_eval(vm.group(1))
                    parts.append("".join(str(x) for x in arr))
                    continue
                except Exception:
                    pass
    return "".join(parts).replace("\\/", "/")


def _unpack_js(p: str, a: int, c: int, k: List[str]) -> str:
    def _base(num: int, radix: int) -> str:
        chars = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if num == 0:
            return "0"
        out = []
        while num:
            out.append(chars[num % radix])
            num //= radix
        return "".join(reversed(out))

    mapping: Dict[str, str] = {}
    for i in range(c - 1, -1, -1):
        token = k[i] if i < len(k) and k[i] else _base(i, a)
        mapping[_base(i, a)] = token

    return re.sub(r"\b\w+\b", lambda m: mapping.get(m.group(0), m.group(0)), p)


def _try_unpack_eval(text: str) -> str:
    m = re.search(
        r"eval\(function\(p,a,c,k,e,[dr]\)\{[\s\S]*?\}\(\s*'([\s\S]*?)',\s*(\d+),\s*(\d+),\s*'([\s\S]*?)'\.split\('\|'\)",
        text,
    )
    if not m:
        return ""
    p, a_s, c_s, k_s = m.group(1), m.group(2), m.group(3), m.group(4)
    p = p.replace("\\'", "'").replace('\\"', '"').replace("\\\\", "\\")
    try:
        return _unpack_js(p, int(a_s), int(c_s), k_s.split("|"))
    except Exception:
        return ""


def _decode_base64_streams(text: str) -> List[str]:
    found: List[str] = []
    for b64 in re.findall(r"atob\(\s*['\"]([A-Za-z0-9+/=]{16,})['\"]\s*\)", text):
        try:
            decoded = base64.b64decode(b64 + "==").decode("utf-8", errors="ignore")
            for u in re.findall(r"https?://[^\s\"'<>\\\]]+", decoded):
                found.append(clean_stream_url(u))
        except Exception:
            continue
    return found


def find_m3u8_direct(html_text: str) -> Optional[str]:
    text = html.unescape(html_text or "").replace("\\/", "/")
    m = re.search(
        r"""(https?://[^\s"'<>\[\]\\]+\.m3u8(?:[^\s"'<>\[\]\\]*)?)""",
        text,
        re.IGNORECASE,
    )
    return clean_stream_url(m.group(1)) if m else None


def find_embed_url(html_text: str) -> Optional[str]:
    text = html.unescape(html_text or "")
    pats = [
        r"""<iframe[^>]+src\s*=\s*["']?\s*(https?://[^"'>\s]*embed\.php[^"'>\s]*)""",
        r"""<iframe[^>]+src\s*=\s*["']?\s*(//[^"'>\s]*embed\.php[^"'>\s]*)""",
        r"""<iframe[^>]+src\s*=\s*["']?\s*(/[^"'>\s]*embed\.php[^"'>\s]*)""",
        r"""<iframe[^>]+src\s*=\s*["']\s*(https?://[^"'>\s]+)["']""",
        r"""<iframe[^>]+src\s*=\s*(https?://[^"'>\s]+)""",
    ]
    for pat in pats:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            src = html.unescape(m.group(1)).strip()
            if "radio.php" in src.lower():
                continue
            if src.startswith("//"):
                src = "https:" + src
            elif src.startswith("/"):
                src = BASE + src
            return src
    return None


def extract_script_srcs(html_text: str, base_url: str) -> List[str]:
    srcs: List[str] = []
    for m in re.findall(r"""<script[^>]+src\s*=\s*["']([^"']+)["']""", html_text or "", re.I):
        full = urljoin(base_url, html.unescape(m).strip())
        if _is_valid_http_url(full) and full not in srcs:
            srcs.append(full)
    return srcs


def _extract_embed_token_config(embed_html: str) -> Optional[Dict]:
    for m in re.finditer(r"\{[^{}]*\"t\"\s*:\s*\"[^\"]+\"[^{}]*\}", embed_html or ""):
        raw = m.group(0)
        try:
            cfg = json.loads(raw)
            if isinstance(cfg, dict) and cfg.get("t"):
                return cfg
        except Exception:
            continue
    return None


def _extract_api_paths_from_js(js_text: str, api_base: str) -> List[str]:
    paths: List[str] = []
    base_clean = (api_base or "/api/").strip()
    if not base_clean.startswith("/"):
        base_clean = "/" + base_clean
    if not base_clean.endswith("/"):
        base_clean += "/"

    for m in re.findall(r"""(?:api|endpoint|url|path)[^"'`\n]{0,40}["'`]((?:/api)?/[A-Za-z0-9_./-]{2,60})["'`]""", js_text or "", re.I):
        p = m.strip()
        if p.startswith("//"):
            continue
        if not p.startswith("/api/"):
            p = urljoin(base_clean, p.lstrip("/"))
        if p not in paths:
            paths.append(p)

    for fallback in [
        f"{base_clean}stream",
        f"{base_clean}play",
        f"{base_clean}init",
        f"{base_clean}source",
        f"{base_clean}manifest",
        f"{base_clean}token",
        f"{base_clean}heartbeat",
    ]:
        if fallback not in paths:
            paths.append(fallback)
    return paths[:12]


def _extract_stream_from_payload(payload_text: str) -> Optional[str]:
    direct = find_m3u8_direct(payload_text)
    if direct:
        return direct
    try:
        data = json.loads(payload_text)
    except Exception:
        data = None

    def _walk(obj) -> Optional[str]:
        if isinstance(obj, str):
            s = clean_stream_url(obj)
            if _is_valid_http_url(s) and (".m3u8" in s.lower() or "manifest" in s.lower() or "playlist" in s.lower()):
                return s
            return None
        if isinstance(obj, dict):
            for k in ("url", "stream", "stream_url", "src", "file", "hls", "manifest", "playlist", "source"):
                if k in obj:
                    found = _walk(obj[k])
                    if found:
                        return found
            for v in obj.values():
                found = _walk(v)
                if found:
                    return found
        if isinstance(obj, list):
            for item in obj:
                found = _walk(item)
                if found:
                    return found
        return None

    if data is not None:
        return _walk(data)
    return None


def _resolve_via_token_api(
    session: requests.Session,
    embed_url: str,
    embed_html: str,
    script_srcs: List[str],
) -> Tuple[Optional[str], str]:
    cfg = _extract_embed_token_config(embed_html)
    if not cfg:
        return None, "no_token_cfg"

    token = str(cfg.get("t") or "").strip()
    api_base = str(cfg.get("api") or "/api/").strip()
    parsed = urlparse(embed_url)
    origin = f"{parsed.scheme}://{parsed.netloc}"

    js_texts: List[str] = []
    for js_url in script_srcs[:4]:
        try:
            js_texts.append(fetch(session, js_url, referer=embed_url))
        except Exception:
            continue

    combined_js = "\n".join(js_texts)
    paths = _extract_api_paths_from_js(combined_js, api_base)

    headers = {
        "Referer": embed_url,
        "Origin": origin,
        "Accept": "application/json, text/plain, */*",
    }

    for path in paths:
        endpoint = urljoin(origin, path)
        try:
            sep = "&" if "?" in endpoint else "?"
            resp = session.get(f"{endpoint}{sep}t={token}", headers=headers, timeout=12, verify=False)
            if resp.ok and resp.text:
                found = _extract_stream_from_payload(resp.text)
                if found:
                    return found, f"api_get:{path}"
        except Exception:
            pass
        try:
            resp = session.post(endpoint, json={"t": token}, headers=headers, timeout=12, verify=False)
            if resp.ok and resp.text:
                found = _extract_stream_from_payload(resp.text)
                if found:
                    return found, f"api_post_json:{path}"
        except Exception:
            pass
        try:
            resp = session.post(endpoint, data={"t": token}, headers=headers, timeout=12, verify=False)
            if resp.ok and resp.text:
                found = _extract_stream_from_payload(resp.text)
                if found:
                    return found, f"api_post_form:{path}"
        except Exception:
            pass

    return None, "api_no_stream"


def resolve_embed_html(embed_html: str) -> Tuple[Optional[str], str]:
    unpacked = _try_unpack_eval(embed_html)
    combined = f"{embed_html}\n{unpacked}" if unpacked else embed_html

    direct = find_m3u8_direct(combined)
    if direct:
        return direct, "direct_in_embed" + ("_unpacked" if unpacked else "")

    for decoded_url in _decode_base64_streams(combined):
        if _is_valid_http_url(decoded_url):
            return decoded_url, "base64_atob"

    for m in re.findall(
        r"""data-(?:src|stream|hls|url|file|source|playlist)\s*=\s*["']([^"']+)["']""",
        combined,
        re.I,
    ):
        cand = clean_stream_url(m)
        if _is_valid_http_url(cand):
            return cand, "data_attr"

    for keyword in ["src", "file", "source", "url", "stream"]:
        m = re.search(rf"""{keyword}\s*:\s*([a-zA-Z_$][\w$]*)\s*\(\s*\)""", combined, re.IGNORECASE)
        if m:
            fn = m.group(1)
            resolved = clean_stream_url(resolve_js_url(fn, combined))
            if resolved.startswith("http"):
                return resolved, f"js_func:{fn}"

    m = re.search(
        r"""sources\s*:\s*\[\s*\{[^}]*?src\s*:\s*([a-zA-Z_$][\w$]*)\s*\(\s*\)""",
        combined,
        re.IGNORECASE | re.DOTALL,
    )
    if m:
        resolved = clean_stream_url(resolve_js_url(m.group(1), combined))
        if resolved.startswith("http"):
            return resolved, f"js_func_sources:{m.group(1)}"

    all_funcs = re.findall(r"""function\s+([a-zA-Z_$][\w$]*)\s*\(\s*\)\s*\{""", combined)
    for fn in all_funcs:
        try:
            resolved = clean_stream_url(resolve_js_url(fn, combined))
            if resolved.startswith("http") and len(resolved) > 15 and any(
                x in resolved.lower() for x in [".m3u8", "stream", "live", "hls", "manifest", "play"]
            ):
                return resolved, f"js_func_scan:{fn}"
        except Exception:
            continue

    m = re.search(r"""hls\.loadSource\s*\(\s*['"]([^'"]+)['"]""", combined, re.I)
    if m:
        return clean_stream_url(m.group(1)), "hls_load_source"

    for pat in [
        r"""['"](https?://[^'"]+\.m3u8[^'"]*)['"]""",
        r"""file\s*:\s*['"]([^'"]+\.m3u8[^'"]*)['"]""",
        r"""src\s*:\s*['"]([^'"]+\.m3u8[^'"]*)['"]""",
        r"""source\s*:\s*['"]([^'"]+\.m3u8[^'"]*)['"]""",
        r"""["'](?:url|file|src|hls|manifest|stream)["']\s*:\s*["'](https?://[^"']+(?:\.m3u8|m3u8|playlist)[^"']*)["']""",
    ]:
        m = re.search(pat, combined, re.I)
        if m and m.group(1).startswith("http"):
            return clean_stream_url(m.group(1)), "config_pattern"

    return None, "not_found"


def extract_stream(channel: Dict) -> Dict:
    session = make_session(warm_base=False)
    url = channel["page_url"]
    result = {
        **channel,
        "stream_url": None,
        "stream_type": None,
        "embed_url": None,
        "status": "no_stream",
        "method": None,
        "error": None,
        "iframe_count": 0,
        "embed_snippet": None,
        "embed_scripts": [],
        "inline_script_hints": [],
    }
    if is_skip_url(url):
        result["status"] = "skipped_radio_news"
        return result

    page_html = None
    for attempt in range(1, 4):
        try:
            page_html = fetch(session, url, referer=BASE + "/")
            break
        except Exception as exc:
            err = str(exc)
            if attempt < 3 and ("RemoteDisconnected" in err or "ConnectionReset" in err or "timeout" in err.lower()):
                time.sleep(attempt * 2)
                continue
            result["status"] = "error"
            result["error"] = err
            return result

    if page_html is None:
        result["status"] = "error"
        result["error"] = "page_fetch_failed_after_retries"
        return result

    result["iframe_count"] = len(re.findall(r"<iframe\b", page_html, re.IGNORECASE))

    direct = find_m3u8_direct(page_html)
    if direct:
        result.update(stream_url=direct, stream_type="m3u8", status="ok", method="direct_on_page")
        return result

    embed_url = find_embed_url(page_html)
    if not embed_url:
        return result
    result["embed_url"] = embed_url

    embed_html = None
    for attempt in range(1, 4):
        try:
            embed_html = fetch(session, embed_url, referer=url)
            break
        except Exception as exc:
            err = str(exc)
            if attempt < 3 and ("RemoteDisconnected" in err or "ConnectionReset" in err or "timeout" in err.lower()):
                time.sleep(attempt * 2)
                continue
            result["status"] = "embed_error"
            result["error"] = err
            return result

    if embed_html is None:
        result["status"] = "embed_error"
        result["error"] = "embed_fetch_failed_after_retries"
        return result

    result["embed_snippet"] = re.sub(r"\s+", " ", embed_html)[:300]
    script_srcs = extract_script_srcs(embed_html, embed_url)
    result["embed_scripts"] = script_srcs[:8]

    inline_blocks = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>", embed_html, re.I)
    result["inline_script_hints"] = [re.sub(r"\s+", " ", b).strip()[:200] for b in inline_blocks[:3] if b.strip()]

    stream_url, method = resolve_embed_html(embed_html)
    if stream_url:
        result.update(
            stream_url=stream_url,
            stream_type="m3u8" if ".m3u8" in stream_url.lower() else "stream",
            status="ok",
            method=method,
        )
        return result

    api_stream, api_method = _resolve_via_token_api(session, embed_url, embed_html, script_srcs)
    if api_stream:
        result.update(
            stream_url=api_stream,
            stream_type="m3u8" if ".m3u8" in api_stream.lower() else "stream",
            status="ok",
            method=api_method,
        )
        return result

    for js_url in script_srcs[:6]:
        try:
            js_text = fetch(session, js_url, referer=embed_url)
            stream_url, method = resolve_embed_html(js_text)
            if stream_url:
                result.update(
                    stream_url=stream_url,
                    stream_type="m3u8" if ".m3u8" in stream_url.lower() else "stream",
                    status="ok",
                    method=f"script:{method}",
                )
                return result
        except Exception:
            continue

    nested_url = find_embed_url(embed_html)
    if nested_url and nested_url != embed_url:
        try:
            nested_html = fetch(session, nested_url, referer=embed_url)
            stream_url, method = resolve_embed_html(nested_html)
            if stream_url:
                result.update(
                    stream_url=stream_url,
                    stream_type="m3u8" if ".m3u8" in stream_url.lower() else "stream",
                    status="ok",
                    method=f"nested:{method}",
                )
                return result
        except Exception:
            pass

    direct2 = find_m3u8_direct(embed_html)
    if direct2:
        result.update(stream_url=direct2, stream_type="m3u8", status="ok", method="last_resort")
        return result

    return result


def load_jagobd_playlist() -> Tuple[bool, List[Dict[str, str]], str]:
    feed_url = (os.getenv("JAGOBD_PLAYLIST_URL") or "").strip()
    if not feed_url:
        return False, [], "jagobd_not_configured"
    try:
        resp = requests.get(feed_url, headers={"User-Agent": USER_AGENT}, timeout=20, verify=False)
        resp.raise_for_status()
        _, entries = parse_m3u_to_channel_dicts(resp.text)
    except Exception as exc:
        log(f"JagoBD playlist load failed ({type(exc).__name__}).")
        return False, [], "jagobd_fetch_failed"

    items: List[Dict[str, str]] = []
    for e in entries:
        cleaned = clean_stream_url(e.get("url") or "")
        if not _is_valid_http_url(cleaned):
            continue
        name = clean_channel_name(e.get("name") or "")
        items.append({
            "name": name,
            "epg_name": name,
            "logo": (e.get("logo") or "").strip(),
            "group": normalize_category_label(e.get("group") or "Bangladesh / Entertainment"),
            "url": cleaned,
            "source_url": JAGOBD_SOURCE_LABEL,
            "source_type": "jagobd_official",
            "referer": BASE + "/",
            "user_agent": USER_AGENT,
        })
    return bool(items), items, "jagobd_ok" if items else "jagobd_empty"


def scrape_jagobd_channels() -> Tuple[bool, List[Dict[str, str]], str]:
    session = make_session(warm_base=True)
    channels = collect_all_channels(session)
    if not channels:
        return False, [], "jagobd_no_channels"

    results: List[Dict] = []
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(extract_stream, ch): ch for ch in channels}
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception:
                continue

    os.makedirs(os.path.dirname(OUTPUT_JSON) or ".", exist_ok=True)
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    items: List[Dict[str, str]] = []
    seen_urls = set()
    for r in results:
        if r.get("status") != "ok" or not r.get("stream_url"):
            continue
        cleaned = clean_stream_url(r["stream_url"])
        if not _is_valid_http_url(cleaned) or cleaned in seen_urls:
            continue
        seen_urls.add(cleaned)
        cats = ",".join(r.get("categories") or ["Bangladesh / Entertainment"])
        name = clean_channel_name(r.get("name") or "")
        items.append({
            "name": name,
            "epg_name": name,
            "logo": (r.get("logo") or "").strip(),
            "group": normalize_category_label(cats),
            "url": cleaned,
            "source_url": r.get("page_url") or BASE,
            "source_type": "jagobd_scraper",
            "referer": BASE + "/",
            "user_agent": USER_AGENT,
        })

    log(f"JagoBD scraper -> {len(items)} channel(s) from {len(channels)} page(s).")
    return bool(items), items, "jagobd_scrape_ok" if items else "jagobd_scrape_empty"


def collect_jagobd_channels() -> Tuple[bool, List[Dict[str, str]], str]:
    ok, items, reason = load_jagobd_playlist()
    if ok and items:
        return True, items, reason
    scrape_ok, scraped_items, scrape_reason = scrape_jagobd_channels()
    if scrape_ok and scraped_items:
        return True, scraped_items, f"{reason}->{scrape_reason}"
    return False, [], f"{reason}|{scrape_reason}"


def main() -> int:
    os.makedirs("playlists", exist_ok=True)
    ok, items, reason = collect_jagobd_channels()
    print(f"[JAGOBD] {len(items)} ({reason})")
    if not ok or not items:
        log(f"Keeping existing {OUTPUT_M3U}; no new JagoBD channels ({reason}).")
        return 0
    save_channels_m3u(OUTPUT_M3U, items)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
