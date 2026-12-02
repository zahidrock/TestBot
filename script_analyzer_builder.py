"""
Script-Only Harvester & Autonomous Scraper Builder
- Collects scraper scripts (.py, .js, .sh, .php, .ts) from GitHub, GitLab, and Codeberg
- Ignores `.m3u` / `.m3u8` playlist files completely (does not harvest links from others' playlists)
- Extracts scraping patterns: HTTP headers/User-Agents, JSON/API/web endpoints, and parsing hints
- Generates a standalone runnable Python collector script `synthesized_channel_scraper.py`
  and saves analysis details to `analyzed_scripts_report.json`
"""
import json
import os
import random
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ENABLE_GITHUB_API = os.getenv("ENABLE_GITHUB_API", "1").strip().lower() in ("1", "true", "yes")

OUT_REPORT_JSON = Path("analyzed_scripts_report.json")
OUT_SCRAPER_PY = Path("synthesized_channel_scraper.py")
SLOT_STATE_JSON = Path("search_slot_state.json")
TOTAL_SLOTS = 12

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

GH_HEADERS = {
    "User-Agent": UA,
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2026-03-10",
}
if GITHUB_TOKEN:
    GH_HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"

SCRIPT_QUERIES = [
    "iptv scraper python",
    "m3u8 scraper python",
    "iptv m3u python",
    "bdix iptv python",
    "bangla tv m3u8",
    "live tv scraper",
    "m3u playlist generator python",
    "ott stream python",
]

SCRIPT_FILENAMES = (
    "main.py",
    "scraper.py",
    "scrape.py",
    "iptv.py",
    "collector.py",
    "fetch.py",
    "update.py",
    "bot.py",
    "app.py",
    "tv.py",
    "m3u.py",
    "playlist.py",
    "run.py",
    "index.js",
    "scraper.js",
    "server.js",
    "app.js",
)

URL_RE = re.compile(
    r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~:/?#\[\]@!$&'()*+,;=-]*)?"
)

EXCLUDED_DOMAINS = (
    "github.com",
    "api.github.com",
    "raw.githubusercontent.com",
    "gitlab.com",
    "codeberg.org",
    "pypi.org",
    "npmjs.com",
    "stackoverflow.com",
    "youtube.com",
    "youtu.be",
    "t.me",
    "telegram.me",
    "discord.com",
    "discord.gg",
    "example.com",
    "localhost",
    "127.0.0.1",
    "w3.org",
    "schema.org",
)

PLAYLIST_LIKE_SUFFIXES = (".m3u", ".m3u8", ".pls", ".xspf")

def log(msg):
    print(msg, flush=True)


def get_current_slot_idx():
    if not SLOT_STATE_JSON.exists():
        return 0
    try:
        st = json.loads(SLOT_STATE_JSON.read_text(encoding="utf-8"))
        if "last_ran_slot" in st:
            return int(st["last_ran_slot"]) % TOTAL_SLOTS
        return int(st.get("next_slot", 0)) % TOTAL_SLOTS
    except Exception:
        return 0


def slot_slice(items, slot_idx, slots=TOTAL_SLOTS, min_keep=1):
    if not items:
        return []
    total = len(items)
    if total <= min_keep:
        return list(items)
    base_size, extra = divmod(total, slots)
    start = slot_idx * base_size + min(slot_idx, extra)
    end = start + base_size + (1 if slot_idx < extra else 0)
    sliced = items[start:end]
    if not sliced:
        sliced = [items[slot_idx % total]]
    return sliced


