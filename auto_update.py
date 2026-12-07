"""
TestBot V8 — Autonomous Global Live TV IPTV Engine (Permanent Discovery & Recovery Edition)
Integrated Modules inside single file:
1. Deep Source Intelligence & Multi-Feed Harvester (AynaOTT, JagoBD, FAST/OTT, BDIX, IPTV-org, Discovered APIs/Feeds)
2. Multi-Time Stream Validator (24-hour rolling check history across 3-5 runs to prevent false offline drops)
3. EPG & Channel Intelligence (iptv-org channels.json + guides.json EPG matching, TVG-ID, language & name enrichment)
4. Smart Channel Ranking (Availability + Speed + 24h Stability + Source Reliability -> Primary + top 3 Backups)
5. Automatic Recovery System (Pre-run playlist snapshot backup, checkpoint pause/resume, automatic rollback on failure)
6. Complete Monitoring Dashboard (dashboard_summary.json + README.md live status table)
"""
import json, os, re, socket, ssl, sys, threading, time
from collections import Counter, defaultdict
import urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

socket.setdefaulttimeout(5)

# ------------------------------------------------------------------ settings
OUTPUT = Path("playlist.m3u")
DEAD_LINKS_BACKUP = Path("dead_links_backup.m3u")
SOURCE_REPORT = Path("source_report.txt")
DISCOVERED_FILE = Path("discovered_sources.json")
HEALTH_FILE = Path("source_health.json")
SLEEPING_FILE = Path("sleeping_sources.json")
CHECKPOINT_FILE = Path("check_checkpoint.json")
MISSING_CUSTOM_FILE = Path("missing_custom.txt")
CUSTOM_CHANNELS_FILE = Path("custom_channels.txt")
DEAD_CHANNELS_BACKUP = Path("Dead_channels_backup.m3u")
CUSTOM_PLAYLIST_FILE = Path("custom_playlist.m3u")
SYNTH_PLAYLIST_FILE = Path("synthesized_channels.m3u")
STREAM_HISTORY_FILE = Path("stream_history.json")
DISCOVERY_STATE_FILE = Path("discovery_engine_state.json")
DASHBOARD_JSON_FILE = Path("dashboard_summary.json")
README_FILE = Path("README.md")
PLAYLIST_BACKUP_SNAPSHOT = Path(".playlist_last_good.m3u")

HISTORY_WINDOW_SECONDS = 86400  # 24-hour rolling availability window
MAX_BACKUPS_PER_CHANNEL = 25

MIN_WORKERS = 40
INITIAL_WORKERS = 85
MAX_WORKERS = 130
WORKERS = INITIAL_WORKERS
FEED_DISCOVERY_WORKERS = 65
JAGOBD_WORKERS = 12
PER_HOST_MAX_CONCURRENCY = 4
CHECK_TIMEOUT = 3.0
MAX_MANIFEST_LATENCY = 2.8
MIN_CHUNK_KBPS = 20.0
MAX_LINKS_PER_CHANNEL = None
MIN_KEEP_RATIO = 0.1

# Auto-pause cleanly before GitHub Actions workflow timeout (default 140 mins = 8400s)
MAX_RUNTIME_SECONDS = int(os.getenv("MAX_RUNTIME_SECONDS", "8400"))
CHECKPOINT_MAX_AGE_SECONDS = 86400  # 24 hours

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
IPTV_BASE = "https://iptv-org.github.io/iptv"

COUNTRY_SOURCES = [
    ("Bangladesh",            f"{IPTV_BASE}/countries/bd.m3u"),
    ("India",                 f"{IPTV_BASE}/countries/in.m3u"),
    ("English Entertainment", f"{IPTV_BASE}/countries/us.m3u"),
    ("English Entertainment", f"{IPTV_BASE}/countries/uk.m3u"),
    ("English Entertainment", f"{IPTV_BASE}/countries/ca.m3u"),
    ("English Entertainment", f"{IPTV_BASE}/countries/au.m3u"),
    ("English Entertainment", f"{IPTV_BASE}/countries/nz.m3u"),
    ("English Entertainment", f"{IPTV_BASE}/countries/sg.m3u"),
]

DIRECT_GLOBAL_FEEDS = [
    ("FAST-TV", "https://i.mjh.nz/SamsungTVPlus/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/PlutoTV/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/Plex/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/Roku/all.m3u8"),
    ("FAST-TV", "https://i.mjh.nz/Stirr/all.m3u8"),
    ("FAST-TV", "https://www.apsattv.com/lg.m3u"),
    ("FAST-TV", "https://www.apsattv.com/vizio.m3u"),
    ("FAST-TV", "https://www.apsattv.com/xumo.m3u"),
    ("FAST-TV", "https://www.apsattv.com/distrotv.m3u"),
    ("FAST-TV", "https://www.apsattv.com/localnow.m3u"),
    ("FAST-TV", "https://www.apsattv.com/tubi.m3u"),
    ("FAST-TV", "https://www.apsattv.com/redbox.m3u"),
    ("OpenDir", "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8"),
    ("BDIX-IPTV", "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/IPTV-Playlist.m3u"),
    ("BDIX-IPTV", "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/International-Playlist.m3u"),
    ("GitHub", "https://raw.githubusercontent.com/abusaeeidx/Mrgify-BDIX-IPTV/main/playlist.m3u"),
    ("GitHub", "https://raw.githubusercontent.com/time2shine/Rokon-IPTV/main/playlist.m3u"),
]

COMBOS = [
    ("Kolkata Movies",        "movies",        "ben"),
    ("Hindi Movies",          "movies",        "hin"),
    ("English Movies",        "movies",        "eng"),
    ("English Entertainment", "entertainment", "eng"),
    ("English Entertainment", "series",        "eng"),
    ("Informative",           "documentary",   None),
    ("Informative",           "science",       None),
    ("Informative",           "education",     None),
    ("Kids & Animation",      "kids",          None),
    ("Kids & Animation",      "animation",     None),
    ("Hindi Music",           "music",         "hin"),
    ("English Music",         "music",         "eng"),
    ("Bangla Music",          "music",         "ben"),
    ("Sports",                "sports",        None),
]

ALLOWED_GROUPS = {
    "Bangladesh", "Bangla (India)", "Kolkata Movies", "Bangla Music",
    "Hindi Movies", "Hindi Music", "India",
    "Informative", "Kids & Animation",
    "English Movies", "English Entertainment", "English Music",
    "Sports"
}

GROUP_ORDER = [
    "Bangladesh", "Bangla (India)", "Kolkata Movies", "Bangla Music",
    "Hindi Movies", "Hindi Music", "India",
    "Informative", "Kids & Animation",
    "English Movies", "English Entertainment", "English Music",
    "Sports",
    "Unclassified"
]

BLOCK_URLS = [
    "amg13643-amg13643c1-amgplt0016",
    "amgplt",
    "bitcdn-kronehit.bitmovin.com",
]

NOT_BANGLA_HOSTS = ["amagi.tv"]

EXPIRED_TOKEN_URL_RE = re.compile(
    r"(\?|&)(token|hdnts|wmsAuthSign|signature|auth|expires|policy|key-pair-id)=",
    re.I
)

BLOCK_WORDS = ["xxx", "adult", "porn", "18+", "erotic", "sex"]
RADIO_RE = re.compile(
    r"\b(radio|fm|am\s*radio|podcast|audio\s*only|mirchi|foorti|shadhin|bhoot\s*fm|"
    r"dhaka\s*fm|abc\s*radio|peoples\s*radio|today\s*fm|jago\s*fm|air\s*vividh|akashvani|"
    r"red\s*fm|big\s*fm|radio\s*city|radio\s*one|fever\s*fm|my\s*fm|ishq\s*fm)\b",
    re.I
)
AUDIO_EXT_RE = re.compile(r"\.(mp3|aac|ogg|oga|wav|flac|m4a|wma|opus|pls|asx)(\?|$)", re.I)

