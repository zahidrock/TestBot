"""
Script-Only Harvester & Autonomous Scraper Builder (V2 — Smart Categorized & Verified)
- Collects scraper scripts (.py, .js, .sh, .php, .ts) from GitHub, GitLab, Codeberg, and discovered repos
- Ignores `.m3u` / `.m3u8` playlist files completely (does not harvest links from others' playlists)
- Extracts scraping patterns: HTTP headers/User-Agents, JSON/API/web endpoints, and parsing hints
- Generates a standalone runnable Python collector script `synthesized_channel_scraper.py` with:
  * Multi-format extraction (M3U8, JSON/API, XML/HTML/JS)
  * Smart Auto Categorization & Language/Region detection (no raw "Synthesized" dump)
  * Live HLS/stream segment verification
  * Concise endpoint error summary & reliability logging
- Saves analysis details to `analyzed_scripts_report.json`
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
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ENABLE_GITHUB_API = os.getenv("ENABLE_GITHUB_API", "1").strip().lower() in ("1", "true", "yes")

OUT_REPORT_JSON = Path("analyzed_scripts_report.json")
OUT_SCRAPER_PY = Path("synthesized_channel_scraper.py")
DISCOVERED_JSON = Path("discovered_sources.json")
SLOT_STATE_JSON = Path("script_builder_slot_state.json")
LEGACY_SLOT_STATE_JSON = Path("search_slot_state.json")
TOTAL_SLOTS = 6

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
    "xtream iptv python",
    "hls m3u8 parser python",
    "iptv checker python",
    "bangladesh live tv m3u8",
    "somoy tv jamuna tv ekattor tv m3u8",
    "channel 24 independent tv rtv deepto tv m3u8",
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
    "discover.py",
    "harvest.py",
    "index.js",
    "scraper.js",
    "server.js",
    "app.js",
)

URL_RE = re.compile(
    r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~:/?#\[\]@!$&\x27()*+,;=-]*)?"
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
    "epgshare.online",
    "xmltv",
)

NON_STREAM_ENDPOINT_RE = re.compile(
    r"(?:/epg(?:/|$|[-_])|/xmltv(?:/|$|[-_])|/guides?\.json|/channels?\.json|\.xml(?:\.gz)?(?:\?|$)|/docs?/|/wiki/|/privacy|/terms)",
    re.I,
)

PLAYLIST_LIKE_SUFFIXES = (".m3u", ".m3u8", ".pls", ".xspf")


def log(msg):
    print(msg, flush=True)


def get_current_slot_idx():
    target_path = SLOT_STATE_JSON if SLOT_STATE_JSON.exists() else (LEGACY_SLOT_STATE_JSON if LEGACY_SLOT_STATE_JSON.exists() else None)
    if not target_path:
        return 0
    try:
        st = json.loads(target_path.read_text(encoding="utf-8"))
        if "next_slot" in st and st["next_slot"] is not None:
            return int(st["next_slot"]) % TOTAL_SLOTS
        if "last_ran_slot" in st and st["last_ran_slot"] is not None:
            return (int(st["last_ran_slot"]) + 1) % TOTAL_SLOTS
        return 0
    except Exception:
        return 0




def advance_and_save_slot_state(current_slot_idx):
    next_slot = (int(current_slot_idx) + 1) % TOTAL_SLOTS
    payload = {
        "last_ran_slot": int(current_slot_idx),
        "next_slot": int(next_slot),
        "total_slots": TOTAL_SLOTS,
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
    }
    tmp_p = SLOT_STATE_JSON.with_suffix(".tmp")
    tmp_p.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp_p.replace(SLOT_STATE_JSON)
    log(f"[SlotState] Completed slot {int(current_slot_idx) + 1}/{TOTAL_SLOTS}; next run will use slot {next_slot + 1}/{TOTAL_SLOTS}.")

def slot_window(items, slot_idx, slots=TOTAL_SLOTS, window_size=3):
    if not items:
        return []
    total = len(items)
    if total <= window_size:
        return list(items)
    start = (slot_idx * max(1, total // slots)) % total
    out = []
    for i in range(window_size):
        out.append(items[(start + i) % total])
    return out


def http_get_text(url, headers=None, timeout=12, max_bytes=1_200_000, pause_tracker=None):
    if pause_tracker and time.time() < pause_tracker.get("until", 0.0):
        return ""
    try:
        time.sleep(random.uniform(0.25, 0.65))
        req = urllib.request.Request(url, headers=headers or {"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            if pause_tracker:
                pause_tracker["streak"] = 0
            return resp.read(max_bytes).decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as e:
        if pause_tracker and e.code in (403, 429):
            pause_tracker["streak"] = pause_tracker.get("streak", 0) + 1
            ra = int(e.headers.get("Retry-After", 0) or 0)
            cool = min(max(ra, 25) if ra > 0 else 40, 65)
            pause_tracker["until"] = time.time() + cool
            log(f"[Safe-Pause {e.code}] script analyzer -> {cool}s cool-down.")
        return ""
    except Exception:
        return ""


def is_script_source_endpoint(url):
    if not url or not url.startswith(("http://", "https://")):
        return False
    cleaned = url.strip().rstrip(".,;\x27\")]}>")
    low = cleaned.lower()
    path_only = low.split("?")[0]
    if path_only.endswith(PLAYLIST_LIKE_SUFFIXES):
        return False
    if any(dom in low for dom in EXCLUDED_DOMAINS):
        return False
    if NON_STREAM_ENDPOINT_RE.search(cleaned):
        return False
    if any(path_only.endswith(ext) for ext in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".css", ".html", ".md", ".zip", ".exe", ".apk")):
        return False
    return True


def looks_like_scraper_script(code_txt):
    if not code_txt or len(code_txt.strip()) < 40:
        return False
    low = code_txt.lower()
    if "#extm3u" in low and "def " not in low and "function " not in low:
        return False
    markers = (
        "def ", "function ", "requests", "urllib", "httpx", "aiohttp",
        "fetch(", "axios", "re.findall", "re.search", "beautifulsoup",
        "m3u8", "extinf", "extm3u", "json.loads"
    )
    return any(m in low for m in markers)


def _probe_single_raw_url(repo_label, fname, raw_url, timeout=7):
    txt = http_get_text(raw_url, headers={"User-Agent": UA}, timeout=timeout)
    if looks_like_scraper_script(txt):
        return {
            "repo": repo_label,
            "file": fname,
            "url": raw_url,
            "code": txt,
        }
    return None


def fetch_github_script_from_repo(full_name, default_branch="main", gh_pause=None):
    if gh_pause and time.time() < gh_pause.get("until", 0.0):
        return []
    branches = []
    for b in (default_branch, "main", "master"):
        if b and b not in branches:
            branches.append(b)

    candidate_urls = []
    for br in branches[:2]:
        for fname in SCRIPT_FILENAMES[:12]:
            if fname.lower().endswith(PLAYLIST_LIKE_SUFFIXES):
                continue
            candidate_urls.append((fname, f"https://raw.githubusercontent.com/{full_name}/{br}/{fname}"))

    found = []
    seen_u = set()
    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = {pool.submit(_probe_single_raw_url, full_name, fn, ru): (fn, ru) for fn, ru in candidate_urls}
        for fut in as_completed(futs):
            res = fut.result()
            if res and res["url"] not in seen_u:
                seen_u.add(res["url"])
                found.append(res)
                if len(found) >= 2:
                    break
    return found


def collect_scripts_from_github(slot_idx, gh_pause):
    if not ENABLE_GITHUB_API:
        log("[Zero-GH-API] GitHub API skipped in script_analyzer_builder to avoid GitHub API limits.")
        return []
    scripts = []
    seen_repos = set()

    active_queries = slot_window(SCRIPT_QUERIES, slot_idx, slots=TOTAL_SLOTS, window_size=3)
    log(f"[Script-Slot {slot_idx + 1}/{TOTAL_SLOTS}] GitHub script queries: {active_queries}")

    for q in active_queries:
        if time.time() < gh_pause.get("until", 0.0):
            break
        search_url = (
            f"https://api.github.com/search/repositories"
            f"?q={urllib.parse.quote(q)}&sort=updated&per_page=20&page=1"
        )
        raw = http_get_text(search_url, headers=GH_HEADERS, timeout=15, pause_tracker=gh_pause)
        if not raw:
            continue
        try:
            data = json.loads(raw)
        except Exception:
            continue

        items = data.get("items", [])[:8]
        for repo in items:
            full_name = repo.get("full_name", "")
            branch = repo.get("default_branch", "main")
            if not full_name or full_name in seen_repos:
                continue
            seen_repos.add(full_name)
            found_list = fetch_github_script_from_repo(full_name, branch, gh_pause)
            for sc in found_list:
                scripts.append(sc)
        time.sleep(2.5)

    return scripts


def collect_scripts_from_discovered_repos(slot_idx, gh_pause):
    if not DISCOVERED_JSON.exists():
        return []
    scripts = []
    seen_repos = set()
    try:
        data = json.loads(DISCOVERED_JSON.read_text(encoding="utf-8"))
        candidate_repos = []

        for b in data.get("bots", []):
            if isinstance(b, dict) and b.get("platform", "github") == "github" and (b.get("repo") or "").strip():
                candidate_repos.append((b["repo"].strip(), b.get("branch") or "main"))

        for u in (data.get("all_bot_playlists", []) + data.get("all_upstream_sources", [])):
            if not isinstance(u, str):
                continue
            m = re.match(r"https?://raw\.githubusercontent\.com/([^/]+/[^/]+)/([^/]+)/", u.strip())
            if m:
                candidate_repos.append((m.group(1), m.group(2)))

        unique_repos = []
        seen_pairs = set()
        for r_name, r_br in candidate_repos:
            key = r_name.lower()
            if key not in seen_pairs:
                seen_pairs.add(key)
                unique_repos.append((r_name, r_br))

        slot_repos = slot_window(unique_repos, slot_idx, slots=TOTAL_SLOTS, window_size=8)
        for repo_name, br in slot_repos:
            if time.time() < gh_pause.get("until", 0.0):
                break
            if repo_name in seen_repos:
                continue
            seen_repos.add(repo_name)
            found_list = fetch_github_script_from_repo(repo_name, br, gh_pause)
            scripts.extend(found_list)
    except Exception as e:
        log(f"[DiscoveredRepos] script harvest info: {e}")
    return scripts


def collect_scripts_from_gitlab_and_codeberg(slot_idx):
    scripts = []
    seen_ns = set()
    keywords = ["iptv", "m3u8", "bangla tv", "bdix", "live tv", "xtream"]
    active_kw = slot_window(keywords, slot_idx, slots=TOTAL_SLOTS, window_size=2)

    for kw in active_kw:
        gl_url = f"https://gitlab.com/api/v4/projects?search={urllib.parse.quote(kw)}&order_by=last_activity_at&per_page=15&page=1"
        raw_gl = http_get_text(gl_url, timeout=12)
        if raw_gl:
            try:
                projects = json.loads(raw_gl)
                for p in projects[:6]:
                    ns = p.get("path_with_namespace", "")
                    if not ns or ns in seen_ns:
                        continue
                    seen_ns.add(ns)
                    branches = [b for b in (p.get("default_branch"), "main", "master") if b]
                    for br in dict.fromkeys(branches):
                        matched = False
                        for fname in SCRIPT_FILENAMES[:10]:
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
        time.sleep(1.2)

    cb_kw = slot_window(["iptv", "m3u8", "tv", "bdix", "stream"], slot_idx, slots=TOTAL_SLOTS, window_size=2)
    for kw in cb_kw:
        cb_url = f"https://codeberg.org/api/v1/repos/search?q={urllib.parse.quote(kw)}&sort=updated&limit=15"
        raw_cb = http_get_text(cb_url, timeout=12)
        if raw_cb:
            try:
                res = json.loads(raw_cb)
                for item in res.get("data", [])[:6]:
                    fn = item.get("full_name", "")
                    key = f"codeberg:{fn}"
                    if not fn or key in seen_ns:
                        continue
                    seen_ns.add(key)
                    branches = [b for b in (item.get("default_branch"), "main", "master") if b]
                    for br in dict.fromkeys(branches):
                        matched = False
                        for fname in SCRIPT_FILENAMES[:10]:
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
        time.sleep(1.2)

    return scripts




def extract_raw_playlists_from_alt_repos(slot_idx):
    """Extracts direct raw playlist URLs from GitLab & Codeberg repositories into discovered_sources.json."""
    raw_playlists = []
    seen_ns = set()
    playlist_names = ("playlist.m3u", "playlist.m3u8", "index.m3u", "index.m3u8", "tv.m3u", "bd.m3u", "bangla.m3u", "in.m3u")

    for kw in slot_window(["iptv", "m3u8", "bangla", "bdix", "live tv"], slot_idx, slots=TOTAL_SLOTS, window_size=2):
        gl_url = f"https://gitlab.com/api/v4/projects?search={urllib.parse.quote(kw)}&order_by=last_activity_at&per_page=10&page=1"
        raw_gl = http_get_text(gl_url, timeout=10)
        if raw_gl:
            try:
                for p in json.loads(raw_gl)[:5]:
                    ns = (p.get("path_with_namespace") or "").strip()
                    if not ns or ns in seen_ns:
                        continue
                    seen_ns.add(ns)
                    br = (p.get("default_branch") or "main").strip()
                    for pn in playlist_names[:4]:
                        raw_playlists.append(f"https://gitlab.com/{ns}/-/raw/{br}/{pn}")
            except Exception:
                pass
        time.sleep(1.0)

    for kw in slot_window(["iptv", "m3u8", "tv", "bdix"], slot_idx, slots=TOTAL_SLOTS, window_size=2):
        cb_url = f"https://codeberg.org/api/v1/repos/search?q={urllib.parse.quote(kw)}&sort=updated&limit=10"
        raw_cb = http_get_text(cb_url, timeout=10)
        if raw_cb:
            try:
                for item in json.loads(raw_cb).get("data", [])[:5]:
                    fn = (item.get("full_name") or "").strip()
                    key = f"codeberg:{fn}"
                    if not fn or key in seen_ns:
                        continue
                    seen_ns.add(key)
                    br = (item.get("default_branch") or "main").strip()
                    for pn in playlist_names[:4]:
                        raw_playlists.append(f"https://codeberg.org/{fn}/raw/branch/{br}/{pn}")
            except Exception:
                pass
        time.sleep(1.0)

    return list(dict.fromkeys(raw_playlists))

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
            clean_u = match.strip().rstrip(".,;\x27\")]}>")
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
    ep_str = json.dumps(top_endpoints, indent=2)
    ua_str = json.dumps(default_ua)
    q = chr(34)
    tq = q * 3
    nl = chr(10)
    bs = chr(92)
    lines = [
        tq,
        "Autonomous Synthesized Channel Scraper (V4 Full — Multi-Format Discovery, Batch Validation & Unknown Categorization)",
        "- Multi-format extraction: M3U8, JSON/API fields, M3U #EXTINF",
        "- Auto Categorization & Language/Region detection",
        "- Live HLS/TS stream check & concise endpoint error summary",
        tq,
        "import json",
        "import re",
        "import ssl",
        "import time",
        "import urllib.error",
        "import urllib.parse",
        "import urllib.request",
        "from collections import Counter",
        "from concurrent.futures import ThreadPoolExecutor, as_completed",
        "from pathlib import Path",
        "",
        f"OUT_SYNTH_M3U = Path({q}synthesized_channels.m3u{q})",
        f"OUT_SYNTH_JSON = Path({q}synthesized_channels.json{q})",
        "",
        "SSL_CTX = ssl.create_default_context()",
        "SSL_CTX.check_hostname = False",
        "SSL_CTX.verify_mode = ssl.CERT_NONE",
        "",
        f"DEFAULT_UA = {ua_str}",
        f"LEARNED_SCRAPE_ENDPOINTS = {ep_str}",
        "",
        f"STREAM_URL_RE = re.compile(r{q}https?://[^\\s\\x27\\\"<>`\\)]+?\\.m3u8(?:\\?[^\\s\\x27\\\"<>`\\)]*)?{q}, re.I)",
        f"JSON_STREAM_RE = re.compile(r{q}(?:stream_url|hls|m3u8|play_url|playback_url|url|file|source)\\s*[:=]\\s*[\\x27\\\"](https?://[^\\x27\\\"]+\\.m3u8(?:[^\\x27\\\"]*)?)[\\x27\\\"]{q}, re.I)",
        f"DROP_LANG_RE = re.compile(r{q}\\b(tamil|telugu|malayalam|kannada|marathi|punjabi|gujarati|odia|assamese|bhojpuri|urdu|arabic|nepali|spanish|french|german|russian|portuguese|thai|polish)\\b{q}, re.I)",
        f"SPORTS_RE = re.compile(r{q}\\b(sport|sports|cricket|football|soccer|espn|willow|eurosport|bein|ten sports|star sports|t sports)\\b{q}, re.I)",
        f"KIDS_RE = re.compile(r{q}\\b(kids|cartoon|animation|anime|nick|disney|pogo|sonic yay|hungama|duronto|rongeen|boomerang|cbeebies)\\b{q}, re.I)",
        f"INFO_RE = re.compile(r{q}\\b(discovery|animal planet|national geographic|nat geo|history|bbc earth|science|documentary|nasa|dw)\\b{q}, re.I)",
        f"KOLKATA_MOVIE_RE = re.compile(r{q}\\b(jalsha movies|zee bangla cinema|colors bangla cinema|bangla cinema|bengali cinema|kolkata movie)\\b{q}, re.I)",
        f"INDIA_BANGLA_RE = re.compile(r{q}\\b(star jalsha|jalsha|zee bangla|sony aath|colors bangla|sun bangla|akash aath|dd bangla|abp ananda|news18 bangla|zee 24 ghanta|kolkata tv|calcutta news)\\b{q}, re.I)",
        f"BD_RE = re.compile(r{q}\\b(bangladesh|bangladeshi|somoy|jamuna|ekattor|channel 24|dbc|independent|atn bangla|atn news|channel i|banglavision|maasranga|deepto|boishakhi|desh tv|nagorik|gtv|satv|mohona|bijoy|ekhon|global tv|ntv|rtv|btv)\\b{q}, re.I)",
        f"HINDI_MOVIE_RE = re.compile(r{q}\\b(star gold|sony max|sony wah|zee cinema|zee classic|zee action|zee bollywood|colors cineplex|and pictures|&pictures|b4u movies|goldmines|manoranjan)\\b{q}, re.I)",
        f"HINDI_RE = re.compile(r{q}\\b(hindi|bollywood|star plus|star bharat|sony sab|sab tv|sony tv|colors tv|zee tv|aaj tak|abp news|ndtv|india tv|news18|republic bharat|dd national|dd news)\\b{q}, re.I)",
        f"ENG_MOVIE_RE = re.compile(r{q}\\b(star movies|hbo|sony pix|zee cafe|and priv|&priv|movies now|mnx|romedy now|warner|paramount|amc|cinemax|showtime)\\b{q}, re.I)",
        "",
        "def log(msg):",
        "    print(msg, flush=True)",
        "",
        f"def auto_categorize(name, url={q}{q}):",
        f"    t = f{q}{{name}} {{url}}{q}.lower()",
        "    if DROP_LANG_RE.search(t):",
        "        return None",
        f"    path_low = url.lower().split({q}?{q})[0]",
        f"    if {q}.m3u{q} in path_low and not path_low.endswith({q}.m3u8{q}):",
        "        return None",
        f"    is_music = bool(re.search(r{q}\\b(music|song|gaan|mtv|vevo|sangeet|9xm|zing)\\b{q}, t))",
        f"    if SPORTS_RE.search(t): return {q}Sports{q}",
        f"    if KIDS_RE.search(t): return {q}Kids & Animation{q}",
        f"    if INFO_RE.search(t): return {q}Informative{q}",
        f"    if KOLKATA_MOVIE_RE.search(t): return {q}Kolkata Movies{q}",
        f"    if INDIA_BANGLA_RE.search(t): return {q}Bangla Music{q} if is_music else {q}Bangla (India){q}",
        f"    if BD_RE.search(t) or {q}jagobd{q} in t or {q}aynaott{q} in t: return {q}Bangla Music{q} if is_music else {q}Bangladesh{q}",
        f"    if HINDI_MOVIE_RE.search(t): return {q}Hindi Movies{q}",
        f"    if HINDI_RE.search(t): return {q}Hindi Music{q} if is_music else {q}India{q}",
        f"    if ENG_MOVIE_RE.search(t): return {q}English Movies{q}",
        f"    if re.search(r{q}\\b(bbc|cnn|cnbc|bloomberg|al jazeera|france 24|nhk|cgtn|cbs|nbc|abc|fox|itv|sky|comedy central|tlc|mtv|vh1)\\b{q}, t):",
        f"        return {q}English Music{q} if is_music else {q}English Entertainment{q}",
        f"    return {q}Unknown{q}",
        "",
        "def infer_channel_name(stream_url, fallback_idx):",
        "    try:",
        f"        path_parts = [p for p in urllib.parse.urlparse(stream_url).path.split({q}/{q}) if p]",
        "        for part in reversed(path_parts):",
        "            low = part.lower()",
        f"            if low in ({q}index.m3u8{q}, {q}playlist.m3u8{q}, {q}master.m3u8{q}, {q}live.m3u8{q}, {q}hls{q}, {q}live{q}, {q}stream{q}, {q}chunklist.m3u8{q}):",
        "                continue",
        f"            cleaned = re.sub(r{q}\\.m3u8?${q}, {q}{q}, part, flags=re.I)",
        f"            cleaned = re.sub(r{q}([a-z])([A-Z]){q}, r{q}\\1 \\2{q}, cleaned)",
        f"            cleaned = re.sub(r{q}[-_]+{q}, {q} {q}, cleaned).strip()",
        "            if len(cleaned) >= 2 and not cleaned.isdigit():",
        "                return cleaned.title()",
        "    except Exception:",
        "        pass",
        f"    return f{q}Channel {{fallback_idx}}{q}",
        "",
        "def is_stream_playable_hls(stream_url, timeout=3.5):",
        f"    if not stream_url or not stream_url.startswith(({q}http://{q}, {q}https://{q})):",
        "        return False",
        "    try:",
        f"        headers = {{{q}User-Agent{q}: DEFAULT_UA, {q}Accept{q}: {q}*/*{q}}}",
        "        req = urllib.request.Request(stream_url, headers=headers)",
        "        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:",
        "            if resp.status not in (200, 206):",
        "                return False",
        "            sample = resp.read(8192)",
        f"            txt = sample.decode({q}utf-8{q}, errors={q}ignore{q}).lower()",
        f"            if {q}#ext-x-endlist{q} in txt: return False",
        f"            if any(k in txt for k in ({q}sample-aes{q}, {q}widevine{q}, {q}playready{q})): return False",
        f"            if {q}#extm3u{q} in txt and any(tag in txt for tag in ({q}#ext-x-stream-inf{q}, {q}#extinf{q}, {q}#ext-x-targetduration{q})): return True",
        "            if sample and sample[0] == 0x47: return True",
        "            return False",
        "    except Exception:",
        "        return False",
        "",
        "def extract_channels_from_endpoint(ep_url):",
        "    results = []",
        "    try:",
        f"        headers = {{{q}User-Agent{q}: DEFAULT_UA, {q}Accept{q}: {q}*/*{q}}}",
        "        req = urllib.request.Request(ep_url, headers=headers)",
        "        with urllib.request.urlopen(req, timeout=9, context=SSL_CTX) as resp:",
        f"            body = resp.read(1_500_000).decode({q}utf-8{q}, errors={q}ignore{q})",
        "    except urllib.error.HTTPError as e:",
        f"        return [], f{q}HTTP {{e.code}}{q}",
        "    except urllib.error.URLError as e:",
        f"        return [], f{q}net:{{str(e.reason)[:25]}}{q}",
        "    except Exception as e:",
        f"        return [], f{q}err:{{type(e).__name__}}{q}",
        f"    if not body: return [], {q}empty{q}",
        f"    stripped = body.strip()",
        f"    if stripped.startswith(({q}{{{q}, {q}[{q})):",
        "        try:",
        "            parsed = json.loads(stripped)",
        f"            blob = json.dumps(parsed).replace({q}{bs}/{q}, {q}/{q})",
        "            for idx, m_url in enumerate(dict.fromkeys(STREAM_URL_RE.findall(blob) + JSON_STREAM_RE.findall(blob)), 1):",
        "                u_val = (m_url[1] if isinstance(m_url, tuple) else m_url).strip()",
        "                nm = infer_channel_name(u_val, idx)",
        "                grp = auto_categorize(nm, u_val)",
        "                if grp:",
        f"                    results.append({{{q}name{q}: nm, {q}url{q}: u_val, {q}group{q}: grp, {q}source_endpoint{q}: ep_url}})",
        "            if results: return results, None",
        "        except Exception:",
        "            pass",
        f"    for idx, (ext_line, s_url) in enumerate(re.findall(r{q}(#EXTINF[^\\r\\n]+)[\\r\\n]+(https?://[^\\s\\r\\n]+){q}, body, re.I), 1):",
        f"        ch_title = ext_line.rsplit({q},{q}, 1)[-1].strip() if {q},{q} in ext_line else {q}{q}",
        f"        gm = re.search(r{q}group-title=\\\"([^\\\"]*)\\\"{q}, ext_line, re.I)",
        f"        raw_grp = gm.group(1).strip() if gm else {q}{q}",
        "        u_val = s_url.strip()",
        "        nm = ch_title or infer_channel_name(u_val, idx)",
        f"        grp = auto_categorize(f{q}{{nm}} {{raw_grp}}{q}, u_val)",
        "        if grp:",
        f"            results.append({{{q}name{q}: nm, {q}url{q}: u_val, {q}group{q}: grp, {q}source_endpoint{q}: ep_url}})",
        f"    seen_urls = {{r[{q}url{q}] for r in results}}",
        "    for idx, m_url in enumerate(dict.fromkeys(STREAM_URL_RE.findall(body)), len(results) + 1):",
        "        clean_u = m_url.strip()",
        "        if clean_u not in seen_urls:",
        "            seen_urls.add(clean_u)",
        "            nm = infer_channel_name(clean_u, idx)",
        "            grp = auto_categorize(nm, clean_u)",
        "            if grp:",
        f"                results.append({{{q}name{q}: nm, {q}url{q}: clean_u, {q}group{q}: grp, {q}source_endpoint{q}: ep_url}})",
        f"    if not results: return [], {q}no_m3u8_found{q}",
        "    return results, None",
        "",
        "def main():",
        f"    log(f{q}[SynthScraper V4] {{len(LEARNED_SCRAPE_ENDPOINTS)}} ti learned endpoint theke channel collect hocche...{q})",
        "    raw_candidates = []",
        "    seen_u = set()",
        "    err_counter = Counter()",
        "    working_endpoints = 0",
        "    with ThreadPoolExecutor(max_workers=20) as pool:",
        "        futures = {pool.submit(extract_channels_from_endpoint, ep): ep for ep in LEARNED_SCRAPE_ENDPOINTS}",
        "        for fut in as_completed(futures):",
        "            items, err_reason = fut.result()",
        "            if err_reason:",
        "                err_counter[err_reason] += 1",
        "            elif items:",
        "                working_endpoints += 1",
        "                for item in items:",
        f"                    u = item[{q}url{q}]",
        "                    if u not in seen_u:",
        "                        seen_u.add(u)",
        "                        raw_candidates.append(item)",
        "    verified_channels = []",
        "    unverified_channels = []",
        "    batch_sz = 500",
        "    for b_idx in range(0, len(raw_candidates), batch_sz):",
        "        batch_slice = raw_candidates[b_idx:b_idx + batch_sz]",
        "        with ThreadPoolExecutor(max_workers=40) as vpool:",
        f"            vfut = {{vpool.submit(is_stream_playable_hls, ch[{q}url{q}]): ch for ch in batch_slice}}",
        "            for fut in as_completed(vfut):",
        "                ch_rec = dict(vfut[fut])",
        "                if fut.result():",
        f"                    ch_rec[{q}verification_status{q}] = {q}VERIFIED{q}",
        "                    verified_channels.append(ch_rec)",
        "                else:",
        f"                    ch_rec[{q}verification_status{q}] = {q}UNVERIFIED{q}",
        "                    unverified_channels.append(ch_rec)",
        "    final_list = verified_channels",
        "    OUT_SYNTH_JSON.write_text(",
        "        json.dumps(",
        "            {",
        f"                {q}updated_at{q}: time.strftime({q}%Y-%m-%d %H:%M:%S UTC{q}, time.gmtime()),",
        f"                {q}working_endpoints{q}: working_endpoints,",
        f"                {q}total_endpoints{q}: len(LEARNED_SCRAPE_ENDPOINTS),",
        f"                {q}verified_playable{q}: len(verified_channels),",
        f"                {q}unverified_count{q}: len(unverified_channels),",
        f"                {q}total{q}: len(final_list),",
        f"                {q}errors{q}: dict(err_counter.most_common(6)),",
        f"                {q}channels{q}: final_list,",
        f"                {q}unverified_channels{q}: unverified_channels[:1500],",
        "            },",
        "            indent=2,",
        "        ),",
        f"        encoding={q}utf-8{q},",
        "    )",
        f"    m3u_lines = [{q}#EXTM3U{q}]",
        "    for ch in final_list:",
        f"        safe_name = ch[{q}name{q}].replace({q}{bs}n{q}, {q} {q}).replace({q},{q}, {q} {q}).strip()",
        f"        grp_name = ch.get({q}group{q}) or {q}English Entertainment{q}",
        f"        m3u_lines.append(f{q}#EXTINF:-1 tvg-name=\\\"{{safe_name}}\\\" group-title=\\\"{{grp_name}}\\\",{{safe_name}}{q})",
        f"        m3u_lines.append(ch[{q}url{q}])",
        f"    OUT_SYNTH_M3U.write_text({q}{bs}n{q}.join(m3u_lines) + {q}{bs}n{q}, encoding={q}utf-8{q})",
        f"    err_summary = {q}, {q}.join(f{q}{{k}}:{{v}}{q} for k, v in err_counter.most_common(5)) or {q}none{q}",
        "    log(",
        f"        f{q}[SynthScraper V4] Working endpoints: {{working_endpoints}}/{{len(LEARNED_SCRAPE_ENDPOINTS)}} | {q}",
        f"        f{q}Playable verified: {{len(verified_channels)}}/{{len(raw_candidates)}} | {q}",
        f"        f{q}Saved {{len(final_list)}} categorized channels to {{OUT_SYNTH_M3U}} | Errors: {{err_summary}}{q}",
        "    )",
        f"if __name__ == {q}__main__{q}:",
        "    main()",
        "",
    ]
    synth_code = nl.join(lines)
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

    alt_raw_playlists = extract_raw_playlists_from_alt_repos(slot_idx)
    if alt_raw_playlists and DISCOVERED_JSON.exists():
        try:
            d_obj = json.loads(DISCOVERED_JSON.read_text(encoding="utf-8"))
            prev_up = d_obj.get("all_upstream_sources") or []
            d_obj["all_upstream_sources"] = list(dict.fromkeys(alt_raw_playlists + prev_up))[-5000:]
            DISCOVERED_JSON.write_text(json.dumps(d_obj, indent=2), encoding="utf-8")
            log(f"[AltRawPlaylists] Added {len(alt_raw_playlists)} GitLab/Codeberg raw playlist candidates.")
        except Exception:
            pass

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
    advance_and_save_slot_state(slot_idx)
    log(
        f"[ScriptBuilder] Somponno! Fresh scripts: {len(all_scripts)} | "
        f"Total endpoints active: {len(merged_endpoints)} | "
        f"Generated: {OUT_SCRAPER_PY} & synthesized_channel_scraper_full.txt"
    )


if __name__ == "__main__":
    main()