def http_get_text(url, headers=None, timeout=12, max_bytes=1_200_000, pause_tracker=None):
    if pause_tracker and time.time() < pause_tracker.get("until", 0.0):
        return ""
    try:
        time.sleep(random.uniform(0.4, 0.9))
        req = urllib.request.Request(url, headers=headers or {"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            if pause_tracker:
                pause_tracker["streak"] = 0
            return resp.read(max_bytes).decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as e:
        if pause_tracker and e.code in (403, 429):
            pause_tracker["streak"] = pause_tracker.get("streak", 0) + 1
            ra = int(e.headers.get("Retry-After", 0) or 0)
            cool = min(max(ra, 30) if ra > 0 else 45, 70)
            pause_tracker["until"] = time.time() + cool
            log(f"[Safe-Pause {e.code}] script analyzer -> {cool}s cool-down.")
        return ""
    except Exception:
        return ""


def is_script_source_endpoint(url):
    if not url or not url.startswith(("http://", "https://")):
        return False
    cleaned = url.strip().rstrip(".,;'\")]}>")
    low = cleaned.lower()
    path_only = low.split("?")[0]
    if path_only.endswith(PLAYLIST_LIKE_SUFFIXES):
        return False
    if any(dom in low for dom in EXCLUDED_DOMAINS):
        return False
    if any(path_only.endswith(ext) for ext in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".css", ".html", ".md", ".zip", ".exe", ".apk")):
        return False
    return True


def looks_like_scraper_script(code_txt):
    if not code_txt or len(code_txt.strip()) < 40:
        return False
    low = code_txt.lower()
    markers = (
        "def ", "function ", "requests", "urllib", "httpx", "aiohttp",
        "fetch(", "axios", "re.findall", "re.search", "beautifulsoup",
        "m3u8", "extinf", "extm3u", "json.loads"
    )
    return any(m in low for m in markers)


def fetch_github_script_from_repo(full_name, default_branch="main", gh_pause=None):
    if gh_pause and time.time() < gh_pause.get("until", 0.0):
        return None
    branches = []
    for b in (default_branch, "main", "master"):
        if b and b not in branches:
            branches.append(b)
    for br in branches:
        for fname in SCRIPT_FILENAMES[:8]:
            if fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                continue
            raw_url = f"https://raw.githubusercontent.com/{full_name}/{br}/{fname}"
            code_txt = http_get_text(raw_url, headers={"User-Agent": UA}, timeout=8)
            if looks_like_scraper_script(code_txt):
                return {
                    "repo": full_name,
                    "file": fname,
                    "url": raw_url,
                    "code": code_txt,
                }
    return None


def collect_scripts_from_github(slot_idx, gh_pause):
    if not ENABLE_GITHUB_API:
        log("[Zero-GH-API] GitHub API skipped in script_analyzer_builder to avoid GitHub API limits.")
        return []
    scripts = []
    seen_repos = set()

    active_queries = slot_slice(SCRIPT_QUERIES, slot_idx, slots=TOTAL_SLOTS, min_keep=1)
    log(f"[Script-Slot {slot_idx + 1}/{TOTAL_SLOTS}] GitHub script queries: {active_queries}")

    for q in active_queries:
        if time.time() < gh_pause.get("until", 0.0):
            break
        search_url = (
            f"https://api.github.com/search/repositories"
            f"?q={urllib.parse.quote(q)}&sort=updated&per_page=15&page=1"
        )
        raw = http_get_text(search_url, headers=GH_HEADERS, timeout=15, pause_tracker=gh_pause)
        if not raw:
            continue
        try:
            data = json.loads(raw)
        except Exception:
            continue

        for repo in data.get("items", [])[:4]:
            full_name = repo.get("full_name", "")
            branch = repo.get("default_branch", "main")
            if not full_name or full_name in seen_repos:
                continue
            seen_repos.add(full_name)
            found_s = fetch_github_script_from_repo(full_name, branch, gh_pause)
            if found_s:
                scripts.append(found_s)
        time.sleep(5.5)

    return scripts


def collect_scripts_from_discovered_repos(slot_idx, gh_pause):
    disc_path = Path("discovered_sources.json")
    if not disc_path.exists():
        return []
    scripts = []
    seen_repos = set()
    try:
        data = json.loads(disc_path.read_text(encoding="utf-8"))
        gh_bots = [
            b for b in data.get("bots", [])
            if b.get("platform", "github") == "github" and (b.get("repo") or "").strip()
        ]
        slot_bots = slot_slice(gh_bots, slot_idx, slots=TOTAL_SLOTS, min_keep=3)[:6]
        for b in slot_bots:
            if time.time() < gh_pause.get("until", 0.0):
                break
            repo_name = (b.get("repo") or "").strip()
            if not repo_name or repo_name in seen_repos:
                continue
            seen_repos.add(repo_name)
            found_s = fetch_github_script_from_repo(repo_name, b.get("branch") or "main", gh_pause)
            if found_s:
                scripts.append(found_s)
    except Exception:
        pass
    return scripts


def collect_scripts_from_gitlab_and_codeberg(slot_idx):
    scripts = []
    seen_ns = set()
    keywords = ["iptv", "m3u8", "bangla tv", "bdix", "live tv"]
    active_kw = slot_slice(keywords, slot_idx, slots=TOTAL_SLOTS, min_keep=1)

    for kw in active_kw:
        gl_url = f"https://gitlab.com/api/v4/projects?search={urllib.parse.quote(kw)}&order_by=last_activity_at&per_page=15&page=1"
        raw_gl = http_get_text(gl_url, timeout=12)
        if raw_gl:
            try:
                projects = json.loads(raw_gl)
                for p in projects[:5]:
                    ns = p.get("path_with_namespace", "")
                    if not ns or ns in seen_ns:
                        continue
                    seen_ns.add(ns)
                    branches = [b for b in (p.get("default_branch"), "main", "master") if b]
                    for br in dict.fromkeys(branches):
                        matched = False
                        for fname in SCRIPT_FILENAMES[:8]:
                            if fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                                continue
                            r_url = f"https://gitlab.com/{ns}/-/raw/{br}/{fname}"
                            txt = http_get_text(r_url, timeout=8)
                            if looks_like_scraper_script(txt):
                                scripts.append({"repo": f"gitlab:{ns}", "file": fname, "url": r_url, "code": txt})
                                matched = True
                                break
                        if matched:
                            break
            except Exception:
                pass
        time.sleep(2.0)

    cb_kw = slot_slice(["iptv", "m3u8", "tv", "bdix"], slot_idx, slots=TOTAL_SLOTS, min_keep=1)
    for kw in cb_kw:
        cb_url = f"https://codeberg.org/api/v1/repos/search?q={urllib.parse.quote(kw)}&sort=updated&limit=15"
        raw_cb = http_get_text(cb_url, timeout=12)
        if raw_cb:
            try:
                res = json.loads(raw_cb)
                for item in res.get("data", [])[:4]:
                    fn = item.get("full_name", "")
                    key = f"codeberg:{fn}"
                    if not fn or key in seen_ns:
                        continue
                    seen_ns.add(key)
                    branches = [b for b in (item.get("default_branch"), "main", "master") if b]
                    for br in dict.fromkeys(branches):
                        matched = False
                        for fname in SCRIPT_FILENAMES[:8]:
                            if fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                                continue
                            r_url = f"https://codeberg.org/{fn}/raw/branch/{br}/{fname}"
                            txt = http_get_text(r_url, timeout=8)
                            if looks_like_scraper_script(txt):
                                scripts.append({"repo": key, "file": fname, "url": r_url, "code": txt})
                                matched = True
                                break
                        if matched:
                            break
            except Exception:
                pass
        time.sleep(2.0)

    return scripts

def analyze_scripts(scripts):
    endpoint_counter = Counter()
    technique_counter = Counter()
    user_agents = set()
    analyzed_meta = []
    ua_pattern = re.compile(r"(?:User-Agent|user_agent)\s*[:=]\s*[\x27\"]([^\x27\"]{12,140})[\x27\"]")

    for s in scripts:
        code = s["code"]
        low_code = code.lower()

        techs = []
        if "re.findall" in code or "re.search" in code:
            techs.append("regex_extraction")
            technique_counter["regex_extraction"] += 1
        if "json.loads" in code or ".json()" in code:
            techs.append("json_api_parsing")
            technique_counter["json_api_parsing"] += 1
        if "beautifulsoup" in low_code or "html.parser" in low_code or "<a" in low_code or "<iframe" in low_code:
            techs.append("html_dom_parsing")
            technique_counter["html_dom_parsing"] += 1
        if "threadpoolexecutor" in low_code or "asyncio" in low_code:
            techs.append("concurrent_fetching")
            technique_counter["concurrent_fetching"] += 1

        for ua_match in ua_pattern.findall(code):
            user_agents.add(ua_match.strip())

        found_endpoints = []
        for match in URL_RE.findall(code):
            clean_u = match.strip().rstrip(".,;'\")]}>")
            if is_script_source_endpoint(clean_u):
                endpoint_counter[clean_u] += 1
                found_endpoints.append(clean_u)

        analyzed_meta.append({
            "repo": s["repo"],
            "file": s["file"],
            "source_url": s["url"],
            "techniques": techs,
            "extracted_endpoints_count": len(found_endpoints),
        })

    top_endpoints = [ep for ep, _cnt in endpoint_counter.most_common(60)]
    return analyzed_meta, top_endpoints, dict(technique_counter), sorted(user_agents)[:10]


def build_synthesized_scraper(top_endpoints, techniques, user_agents):
    default_ua = user_agents[0] if user_agents else UA
    lines = [
        '"""',
        "Autonomous Synthesized Channel Scraper",
        "Built automatically by inspecting external IPTV scraper scripts (ignoring others' .m3u/.m3u8 playlists)",
        "and combining discovered API/web scraping endpoints with structured stream/channel extraction.",
        '"""',
        "import json",
        "import re",
        "import ssl",
        "import time",
        "import urllib.parse",
        "import urllib.request",
        "from concurrent.futures import ThreadPoolExecutor, as_completed",
        "from pathlib import Path",
        "",
        'OUT_SYNTH_M3U = Path("synthesized_channels.m3u")',
        'OUT_SYNTH_JSON = Path("synthesized_channels.json")',
        "",
        "SSL_CTX = ssl.create_default_context()",
        "SSL_CTX.check_hostname = False",
        "SSL_CTX.verify_mode = ssl.CERT_NONE",
        "",
        f"DEFAULT_UA = {json.dumps(default_ua)}",
        "",
        "# Learned scraping endpoints (API / web pages / directories) from analyzed scripts",
        "LEARNED_SCRAPE_ENDPOINTS = [",
    ]
    for ep in top_endpoints:
        lines.append(f"    {json.dumps(ep)},")
    lines.append("]")
    lines.append("")
    lines.append(r'STREAM_URL_RE = re.compile(r"https?://[^\s\'\"<>`\\)]+?\.m3u8(?:\?[^\s\'\"<>`\\)]*)?", re.I)')
    lines.append("")
    lines.append("def log(msg):")
    lines.append("    print(msg, flush=True)")
    lines.append("")
    lines.append("def fetch_page(url, timeout=10, max_bytes=1_500_000):")
    lines.append("    try:")
    lines.append('        headers = {"User-Agent": DEFAULT_UA, "Accept": "*/*"}')
    lines.append("        req = urllib.request.Request(url, headers=headers)")
    lines.append("        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:")
    lines.append('            return resp.read(max_bytes).decode("utf-8", errors="ignore")')
    lines.append("    except Exception:")
    lines.append('        return ""')
    lines.append("")
    lines.append("def infer_channel_name(stream_url, fallback_idx):")
    lines.append("    try:")
    lines.append('        path_parts = [p for p in urllib.parse.urlparse(stream_url).path.split("/") if p]')
    lines.append("        for part in reversed(path_parts):")
    lines.append("            low = part.lower()")
    lines.append('            if low in ("index.m3u8", "playlist.m3u8", "master.m3u8", "live.m3u8", "hls", "live", "stream"):')
    lines.append("                continue")
    lines.append(r'            cleaned = re.sub(r"\.m3u8?$", "", part, flags=re.I)')
    lines.append('            cleaned = re.sub(r"[-_]+", " ", cleaned).strip()')
    lines.append("            if len(cleaned) >= 2:")
    lines.append("                return cleaned.title()")
    lines.append("    except Exception:")
    lines.append("        pass")
    lines.append('    return f"Channel {fallback_idx}"')
    lines.append("")
    lines.append("def extract_channels_from_endpoint(ep_url):")
    lines.append("    results = []")
    lines.append("    body = fetch_page(ep_url)")
    lines.append("    if not body:")
    lines.append("        return results")
    lines.append("")
    lines.append("    stripped = body.strip()")
    lines.append('    if stripped.startswith(("{", "[")):')
    lines.append("        try:")
    lines.append("            parsed = json.loads(stripped)")
    lines.append("            blob = json.dumps(parsed)")
    lines.append("            for idx, m_url in enumerate(dict.fromkeys(STREAM_URL_RE.findall(blob)), 1):")
    lines.append('                results.append({"name": infer_channel_name(m_url, idx), "url": m_url.strip(), "source_endpoint": ep_url})')
    lines.append("            if results:")
    lines.append("                return results")
    lines.append("        except Exception:")
    lines.append("            pass")
    lines.append("")
    lines.append(r'    for idx, (ext_line, s_url) in enumerate(re.findall(r"(#EXTINF[^\n]+)\n(https?://[^\s\n]+)", body, re.I), 1):')
    lines.append('        ch_title = ext_line.rsplit(",", 1)[-1].strip() if "," in ext_line else infer_channel_name(s_url, idx)')
    lines.append('        results.append({"name": ch_title or infer_channel_name(s_url, idx), "url": s_url.strip(), "source_endpoint": ep_url})')
    lines.append("")
    lines.append('    seen_urls = {r["url"] for r in results}')
    lines.append("    for idx, m_url in enumerate(dict.fromkeys(STREAM_URL_RE.findall(body)), len(results) + 1):")
    lines.append("        clean_u = m_url.strip()")
    lines.append("        if clean_u not in seen_urls:")
    lines.append("            seen_urls.add(clean_u)")
    lines.append('            results.append({"name": infer_channel_name(clean_u, idx), "url": clean_u, "source_endpoint": ep_url})')
    lines.append("")
    lines.append("    return results")
    lines.append("")
    lines.append("def main():")
    lines.append('    log(f"[SynthScraper] {len(LEARNED_SCRAPE_ENDPOINTS)} ti learned endpoint theke channel collect hocche...")')
    lines.append("    collected = []")
    lines.append("    seen_u = set()")
    lines.append("")
    lines.append("    with ThreadPoolExecutor(max_workers=24) as pool:")
    lines.append("        futures = {pool.submit(extract_channels_from_endpoint, ep): ep for ep in LEARNED_SCRAPE_ENDPOINTS}")
    lines.append("        for fut in as_completed(futures):")
    lines.append("            for item in fut.result():")
    lines.append('                u = item["url"]')
    lines.append("                if u not in seen_u:")
    lines.append("                    seen_u.add(u)")
    lines.append("                    collected.append(item)")
    lines.append("")
    lines.append('    OUT_SYNTH_JSON.write_text(json.dumps({"updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()), "total": len(collected), "channels": collected}, indent=2), encoding="utf-8")')
    lines.append('    m3u_lines = ["#EXTM3U"]')
    lines.append("    for ch in collected:")
    lines.append('        safe_name = ch["name"].replace("\\n", " ").replace(",", " ").strip()')
    lines.append('        m3u_lines.append(f\'#EXTINF:-1 tvg-name="{safe_name}" group-title="Synthesized",{safe_name}\')')
    lines.append('        m3u_lines.append(ch["url"])')
    lines.append('    OUT_SYNTH_M3U.write_text("\\n".join(m3u_lines) + "\\n", encoding="utf-8")')
    lines.append('    log(f"[SynthScraper] Mot {len(collected)} ti channel {OUT_SYNTH_M3U} e save hoyeche.")')
    lines.append("")
    lines.append('if __name__ == "__main__":')
    lines.append("    main()")
    lines.append("")

    synth_code = "\n".join(lines)
    compile(synth_code, "synthesized_channel_scraper.py", "exec")
    OUT_SCRAPER_PY.write_text(synth_code, encoding="utf-8")
    return synth_code


def load_previous_learnings():
    prev_endpoints = []
    prev_techniques = {}
    prev_scripts = []
    if OUT_REPORT_JSON.exists():
        try:
            old_rep = json.loads(OUT_REPORT_JSON.read_text(encoding="utf-8"))
            prev_endpoints = [ep for ep in old_rep.get("learned_endpoints", []) if is_script_source_endpoint(ep)]
            prev_techniques = old_rep.get("learned_techniques") or {}
            prev_scripts = old_rep.get("scripts") or []
        except Exception:
            pass
    return prev_endpoints, prev_techniques, prev_scripts


def main():
    slot_idx = get_current_slot_idx()
    gh_pause = {"until": 0.0, "streak": 0}
    log(f"[ScriptBuilder Slot {slot_idx + 1}/{TOTAL_SLOTS}] GitHub, GitLab, Codeberg o discovered repo theke scraper script collect kora hocche (playlist files bad)...")

    gh_scripts = collect_scripts_from_github(slot_idx, gh_pause)
    alt_scripts = collect_scripts_from_gitlab_and_codeberg(slot_idx)
    disc_scripts = collect_scripts_from_discovered_repos(slot_idx, gh_pause)

    seen_urls = set()
    all_scripts = []
    for sc in gh_scripts + alt_scripts + disc_scripts:
        if sc["url"] not in seen_urls:
            seen_urls.add(sc["url"])
            all_scripts.append(sc)

    analyzed_meta, fresh_endpoints, fresh_techniques, user_agents = analyze_scripts(all_scripts)
    prev_endpoints, prev_techniques, prev_scripts = load_previous_learnings()

    merged_endpoints = list(dict.fromkeys(fresh_endpoints + prev_endpoints))[:60]
    merged_techniques = Counter(prev_techniques)
    merged_techniques.update(fresh_techniques)

    final_scripts_meta = analyzed_meta if analyzed_meta else prev_scripts
    synth_code = build_synthesized_scraper(merged_endpoints, dict(merged_techniques), user_agents)

    report = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "slot": f"{slot_idx + 1}/{TOTAL_SLOTS}",
        "fresh_scripts_this_run": len(all_scripts),
        "total_scripts_analyzed": len(final_scripts_meta),
        "learned_techniques": dict(merged_techniques),
        "learned_endpoints_count": len(merged_endpoints),
        "learned_endpoints": merged_endpoints,
        "scripts": final_scripts_meta,
    }
    OUT_REPORT_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")

    Path("synthesized_channel_scraper_full.txt").write_text(synth_code, encoding="utf-8")
    log(
        f"[ScriptBuilder] Somponno! Fresh scripts: {len(all_scripts)} | "
        f"Total endpoints active: {len(merged_endpoints)} | "
        f"Generated: {OUT_SCRAPER_PY} & synthesized_channel_scraper_full.txt"
    )


if __name__ == "__main__":
    main()