VOD_EXT_RE = re.compile(r"\.(mp4|mkv|avi|mov|wmv|flv|webm|m4v|mpg|mpeg|3gp|vob)(\?|$)", re.I)
VOD_PATH_RE = re.compile(r"/(vod|movies?|films?|series|episodes?|season|natok|drama)/", re.I)
VOD_NAME_RE = re.compile(
    r"(\(\s*(19|20)\d{2}\s*\)|\[\s*(19|20)\d{2}\s*\]|\b(19|20)\d{2}\b.*\b(720p|1080p|480p|hdrip|web-?dl|bluray|dvdrip)\b|"
    r"\b(dual\s*audio|hindi\s*dubbed|bengali\s*dubbed|web-?dl|hdrip|bluray|brrip|dvdrip|camrip|hdts|uncut|"
    r"full\s*movie|full\s*natok|episode\s*\d+|s\d{1,2}\s*e\d{1,2}|season\s*\d+)\b)",
    re.I
)

KEY_URI_RE = re.compile(r'#EXT-X-KEY:[^\n]*URI="([^"]+)"', re.I)
M3U8_AUDIO_LANG_RE = re.compile(r'#EXT-X-MEDIA:[^\n]*TYPE=AUDIO[^\n]*LANGUAGE="([^"]+)"', re.I)
XTREAM_NUM_RE = re.compile(r"^(https?://[^/]+(?:/live)?/[^/]+/[^/]+/\d+)(?:\.ts)?$", re.I)

ISO_LANG_MAP = {
    "ben": "ben", "bn": "ben", "bengali": "ben", "bangla": "ben", "ban": "ben",
    "hin": "hin", "hi": "hin", "hindi": "hin",
    "eng": "eng", "en": "eng", "english": "eng",
    "tam": "tam", "ta": "tam", "tamil": "tam",
    "tel": "tel", "te": "tel", "telugu": "tel",
    "mal": "mal", "ml": "mal", "malayalam": "mal",
    "kan": "kan", "kn": "kan", "kannada": "kan",
    "mar": "mar", "mr": "mar", "marathi": "mar",
    "pan": "pan", "pa": "pan", "punjabi": "pan", "pun": "pan",
    "guj": "guj", "gu": "guj", "gujarati": "guj",
    "ori": "ori", "or": "ori", "odia": "ori", "oriya": "ori",
    "asm": "asm", "as": "asm", "assamese": "asm",
    "kok": "kok", "konkani": "kok",
    "urd": "urd", "ur": "urd", "urdu": "urd",
    "ara": "ara", "ar": "ara", "arabic": "ara",
    "bho": "bho", "bhojpuri": "bho",
    "nep": "nep", "ne": "nep", "nepali": "nep",
    "spa": "spa", "es": "spa", "spanish": "spa",
    "ces": "ces", "cs": "ces", "czech": "ces",
    "chi": "chi", "zh": "chi", "chinese": "chi",
    "heb": "heb", "he": "heb", "hebrew": "heb",
    "por": "por", "pt": "por", "portuguese": "por",
    "rus": "rus", "ru": "rus", "russian": "rus",
    "fra": "fra", "fr": "fra", "french": "fra",
    "deu": "deu", "de": "deu", "german": "deu",
    "tha": "tha", "th": "tha", "thai": "tha",
    "pol": "pol", "pl": "pol", "polish": "pol",
}

DROP_LANG_CODES = {
    "tam", "tel", "mal", "kan", "mar", "pan", "guj", "ori", "asm", "bho", "kok",
    "urd", "ara", "nep", "spa", "ces", "chi", "heb", "por", "rus", "fra", "deu",
    "tha", "pol"
}

DROP_SUBSTRING_KEYWORDS = (
    "tamil", "telugu", "telegu", "malayalam", "malyalam", "kannada", "kanda", "marathi",
    "punjabi", "punjab", "gujarati", "gujrati", "odia", "oriya", "assamese", "assam",
    "bhojpuri", "bhojopuri", "bhejpur", "haryanvi", "rajasthani", "konkani", "gurbani", "gurbaani",
    "asianet", "kalaignar", "puthiya", "thanthi", "polimer", "jaya", "rajtv", "rajmusix",
    "rajnews", "suriya", "sunmusic", "sunnews", "ktv", "adithya", "isaiaruvi", "murasu",
    "makkal", "vaanavil", "peppers", "vendhar", "thalaa", "puyugam", "puthuyugam",
    "sathiyam", "nambikkai", "aaseervatham", "arputhar", "madha", "meialai", "thendral",
    "vasanth", "win tv", "captain tv", "imayam", "megatv", "moon tv", "moontv",
    "madhimugam", "mathimugam", "velicham", "valicham", "subintv", "marutam", "vanitha",
    "starmaa", "maatv", "etvtelugu", "etvandhra", "etvtelangana", "etvplus", "etvcinema",
    "etvlife", "etvabhiruchi", "etvbharat", "gemini", "sakshi", "abnandhra", "v6news",
    "10tv", "hmtv", "tnews", "ntvtelugu", "tv5news", "cvrnews", "mahaa", "prime9",
    "studiov", "visssa", "vissatv", "bhagyam", "chhayachitram", "pmc", "mojtv", "mojotv",
    "nijamtv", "subhavaartha", "shubhavartha",
    "mazhavil", "manorama", "mathrubhumi", "kairali", "flowers", "amrita", "twentyfour",
    "reportertv", "janamtv", "kaumudy", "jeevan", "safari", "harvest", "powervision",
    "pulari", "realnews", "swantham", "victers", "kappa", "jaihind", "shalom", "goodness",
    "mediaone", "keralavision", "shekinah",
    "udaya", "suvarna", "kasthuri", "publictv", "siri", "ashwaveega", "namma", "ayush",
    "sadvidya", "sarala", "dheeran", "mnadu",
    "pravah", "lokmat", "abpmajha", "saam", "fakt", "pudhari", "jaimaharashtra",
    "zee24taas", "topnews", "sahyadri", "awaazindia",
    "ptc", "chardikla", "pitaara", "mh1", "mhone", "akaal", "sangat", "5aab", "baallee",
    "balle", "dukhnivaran", "nanaksar", "namdhari", "rozana", "dailypost", "apnapunjab",
    "sada tv", "sadatv", "sanja", "sanjha", "ragni", "saang", "gtc", "livingindia",
    "fatehtv", "primeasia",
    "sandesh", "abpasmita", "vtv", "gstv", "mantavya", "newscapital", "tv13", "zee24kalak",
    "tarang", "sarthak", "kirano", "otv", "kanak", "kalinga", "prameya", "alankar",
    "nandighosha", "argus", "prarthana", "mbctv", "baiscope", "onepaschima",
    "rengoni", "jonack", "prag", "dy365", "pratidin", "ramdhenu", "hornbill",
    "quran", "sunnah", "makkah", "makka", "madina", "medina", "arabic",
    "humtv", "hummasala", "humsitaray", "arydigital", "arynews", "geotv", "geonews",
    "discoverpakistan", "discoverpikstan", "dunyanews", "8xm", "mbcbollywood", "urdu",
    "antena", "prima", "ocko", "paprika", "telestar", "realitatea", "spektrum",
    "stara", "starkefrauen", "handystar", "abai", "republica", "utv.iq", "utvrussian",
    "film+", "passionbollywood", "bollywoodclassic", "nusantara",
    "espanol", "español", "espanhol", "curiosidade", "ultratumba", "caraibes", "caraïbes",
    "schwammkopf", "magisch", "classico", "clássico",
    "afarin", "amou yazid", "pronto socorro", "quebrando o tabu", "tv investigação",
    "naturaleza salvaje", "méxico travel", "thai pbs", "poland", "iran independent",
    "omroep zeeland"
)

HOST_TEMP_COOLDOWN = {}
HOST_ISSUE_COUNTS = Counter()
HOST_COOLDOWN_LOCK = threading.Lock()
HOST_COOLDOWN_SECONDS = 900  # 15 mins temporary cool-down on repeated 401/403/429/timeout

HOST_SEMAPHORES = {}
HOST_SEM_LOCK = threading.Lock()


def get_memory_pressure_ratio():
    """Returns system memory usage ratio (0.0 to 1.0) on Linux runners to prevent OOM/network stalls."""
    try:
        mem_total = 0
        mem_avail = 0
        with open("/proc/meminfo", "r", encoding="utf-8") as mf:
            for ln in mf:
                if ln.startswith("MemTotal:"):
                    mem_total = int(ln.split()[1])
                elif ln.startswith("MemAvailable:"):
                    mem_avail = int(ln.split()[1])
                if mem_total and mem_avail:
                    break
        if mem_total > 0:
            return 1.0 - (mem_avail / mem_total)
    except Exception:
        pass
    return 0.0


def get_host_semaphore(host):
    h = (host or "default").lower()
    with HOST_SEM_LOCK:
        sem = HOST_SEMAPHORES.get(h)
        if sem is None:
            sem = threading.Semaphore(PER_HOST_MAX_CONCURRENCY)
            HOST_SEMAPHORES[h] = sem
        return sem


def is_host_in_cooldown(host):
    if not host:
        return False
    if host in DEAD_HOSTS:
        return True
    until = HOST_TEMP_COOLDOWN.get(host, 0.0)
    if until and time.time() < until:
        return True
    return False


def record_host_issue(host, reason_str=""):
    if not host:
        return
    low_r = (reason_str or "").lower()
    if any(k in low_r for k in ("401", "403", "429", "timeout", "timed out")):
        with HOST_COOLDOWN_LOCK:
            HOST_ISSUE_COUNTS[host] += 1
            if HOST_ISSUE_COUNTS[host] >= 4:
                HOST_TEMP_COOLDOWN[host] = time.time() + HOST_COOLDOWN_SECONDS


DEAD_HOSTS = set()
DEAD_HOST_LOCK = threading.Lock()
HOST_FAIL_COUNTS = Counter()

# ------------------------------------------------------------------ http
STRICT_SSL = os.getenv("STRICT_SSL", "0").strip().lower() in ("1", "true", "yes")
SSL_CTX = ssl.create_default_context()
if STRICT_SSL:
    SSL_CTX.check_hostname = True
    SSL_CTX.verify_mode = ssl.CERT_REQUIRED
else:
    SSL_CTX.check_hostname = False
    SSL_CTX.verify_mode = ssl.CERT_NONE
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0.0.0 Safari/537.36")
PAY_UAS = (
    UA,
    "Dalvik/2.1.0 (Linux; Android 11) ExoPlayerLib/2.18.7",
)
HEADERS = {"User-Agent": UA, "Accept": "*/*", "Accept-Language": "en-US,en;q=0.9"}


def log(msg):
    print(msg, flush=True)


def http_get(url, headers=None, timeout=6, max_bytes=1_500_000):
    req = urllib.request.Request(url, headers=headers or HEADERS)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as r:
        return r.read(max_bytes).decode("utf-8", errors="ignore")


# ------------------------------------------------------------------ EPG & Channel Intelligence (Official DB)
def fetch_official_channel_names():
    id_to_name = {}
    name_to_id = {}
    epg_channel_ids = set()
    try:
        raw = http_get("https://iptv-org.github.io/api/channels.json", timeout=20, max_bytes=60_000_000)
        channels = json.loads(raw)
        for ch in channels:
            cid = (ch.get("id") or "").strip()
            cname = (ch.get("name") or "").strip()
            if not cid or not cname:
                continue
            id_to_name[cid.lower()] = cname
            id_to_name[cid.split("@")[0].lower()] = cname
            ck = re.sub(r"[^a-z0-9\u0980-\u09ff]+", "", cname.lower())
            if ck and ck not in name_to_id:
                name_to_id[ck] = cid
            for alt_n in (ch.get("alt_names") or []):
                ak = re.sub(r"[^a-z0-9\u0980-\u09ff]+", "", str(alt_n).lower())
                if ak and ak not in name_to_id:
                    name_to_id[ak] = cid
        log(f"[ChannelIntel] iptv-org channels.json theke {len(id_to_name)} ti official name o {len(name_to_id)} ti auto-match alias load hoyeche.")
    except Exception as e:
        log(f"[ChannelIntel] channels.json fetch info: {e}")

    try:
        g_raw = http_get("https://iptv-org.github.io/api/guides.json", timeout=25, max_bytes=100_000_000)
        guides = json.loads(g_raw)
        for g in guides:
            gcid = (g.get("channel") or "").strip().lower()
            if gcid:
                epg_channel_ids.add(gcid)
                epg_channel_ids.add(gcid.split("@")[0])
        log(f"[ChannelIntel] iptv-org guides.json theke {len(epg_channel_ids)} ti EPG-enabled channel ID load hoyeche.")
    except Exception as e:
        log(f"[ChannelIntel] guides.json fetch info: {e}")

    return id_to_name, name_to_id, epg_channel_ids


def looks_like_random_id(token_str):
    s = re.sub(r"\s+", "", token_str or "")
    if len(s) < 9:
        return False
    has_digit = any(c.isdigit() for c in s)
    has_upper = any(c.isupper() for c in s)
    has_lower = any(c.islower() for c in s)
    if has_digit and has_upper and has_lower and len(s) >= 9:
        return True
    orig_no_space = (token_str or "").strip()
    if " " not in orig_no_space and len(s) >= 10:
        vowels = sum(1 for c in s.lower() if c in "aeiou")
        if vowels <= 1:
            return True
    return False


def clean_display_name(raw_name):
    if not raw_name:
        return "Unknown"
    s = raw_name.strip()
    if "#extvlcopt" in s.lower() or "http-user-agent" in s.lower() or "http-referrer" in s.lower():
        return "Unknown"
    s = re.sub(r"^\d+\s*[.\-_|:]\s*", "", s)
    s = re.sub(r"^\d{1,3}\s+(?=[A-Za-z])", "", s)
    s = re.sub(r"^(?:[A-Z]{2,5}\s*\|\s*|【[^】]+】\s*|[A-Z]{2,3}★\s*)", "", s)
    s = re.sub(r"[_#]\d+$", "", s)
    s = re.sub(r"\s*[\(\[](?:\d{3,4}[pi]|geo-?blocked|not\s*24/7|india|bangladesh|jago\s*bd|samsungtvplus|adaptive|multi-?lang|backup\s*\d*|opc\.\d+|nacional|[^a-zA-Z0-9]+)[\)\]]", "", s, flags=re.I)
    s = re.sub(r"[\U0001F1E6-\U0001F1FFⓈⒼ✅]+", "", s)
    s = re.sub(r"\s+", " ", s).strip(" -_|:")
    if looks_like_random_id(s):
        return "Unknown"
    if s.isupper() and len(s) > 4:
        s = s.title()
        for acr in ("Tv", "Hd", "Bbc", "Cnn", "Atn", "Rtv", "Ntv", "Btv", "Gtv", "Dbc", "Satv", "Hbo", "Axn", "Tlc", "Mtv", "Ndtv", "Abp", "Zee", "Pbs", "Nasa", "Espn", "Nfl", "Ufc", "Wwe"):
            s = re.sub(rf"\b{acr}\b", acr.upper(), s)
    return s or "Unknown"


# ------------------------------------------------------------------ URL converter & m3u parse
def canonicalize_stream_url(raw_url):
    """Normalizes stream URLs so equivalent mirrors/query variants map cleanly."""
    if not raw_url:
        return ""
    base_u = raw_url.split("|", 1)[0].strip()
    cleaned = clean_stream_url(base_u)
    try:
        parsed = urllib.parse.urlparse(cleaned)
        scheme = (parsed.scheme or "https").lower()
        host = (parsed.netloc or "").lower().removeprefix("www.")
        path = re.sub(r"/+", "/", parsed.path or "/")
        return f"{scheme}://{host}{path}"
    except Exception:
        return cleaned


def clean_stream_url(url):
    if not url:
        return ""
    url = url.replace("\\u0026", "&").replace("\\/", "/")
    url = url.split("#")[0].strip().rstrip("\\").strip()
    if "output=ts" in url.lower():
        url = re.sub(r"output=ts", "output=m3u8", url, flags=re.I)
    if "output=mpegts" in url.lower():
        url = re.sub(r"output=mpegts", "output=m3u8", url, flags=re.I)
    base_part = url.split("?")[0]
    m = XTREAM_NUM_RE.match(base_part)
    if m:
        qs = ("?" + url.split("?", 1)[1]) if "?" in url else ""
        return f"{m.group(1)}.m3u8{qs}"
    return url


def clean_tvg_id(raw_id):
    tid = (raw_id or "").strip()
    if not tid or tid.isdigit() or len(tid) <= 2:
        return ""
    return tid


def normalize_lang_code(raw_lang):
    if not raw_lang:
        return ""
    for token in re.split(r"[,;/\s-]+", raw_lang.strip().lower()):
        if token in ISO_LANG_MAP:
            return ISO_LANG_MAP[token]
    return raw_lang.strip().lower()[:3]


def detect_source_label(url, default_src="Web/Git"):
    low = url.lower()
    if "mjh.nz" in low or "apsattv.com" in low:
        return "FAST-TV"
    if "gitlab.com" in low:
        return "GitLab"
    if "codeberg.org" in low:
        return "Codeberg"
    if "bitbucket.org" in low:
        return "Bitbucket"
    if "huggingface.co" in low:
        return "HuggingFace"
    if any(p in low for p in ("pastebin.com", "rentry.co", "telegra.ph", "dpaste.org", "paste.ee")):
        return "WebPaste"
    if "gist.githubusercontent.com" in low:
        return "GitHub-Gist"
    if "github" in low:
        return "GitHub"
    return default_src


def parse_m3u(text, source):
    out, meta = [], None
    vlc_ua, vlc_ref = "", ""
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            def attr(k):
                m = re.search(rf'{k}="([^"]*)"', line, re.I)
                return m.group(1).strip() if m else ""
            raw_title = line.rsplit(",", 1)[-1].strip() if "," in line else ""
            if raw_title.startswith("#EXT"):
                raw_title = ""
            name = raw_title or attr("tvg-name") or "Unknown"
            raw_lang = attr("tvg-language") or attr("language")
            meta = {
                "name": name,
                "tvg_id": clean_tvg_id(attr("tvg-id")),
                "group": attr("group-title") or "Others",
                "lang": normalize_lang_code(raw_lang),
                "source": source,
                "radio_tag": bool(re.search(r'radio="true"', line, re.I))
            }
            vlc_ua, vlc_ref = "", ""
        elif line.startswith("#EXTVLCOPT:"):
            opt = line.split(":", 1)[1].strip()
            if opt.lower().startswith("http-user-agent="):
                val = opt.split("=", 1)[1].strip()
                val = re.sub(r"^#EXTVLCOPT:http-user-agent=", "", val, flags=re.I)
                vlc_ua = val
            elif opt.lower().startswith("http-referrer="):
                val = opt.split("=", 1)[1].strip()
                val = re.sub(r"^#EXTVLCOPT:http-referrer=", "", val, flags=re.I)
                vlc_ref = val
        elif meta and not line.startswith("#"):
            if re.match(r"^https?://", line):
                if "|" in line:
                    u_part, h_part = line.split("|", 1)
                    line = f"{clean_stream_url(u_part)}|{h_part.split('#')[0].strip()}"
                else:
                    line = clean_stream_url(line)
                    if vlc_ua or vlc_ref:
                        parts = []
                        if vlc_ua:
                            parts.append(f"User-Agent={vlc_ua}")
                        if vlc_ref:
                            parts.append(f"Referer={vlc_ref}")
                        line = f"{line}|{'&'.join(parts)}"
                meta["url"] = line
                out.append(meta)
            meta = None
            vlc_ua, vlc_ref = "", ""
    return out


# ------------------------------------------------------------------ Advanced Channel Discovery Engine (Zero Paid API)
GITHUB_DISCOVERY_QUERIES = [
    "iptv bangladesh m3u8",
    "bdix iptv m3u",
    "bangla tv m3u8",
    "kolkata bangla iptv m3u",
    "hindi tv m3u8",
    "indian iptv m3u8",
    "sports live m3u8 iptv",
    "english movies live m3u8",
    "samsung tv plus m3u8",
    "pluto tv m3u8",
    "fast tv m3u8",
    "live tv playlist m3u8 2026",
]

REGIONAL_SEED_REPOS = [
    ("iptv-org", "iptv", "master"),
    ("Free-TV", "IPTV", "master"),
    ("saeidrahmanbd", "BDIX-IPTV", "main"),
    ("abusaeeidx", "Mrgify-BDIX-IPTV", "main"),
    ("time2shine", "Rokon-IPTV", "main"),
]


def load_discovery_state():
    default_state = {
        "known_repositories": [],
        "known_playlists": [],
        "known_endpoints": [],
        "known_sources": [],
        "known_domains": [],
        "known_channel_keys": [],
        "query_cursor": 0,
        "daily_history": {},
    }
    if not DISCOVERY_STATE_FILE.exists():
        return default_state
    try:
        data = json.loads(DISCOVERY_STATE_FILE.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            for k, v in default_state.items():
                data.setdefault(k, list(v) if isinstance(v, list) else (dict(v) if isinstance(v, dict) else v))
            return data
    except Exception:
        pass
    return default_state


def save_discovery_state(state):
    try:
        state["known_repositories"] = list(dict.fromkeys(state.get("known_repositories", [])))
        state["known_playlists"] = list(dict.fromkeys(state.get("known_playlists", [])))
        state["known_endpoints"] = list(dict.fromkeys(state.get("known_endpoints", [])))
        state["known_sources"] = list(dict.fromkeys(state.get("known_sources", [])))
        state["known_domains"] = list(dict.fromkeys(state.get("known_domains", [])))
        state["known_channel_keys"] = list(dict.fromkeys(state.get("known_channel_keys", [])))
        tmp_p = DISCOVERY_STATE_FILE.with_suffix(".tmp")
        tmp_p.write_text(json.dumps(state), encoding="utf-8")
        tmp_p.replace(DISCOVERY_STATE_FILE)
    except Exception as e:
        log(f"[DiscoveryState] Save warning: {e}")


def discover_github_public_playlists(known_sources_set, state):
    """
    GitHub Auto Scanner (Free GitHub REST API, rate-limit safe):
    Rotates 3 search queries per run to discover new public IPTV repositories & raw M3U/M3U8 playlists
    without exhausting GitHub Actions free limits.
    """
    discovered_urls = []
    h = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if GITHUB_TOKEN:
        h["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    cursor = int(state.get("query_cursor", 0) or 0)
    batch_queries = [
        GITHUB_DISCOVERY_QUERIES[(cursor + i) % len(GITHUB_DISCOVERY_QUERIES)]
        for i in range(3)
    ]
    state["query_cursor"] = (cursor + 3) % len(GITHUB_DISCOVERY_QUERIES)

    for q_str in batch_queries:
        try:
            q_enc = urllib.parse.quote(q_str)
            api_url = f"https://api.github.com/search/repositories?q={q_enc}&sort=updated&order=desc&per_page=12"
            resp = json.loads(http_get(api_url, headers=h, timeout=10, max_bytes=1_000_000))
            for repo_item in (resp.get("items") or [])[:10]:
                full_name = (repo_item.get("full_name") or "").strip()
                default_branch = (repo_item.get("default_branch") or "main").strip()
                if not full_name:
                    continue
                for fname in ("playlist.m3u", "playlist.m3u8", "index.m3u", "index.m3u8", "tv.m3u", "bd.m3u", "bangla.m3u", "in.m3u", "hindi.m3u", "sports.m3u"):
                    raw_cand = f"https://raw.githubusercontent.com/{full_name}/{default_branch}/{fname}"
                    if raw_cand not in known_sources_set:
                        discovered_urls.append(raw_cand)
        except Exception as e:
            log(f"[GitHubScanner] query '{q_str}' info: {type(e).__name__}")

    return list(dict.fromkeys(discovered_urls))[:120]


def expand_channels_from_discovered_domains(alive_candidates, known_domains_set):
    """
    Channel Expansion Engine & Domain Discovery:
    Identifies newly discovered active streaming domains/broadcasters and probes standard sibling
    playlist/index paths on those domains to uncover alternative streams & regional channels.
    """
    expanded = []
    new_domains = set()
    domain_sample_paths = defaultdict(list)

    for c in alive_candidates:
        u = c.get("url", "").split("|")[0].strip()
        if not u.startswith("http"):
            continue
        parsed = urllib.parse.urlparse(u)
        dom = parsed.netloc.lower()
        if not dom or dom in DEAD_HOSTS:
            continue
        if dom not in known_domains_set:
            new_domains.add(dom)
        domain_sample_paths[dom].append((c, parsed))

    for dom in list(new_domains)[:25]:
        samples = domain_sample_paths.get(dom, [])
        if not samples:
            continue
        sample_ch, parsed = samples[0]
        base_root = f"{parsed.scheme}://{parsed.netloc}"
        for probe_path in ("/playlist.m3u8", "/index.m3u8", "/live/playlist.m3u8", "/channels.m3u"):
            probe_url = base_root + probe_path
            expanded.append({
                "name": sample_ch.get("name", dom),
                "url": probe_url,
                "tvg_id": "",
                "group": sample_ch.get("group", "Others"),
                "lang": sample_ch.get("lang", ""),
                "source": "DomainExpansion",
            })

    return expanded, new_domains


# ------------------------------------------------------------------ Regional Priority & Historical Discovery Comparison
REGIONAL_PRIORITY_KEYWORDS = (
    "bangladesh", "bdix", "bangla", "bengali", "kolkata", "calcutta",
    "jagobd", "aynaott", "hindi", "bollywood", "india", "indian",
    "sports", "cricket", "football", "kids", "cartoon", "animation",
    "movie", "movies", "music", "documentary", "news"
)


def regional_discovery_score(candidate):
    """Gives priority weight to Bangladesh, India/Bangla/Hindi, and core entertainment/sports/kids/informative feeds."""
    txt = f"{candidate.get('name', '')} {candidate.get('group', '')} {candidate.get('url', '')} {candidate.get('source', '')}".lower()
    score = 0
    for kw in ("bangladesh", "bdix", "jagobd", "aynaott", ".bd"):
        if kw in txt:
            score += 30
    for kw in ("bangla", "bengali", "kolkata", "calcutta", "hindi", "india", ".in"):
        if kw in txt:
            score += 20
    for kw in ("sports", "cricket", "football", "kids", "cartoon", "movie", "movies", "music", "documentary"):
        if kw in txt:
            score += 10
    return score


def compare_with_historical_discovery(alive_channels, discovery_state):
    """Compares currently active channels against historical discovery database to tag brand-new channels."""
    hist_keys = set(discovery_state.get("known_channel_keys", []))
    new_ch_items = []
    returning_ch_items = []
    for ch in alive_channels:
        ck = norm(ch.get("name", ""))
        if not ck:
            continue
        if ck not in hist_keys:
            ch["is_brand_new_channel"] = True
            new_ch_items.append(ch)
        else:
            ch["is_brand_new_channel"] = False
            returning_ch_items.append(ch)
    return new_ch_items, returning_ch_items


# ------------------------------------------------------------------ Phase 1 & Phase 2: Maximum Collection + Multi-Source Backup/Recovery
def build_two_phase_database_and_backups(items, alive_channels, discovery_state):
    """
    Phase 1 (Maximum Collection): Stores all discovered streams in `all_discovered_streams` without deleting offline URLs.
    Phase 2 (Intelligent Verification & Backup Registry): Builds `active_channels` and `backup_and_recovery`
    lists, plus per-channel source status (`ACTIVE` / `OFFLINE`, `total_sources`, `active_sources`).
    """
    now_str = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())

    prev_discovered = discovery_state.get("all_discovered_streams") or {}
    if not isinstance(prev_discovered, dict):
        prev_discovered = {}

    alive_url_set = {
        clean_stream_url(c.get("url", "").split("|")[0].strip())
        for c in alive_channels
        if c.get("url")
    }

    for c in items:
        clean_u = clean_stream_url(c.get("url", "").split("|")[0].strip())
        if not clean_u:
            continue
        is_act = clean_u in alive_url_set or bool(c.get("alive"))
        prev_rec = prev_discovered.get(clean_u) or {}
        prev_discovered[clean_u] = {
            "name": c.get("name") or prev_rec.get("name") or "Unknown",
            "group": c.get("group") or prev_rec.get("group") or "Others",
            "source": c.get("source") or prev_rec.get("source") or "Unknown",
            "status": "ACTIVE" if is_act else "OFFLINE",
            "last_seen": now_str if is_act else prev_rec.get("last_seen", now_str),
            "last_checked": now_str,
        }

    if len(prev_discovered) > 15000:
        kept_keys = list(prev_discovered.keys())[-15000:]
        prev_discovered = {k: prev_discovered[k] for k in kept_keys}

    discovery_state["all_discovered_streams"] = prev_discovered

    channel_sources_map = defaultdict(list)
    seen_ch_url = defaultdict(set)

    for c in alive_channels:
        base_nm = re.sub(r"\s*\(Backup\s*\d+\)$", "", c.get("name", ""), flags=re.I).strip()
        ck = norm(base_nm) or base_nm.lower()
        clean_u = clean_stream_url(c.get("url", "").split("|")[0].strip())
        if not ck or not clean_u or clean_u in seen_ch_url[ck]:
            continue
        seen_ch_url[ck].add(clean_u)
        role = "Primary" if c.get("is_primary", True) else f"Backup {c.get('backup_index', 1)}"
        channel_sources_map[ck].append({
            "channel_name": base_nm,
            "role": role,
            "source": c.get("source", "Unknown"),
            "url": clean_u,
            "status": "ACTIVE",
            "quality_score": c.get("quality_score", 0.0),
        })

    for c in items:
        base_nm = re.sub(r"\s*\(Backup\s*\d+\)$", "", c.get("name", ""), flags=re.I).strip()
        ck = norm(base_nm) or base_nm.lower()
        clean_u = clean_stream_url(c.get("url", "").split("|")[0].strip())
        if not ck or not clean_u or clean_u in seen_ch_url[ck]:
            continue
        seen_ch_url[ck].add(clean_u)
        b_idx = len([x for x in channel_sources_map[ck] if x["role"] != "Primary"]) + 1
        channel_sources_map[ck].append({
            "channel_name": base_nm,
            "role": f"Backup {b_idx}",
            "source": c.get("source", "Unknown"),
            "url": clean_u,
            "status": "ACTIVE" if c.get("alive") else "OFFLINE",
            "quality_score": 0.0,
        })

    channel_source_summary = {}
    backup_and_recovery_list = []

    for ck, src_list in channel_sources_map.items():
        prim = [s for s in src_list if s["role"] == "Primary"]
        bkps = [s for s in src_list if s["role"] != "Primary"]
        if not prim and bkps:
            bkps[0]["role"] = "Primary"
            prim = [bkps[0]]
            bkps = bkps[1:]
        ordered = (prim[:1] + bkps[:25])
        for idx, item in enumerate(ordered):
            item["role"] = "Primary" if idx == 0 else f"Backup {idx}"
            if idx > 0 or item["status"] != "ACTIVE":
                backup_and_recovery_list.append(item)

        act_cnt = sum(1 for s in ordered if s["status"] == "ACTIVE")
        disp_name = ordered[0]["channel_name"] if ordered else ck
        channel_source_summary[disp_name] = {
            "total_sources": len(ordered),
            "active_sources": act_cnt,
            "sources": [
                {"slot": s["role"], "source": s["source"], "status": s["status"]}
                for s in ordered
            ],
        }

    discovery_state["backup_and_recovery"] = backup_and_recovery_list
    save_discovery_state(discovery_state)

    return {
        "all_discovered_count": len(prev_discovered),
        "active_channels_count": len(alive_channels),
        "backup_and_recovery_count": len(backup_and_recovery_list),
        "channel_source_summary": channel_source_summary,
    }


# ------------------------------------------------------------------ scrapers
def extract_ayna_stream_url(payload):
    if not isinstance(payload, dict):
        return ""
    rec = payload.get("record") if isinstance(payload.get("record"), dict) else payload
    if not isinstance(rec, dict):
        return ""
    for k in ("stream_url", "hls", "m3u8", "url", "play_url", "playback_url"):
        val = rec.get(k)
        if isinstance(val, str) and val.startswith("http"):
            return val
    streams = rec.get("streams")
    if isinstance(streams, list):
        for st in streams:
            if isinstance(st, dict):
                for k in ("url", "stream_url", "hls", "m3u8"):
                    val = st.get(k)
                    if isinstance(val, str) and val.startswith("http"):
                        return val
            elif isinstance(st, str) and st.startswith("http"):
                return st
    so = rec.get("stream")
    if isinstance(so, dict):
        for k in ("url", "stream_url", "hls", "m3u8"):
            val = so.get(k)
            if isinstance(val, str) and val.startswith("http"):
                return val
    elif isinstance(so, str) and so.startswith("http"):
        return so
    return ""


def scrape_aynaott():
    base = "https://web.aynaott.com"
    header_variants = [
        {
            "User-Agent": UA,
            "Accept": "application/json, text/plain, */*",
            "Origin": base,
            "Referer": f"{base}/",
            "X-Tenant-Id": "019dd92f-107c-7056-9e79-e5233f6e51d9",
            "Cache-Control": "no-cache",
        },
        {
            "User-Agent": UA,
            "Accept": "application/json, text/plain, */*",
            "Origin": base,
            "Referer": f"{base}/",
            "Cache-Control": "no-cache",
        },
    ]

    catalog, seen = [], set()
    active_h = header_variants[0]

    for h in header_variants:
        temp_cat, temp_seen = [], set()
        ok_any = False
        for page in range(1, 25):
            try:
                raw_txt = http_get(f"{base}/api/v5/catalog/contents?type=live-tvs&per_page=100&page={page}",
                                   headers=h, timeout=10)
                data = json.loads(raw_txt)
            except Exception as e:
                log(f"[AynaOTT] catalog page {page} error: {type(e).__name__}: {e}")
                break
            recs = (
                data.get("records")
                or data.get("data")
                or data.get("items")
                or (data.get("result", {}).get("records") if isinstance(data.get("result"), dict) else [])
                or []
            )
            if not recs:
                if page == 1:
                    log(f"[AynaOTT] page 1 empty/unexpected keys: {list(data.keys()) if isinstance(data, dict) else type(data).__name__}")
                break
            ok_any = True
            for r in recs:
                if not isinstance(r, dict):
                    continue
                s = str(r.get("slug") or r.get("id") or r.get("content_id") or "").strip()
                if s and s not in temp_seen:
                    temp_seen.add(s)
                    temp_cat.append(r)
            if len(recs) < 100:
                break
        if temp_cat:
            catalog = temp_cat
            seen = temp_seen
            active_h = h
            break
        if ok_any:
            break

    log(f"[AynaOTT] catalog: {len(catalog)}")
    if not catalog:
        return []

    sample_err = []

    def one(item):
        slug = str(item.get("slug") or item.get("id") or item.get("content_id") or "").strip()
        title = (item.get("title") or item.get("name") or slug).strip()
        direct_url = extract_ayna_stream_url(item)
        if direct_url:
            return {
                "name": title,
                "url": clean_stream_url(direct_url),
                "tvg_id": f"aynaott-{slug}",
                "group": "Others",
                "lang": "",
                "source": "AynaOTT"
            }
        if not slug:
            return None
        for ep in (f"{base}/api/v5/browse/live-tvs/{slug}", f"{base}/api/v5/contents/{slug}"):
            try:
                d = json.loads(http_get(ep, headers=active_h, timeout=6))
                url = extract_ayna_stream_url(d)
                if url:
                    return {
                        "name": title,
                        "url": clean_stream_url(url),
                        "tvg_id": f"aynaott-{slug}",
                        "group": "Others",
                        "lang": "",
                        "source": "AynaOTT"
                    }
            except Exception as e:
                if len(sample_err) < 3:
                    sample_err.append(f"{slug}: {type(e).__name__}: {e}")
        return None

    res = []
    with ThreadPoolExecutor(max_workers=25) as ex:
        for f in as_completed([ex.submit(one, i) for i in catalog]):
            r = f.result()
            if r:
                res.append(r)
    log(f"[AynaOTT] stream URL: {len(res)}")
    if not res and sample_err:
        log(f"[AynaOTT] sample browse errors: {sample_err}")
    return res


def format_jagobd_url(raw):
    if not raw:
        return ""
    raw = urllib.parse.unquote(str(raw)).replace("\\/", "/").split("#")[0].strip().strip("\'\"`")
    if raw.startswith("//"):
        raw = "https:" + raw
    try:
        parsed = urllib.parse.urlparse(raw)
        qs = urllib.parse.parse_qs(parsed.query)
        for qk in ("url", "src", "stream", "file", "hls", "m3u8", "play"):
            if qk in qs and qs[qk]:
                cand_q = urllib.parse.unquote(qs[qk][0]).strip()
                if ".m3u8" in cand_q or ".stream" in cand_q or cand_q.startswith("http"):
                    raw = cand_q
                    break
    except Exception:
        pass
    try:
        parts = [p for p in urllib.parse.urlparse(raw).path.lstrip("/").split("/") if p]
        if len(parts) >= 2 and any(x in raw.lower() for x in (".m3u8", ".stream")):
            return f"https://app24.jagobd.com.bd/{parts[0]}/{'/'.join(parts[1:])}"
    except Exception:
        pass
    clean = raw.split("|")[0]
    parts = [p for p in clean.split("/") if p]
    for i, p in enumerate(parts):
        if ".m3u8" in p or ".stream" in p:
            if i >= 2:
                return f"https://app24.jagobd.com.bd/{parts[i-1]}/{'/'.join(parts[i:])}"
            break
    return clean


def _unpack_js_eval(text_blob):
    """Unpacks Dean Edwards style `eval(function(p,a,c,k,e,d){...}('...',a,c,'...'.split('|')))` if present."""
    unpacked_chunks = []
    for p_str, a_str, c_str, k_str in re.findall(
            r"eval\(function\(p,a,c,k,e,[dr]\)\{.*?\}\(\s*[\x27\"](.*?)[\x27\"]\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*[\x27\"](.*?)[\x27\"]\.split\(\s*[\x27\"]\|[\x27\"]\s*\)",
            text_blob, re.S | re.I):
        try:
            words = k_str.split("|")
            base = int(a_str)
            count = int(c_str)
            if base <= 1 or count > 5000:
                continue

            def _to_base(num, b):
                chars = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
                if num == 0:
                    return "0"
                out_s = ""
                while num > 0:
                    out_s = chars[num % b] + out_s
                    num //= b
                return out_s

            sym_map = {}
            for idx in range(count - 1, -1, -1):
                tok = _to_base(idx, base)
                sym_map[tok] = words[idx] if idx < len(words) and words[idx] else tok

            def _sub_tok(m):
                return sym_map.get(m.group(0), m.group(0))

            decoded = re.sub(r"\b[0-9a-zA-Z]+\b", _sub_tok, p_str)
            unpacked_chunks.append(decoded)
        except Exception:
            pass
    return "\n".join(unpacked_chunks)


def extract_jagobd_streams_from_text(text_blob):
    found = []
    if not text_blob:
        return found

    unpacked = _unpack_js_eval(text_blob)
    combined = f"{text_blob}\n{unpacked}"

    unescaped = (
        urllib.parse.unquote(combined)
        .replace("\\/", "/")
        .replace("\\u0026", "&")
        .replace("&amp;", "&")
    )

    for _fn, arr in re.findall(
            r"function\s+\w+\s*\([^)]*\)\s*\{[^\}]*?return\s*\(?\s*\[([^\]]+)\]\s*\.join\(\s*[\x27\"`][^\x27\"`]*[\x27\"`]\s*\)\s*\)?",
            unescaped, re.S | re.I):
        val = "".join(x.strip().strip('\'"`') for x in arr.split(",")).strip()
        if ".m3u8" in val or ".stream" in val:
            found.append(val)

    for _key, m_val in re.findall(
            r"""(?:file|source|src|stream(?:_?url)?|hls|m3u8|data-src|data-stream|data-url|data-hls)\s*[:=]\s*[\x27\"`]((?:https?:)?//[^\x27\"`\s]+?(?:\.m3u8|\.stream)(?:[^\x27\"`\s]*)?)[\x27\"`]""",
            unescaped, re.I):
        found.append(m_val.strip())

    for m_url in re.findall(
            r"(?:https?:)?//[^\s\x27\"<>\`\\)]+?(?:\.m3u8|\.stream)(?:\?[^\s\x27\"<>\`\\)]*)?",
            unescaped, re.I):
        found.append(m_url.strip())

    for b64 in re.findall(r"[A-Za-z0-9+/=]{24,}", unescaped):
        try:
            import base64
            dec = base64.b64decode(b64 + "===", validate=False).decode("utf-8", errors="ignore")
            for sub_u in re.findall(r"(?:https?:)?//[^\s\x27\"<>\`\\)]+?(?:\.m3u8|\.stream)(?:\?[^\s\x27\"<>\`\\)]*)?", dec, re.I):
                found.append(sub_u.strip())
        except Exception:
            pass

    return list(dict.fromkeys(found))


def scrape_jagobd():
    cands = []
    home_headers = {
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,bn;q=0.8",
    }
    try:
        html = http_get("https://www.jagobd.com/", headers=home_headers, timeout=12, max_bytes=3_000_000)
        skip = [
            "/category", "/tag", "/contact", "/about", "/privacy", "/page", "/wp-", "/feed",
            "/disclaimer", "dmca", "terms", "advertise", "copyright", "author", "search"
        ]
        seen = set()
        for url, attrs, inner_html in re.findall(
                r"<a\s+[^>]*href=[\x27\"](https?://(?:www\.)?jagobd\.com/[^\x27\"#?]+)[\x27\"]([^>]*)>(.*?)</a>",
                html, re.S | re.I):
            content = f"{attrs} {inner_html}"
            url = url.rstrip("/")
            low_u = url.lower()
            if url in seen or any(x in low_u for x in skip):
                continue
            path_parts = [p for p in urllib.parse.urlparse(url).path.strip("/").split("/") if p]
            if not path_parts:
                continue
            seen.add(url)
            alt = re.search(r"alt=[\x27\"]([^\x27\"]+)[\x27\"]", content, re.I)
            ttl = re.search(r"title=[\x27\"]([^\x27\"]+)[\x27\"]", content, re.I)
            txt_only = re.sub(r"<[^>]+>", " ", content)
            txt_only = re.sub(r"\s+", " ", txt_only).strip()
            slug = path_parts[-1]
            raw = (
                (alt.group(1).strip() if alt and alt.group(1).strip() else "")
                or (ttl.group(1).strip() if ttl and ttl.group(1).strip() else "")
                or (txt_only if 2 <= len(txt_only) <= 45 else "")
                or slug
            ).strip()
            nm = re.sub(r"\s*(?:Live|Online|TV Live|Bangla TV|Live TV|Channel)\s*$", "", raw, flags=re.I).strip()
            nm = re.sub(r"[-_]+", " ", nm).strip().title()
            nm = re.sub(r"\bTv\b", "TV", nm)
            cands.append({
                "slug": slug,
                "url": url,
                "name": nm or slug.replace("-", " ").title(),
            })
    except Exception as e:
        log(f"[JagoBD] homepage error: {type(e).__name__}: {e}")
    log(f"[JagoBD] channel link: {len(cands)}")
    if not cands:
        return []

    sample_err = []

    def resolve(c):
        try:
            page = http_get(c["url"], headers=home_headers, timeout=8, max_bytes=2_000_000)
            streams = extract_jagobd_streams_from_text(page)

            iframes = re.findall(r"<(?:iframe|embed|source)[^>]*(?:src|data-src)=[\x27\"]([^\x27\"]+)[\x27\"]", page, re.I)
            for ifr in iframes:
                ifr_clean = ifr.replace("&amp;", "&").strip()
                if ifr_clean.startswith("//"):
                    ifr_clean = "https:" + ifr_clean
                elif ifr_clean.startswith("/"):
                    ifr_clean = urllib.parse.urljoin(c["url"], ifr_clean)
                if not ifr_clean.startswith("http"):
                    continue

                streams.extend(extract_jagobd_streams_from_text(ifr_clean))
                if streams:
                    break

                try:
                    eh = http_get(
                        ifr_clean,
                        headers={
                            "User-Agent": UA,
                            "Referer": c["url"],
                            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                        },
                        timeout=8,
                        max_bytes=2_000_000,
                    )
                    streams.extend(extract_jagobd_streams_from_text(eh))
                    if not streams:
                        for sub_ifr in re.findall(r"<(?:iframe|embed|source)[^>]*(?:src|data-src)=[\x27\"]([^\x27\"]+)[\x27\"]", eh, re.I)[:4]:
                            sub_u = sub_ifr.replace("&amp;", "&").strip()
                            if sub_u.startswith("//"):
                                sub_u = "https:" + sub_u
                            elif sub_u.startswith("/"):
                                sub_u = urllib.parse.urljoin(ifr_clean, sub_u)
                            if sub_u.startswith("http"):
                                streams.extend(extract_jagobd_streams_from_text(sub_u))
                                try:
                                    sub_eh = http_get(sub_u, headers={"User-Agent": UA, "Referer": ifr_clean}, timeout=6, max_bytes=1_000_000)
                                    streams.extend(extract_jagobd_streams_from_text(sub_eh))
                                except Exception:
                                    pass
                    if not streams:
                        for scr in re.findall(r"<script[^>]+src=[\x27\"]([^\x27\"]+)[\x27\"]", eh, re.I)[:10]:
                            scr_u = scr.replace("&amp;", "&").strip()
                            if scr_u.startswith("//"):
                                scr_u = "https:" + scr_u
                            elif scr_u.startswith("/"):
                                scr_u = urllib.parse.urljoin(ifr_clean, scr_u)
                            if scr_u.startswith("http"):
                                try:
                                    s_txt = http_get(scr_u, headers={"User-Agent": UA, "Referer": ifr_clean}, timeout=6, max_bytes=1_000_000)
                                    streams.extend(extract_jagobd_streams_from_text(s_txt))
                                except Exception:
                                    pass
                    if streams:
                        break
                except Exception as e:
                    if len(sample_err) < 4:
                        sample_err.append(f"{c['slug']}(iframe): {type(e).__name__}: {e}")

            streams = list(dict.fromkeys(streams))
            if streams:
                return {
                    "name": c["name"],
                    "url": format_jagobd_url(streams[0]),
                    "tvg_id": f"jagobd-{c['slug']}",
                    "group": "Others",
                    "lang": "",
                    "source": "JagoBD"
                }
        except Exception as e:
            if len(sample_err) < 4:
                sample_err.append(f"{c['slug']}: {type(e).__name__}: {e}")
        return None

    res = []
    with ThreadPoolExecutor(max_workers=JAGOBD_WORKERS) as ex:
        for f in as_completed([ex.submit(resolve, c) for c in cands]):
            r = f.result()
            if r:
                res.append(r)
    log(f"[JagoBD] stream URL: {len(res)}")
    if not res and sample_err:
        log(f"[JagoBD] sample resolve info: {sample_err}")
    return res


def scrape_discovered_and_global_feeds(checked_feed_urls, discovery_state=None, discovery_metrics=None):
    if discovery_state is None:
        discovery_state = load_discovery_state()
    if discovery_metrics is None:
        discovery_metrics = {}

    known_sources_set = set(discovery_state.get("known_sources", []))
    upstream_urls = [u for _, u in DIRECT_GLOBAL_FEEDS]
    bot_playlists = []

    if DISCOVERED_FILE.exists():
        try:
            data = json.loads(DISCOVERED_FILE.read_text(encoding="utf-8"))
            upstream_urls.extend(data.get("all_upstream_sources", []))
            bot_playlists.extend(data.get("all_bot_playlists", []))
        except Exception as e:
            log(f"[DiscoveredSources] JSON read error: {e}")

    upstream_urls.extend(discovery_state.get("known_sources", [])[-3000:])
    gh_new_feeds = discover_github_public_playlists(known_sources_set, discovery_state)
    if gh_new_feeds:
        log(f"[GitHubScanner] {len(gh_new_feeds)} ti notun public GitHub playlist URL discover hoyeche.")
        upstream_urls.extend(gh_new_feeds)

    try:
        health_map = json.loads(HEALTH_FILE.read_text(encoding="utf-8")) if HEALTH_FILE.exists() else {}
    except Exception:
        health_map = {}

    def _feed_priority(u):
        info = health_map.get(u, {})
        return (-int(info.get("last_hits", 0) or 0), int(info.get("fails", 0) or 0))

    always_keep = {u for _, u in DIRECT_GLOBAL_FEEDS}
    upstream_urls = sorted(
        [
            u for u in dict.fromkeys(upstream_urls)
            if u in always_keep or u in gh_new_feeds or health_map.get(u, {}).get("last_hits", 0) > 0 or health_map.get(u, {}).get("fails", 0) < 2
        ],
        key=_feed_priority,
    )
    bot_playlists = sorted(
        [
            p for p in dict.fromkeys(bot_playlists)
            if p in always_keep or health_map.get(p, {}).get("last_hits", 0) > 0 or health_map.get(p, {}).get("fails", 0) < 2
        ],
        key=_feed_priority,
    )

    log(f"[InternetSources] {len(upstream_urls)} ti active upstream/FAST/GitHub source o {len(bot_playlists)} ti active repo feed check kora hocche...")

    res = []
    recursive_discovered_feeds = set()
    rec_lock = threading.Lock()

    def extract_name_from_url(url):
        try:
            path = urllib.parse.urlparse(url).path
            parts = [p for p in path.split("/") if p]
            skip_words = {
                "index.m3u8", "playlist.m3u8", "master.m3u8", "live.m3u8",
                "chunklist.m3u8", "800.m3u8", "720p.m3u8", "1080p.m3u8",
                "480p.m3u8", "hls", "live", "stream", "streams", "tv",
                "preview", "tracks-v1a1", "mono.m3u8"
            }
            for p in reversed(parts):
                low = p.lower()
                if low in skip_words or low.isdigit():
                    continue
                if looks_like_random_id(p):
                    continue
                clean = re.sub(r"\.m3u8?$", "", p, flags=re.I)
                clean = re.sub(r"([a-z])([A-Z])", r"\1 \2", clean)
                clean = re.sub(r"[-_]+", " ", clean).strip()
                if len(clean) >= 3 and not clean.isdigit() and not looks_like_random_id(clean):
                    return clean.title()
        except Exception:
            pass
        return None

    def fetch_any_feed(u, depth=0):
        out = []
        src_label = detect_source_label(u)
        host = urllib.parse.urlparse(u).netloc.lower()
        if host in DEAD_HOSTS:
            return []
        try:
            txt = http_get(u, timeout=4, max_bytes=2_000_000)
            if "#EXTINF" in txt:
                chs = parse_m3u(txt, src_label)
                if len(chs) <= 4500:
                    for ch in chs:
                        ch["feed_url"] = u
                        sub_u = ch.get("url", "").split("|")[0].strip()
                        if depth == 0 and (sub_u.lower().endswith(".m3u") or "playlist" in sub_u.lower()) and sub_u != u:
                            with rec_lock:
                                if len(recursive_discovered_feeds) < 150:
                                    recursive_discovered_feeds.add(sub_u)
                    return chs
                return []
            links = re.findall(r'(https?://[^\s\' "<>]+?\.m3u8?(?:\?[^\s\' "<>]*)?)', txt, re.I)
            for lk in list(dict.fromkeys(links))[:40]:
                clean_lk = clean_stream_url(lk)
                if depth == 0 and (clean_lk.lower().endswith(".m3u") or "/raw/" in clean_lk.lower()):
                    with rec_lock:
                        if len(recursive_discovered_feeds) < 150:
                            recursive_discovered_feeds.add(clean_lk)
                    sub_chs = fetch_any_feed(clean_lk, depth=1)
                    if sub_chs:
                        out.extend(sub_chs)
                        continue
                ch_name = extract_name_from_url(clean_lk)
                if ch_name:
                    out.append({
                        "name": ch_name,
                        "url": clean_lk,
                        "tvg_id": "",
                        "group": "Others",
                        "lang": "",
                        "source": src_label,
                        "feed_url": u
                    })
        except urllib.error.URLError as e:
            msg = str(e.reason).lower()
            if "name or service not known" in msg or "errno -2" in msg or "errno 111" in msg:
                with DEAD_HOST_LOCK:
                    HOST_FAIL_COUNTS[host] += 1
                    if HOST_FAIL_COUNTS[host] >= 2:
                        DEAD_HOSTS.add(host)
        except Exception:
            pass
        return out

    all_urls = list(dict.fromkeys(upstream_urls + bot_playlists))
    checked_feed_urls.extend(all_urls)
    total_sources = len(all_urls)
    done_sources = 0
    with ThreadPoolExecutor(max_workers=FEED_DISCOVERY_WORKERS) as ex:
        futs = [ex.submit(fetch_any_feed, u) for u in all_urls]
        for f in as_completed(futs):
            res.extend(f.result())
            done_sources += 1
            if done_sources % 1000 == 0 or done_sources == total_sources:
                log(f"[InternetSources] progress: {done_sources}/{total_sources} source checked | {len(res)} channel paoa gese")

    new_rec_urls = [ru for ru in recursive_discovered_feeds if ru not in set(all_urls)]
    if new_rec_urls:
        log(f"[RecursiveDiscovery] {len(new_rec_urls)} ti nested playlist link scan kora hocche...")
        checked_feed_urls.extend(new_rec_urls)
        with ThreadPoolExecutor(max_workers=min(FEED_DISCOVERY_WORKERS, 40)) as ex:
            for f in as_completed([ex.submit(fetch_any_feed, ru, 1) for ru in new_rec_urls]):
                res.extend(f.result())

    all_discovered_now = set(all_urls) | set(new_rec_urls)

    known_repos_set = set(discovery_state.get("known_repositories", []))
    known_playlists_set = set(discovery_state.get("known_playlists", []))
    known_endpoints_set = set(discovery_state.get("known_endpoints", []))

    for u_item in all_discovered_now:
        low_u = u_item.lower()
        m_gh = re.match(r"https?://raw\.githubusercontent\.com/([^/]+/[^/]+)/", low_u)
        if m_gh:
            known_repos_set.add(m_gh.group(1))
        if ".m3u" in low_u or "playlist" in low_u:
            known_playlists_set.add(u_item)
        else:
            known_endpoints_set.add(u_item)

    discovery_state["known_repositories"] = list(known_repos_set)
    discovery_state["known_playlists"] = list(known_playlists_set)
    discovery_state["known_endpoints"] = list(known_endpoints_set)
    new_sources_today = len(all_discovered_now - known_sources_set)
    updated_known_sources = list(known_sources_set | all_discovered_now)
    discovery_state["known_sources"] = updated_known_sources
    discovery_metrics["total_sources_discovered"] = len(updated_known_sources)
    discovery_metrics["total_repositories_tracked"] = len(known_repos_set)
    discovery_metrics["total_playlists_tracked"] = len(known_playlists_set)
    discovery_metrics["total_endpoints_tracked"] = len(known_endpoints_set)
    discovery_metrics["new_sources_today"] = new_sources_today
    discovery_metrics["github_sources_found"] = len(gh_new_feeds)
    discovery_metrics["recursive_playlists_found"] = len(new_rec_urls)

    log(f"[InternetSources] mot {len(res)} ti candidate channel paoa gese (New sources today: +{new_sources_today})")
    return res
