"""Main engine: runs every source, merges, checks streams and writes the playlists.

Add a source: drop a .py file into sources/ with one line like
    # ENGINE: {"output": "playlists/name.m3u", "priority": 100, "timeout": 10}
Optional keys: "group" ("build" or "discovery"), "data" (files to commit), "args".
"""
from __future__ import annotations

import argparse
import csv
import functools
import hashlib
import io
import json
import os
import subprocess
import sys
import re
import time
import unicodedata
import urllib.error
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

UA = "Mozilla/5.0"
EXTINF_RE = re.compile(r"^#EXTINF", re.IGNORECASE)
ATTR_RE = re.compile(r'\s+[a-zA-Z0-9_-]+="[^"]*"')


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


import learning

ROOT = Path(__file__).resolve().parents[1]  # repo root
BLOCKED_HOSTS = ("jagobd.com", "jagobd.com.bd")  # links from these never enter the playlists
# Host rules for custom channels (smaller = preferred). AynaOTT is 10, other sources 40 and up.
LEARNED_FROM = 40  # sources with this priority or higher are reordered by what was learned
HOST_PRIORITY = (
    (re.compile(r"(^|\.)gpcdn\.net$"), 20),
    (re.compile(r"(^|\.)yuppcdn\.net$|^yupp[\w-]*\.akamaized\.net$"), 30),  # YuppTV
)
ENGINE_RE = re.compile(r"^# ENGINE: (\{.*\})\s*$", re.MULTILINE)
BUILD_LIMIT_MIN = 105  # keep below the workflow job timeout (120)
DEAD_CACHE = Path("data/dead_links.json")
MISSING_REPORT = Path("data/missing_custom.txt")  # custom channels with no working link
DEAD_RETRY_HOURS = 24  # a dead link is skipped this long, leaving time for new ones
MAX_CHECK_MIN = 70


def load_sources() -> list[dict]:
    """Every sources/*.py with an '# ENGINE: {...}' line is a source. Nothing else to register."""
    found = []
    for path in sorted((ROOT / "sources").glob("*.py")):
        match = ENGINE_RE.search(path.read_text(encoding="utf-8", errors="ignore"))
        if not match:
            continue
        try:
            conf = json.loads(match.group(1))
            found.append({
                "script": path,
                "group": conf.get("group", "build"),
                "output": Path(conf["output"]),
                "data": conf.get("data", []),
                "args": conf.get("args", []),
                "priority": int(conf.get("priority", 100)),
                "timeout": float(conf.get("timeout", 10)),
            })
        except (ValueError, KeyError, TypeError) as exc:
            print(f"[ENGINE] bad ENGINE line in {path.name}: {exc}")
    return found


def run_sources(group: str) -> None:
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join([str(ROOT), str(ROOT / "sources"), env.get("PYTHONPATH", "")])
    memory = learning.load()
    for src in load_sources():
        if src["group"] != group:
            continue
        name, stem = src["script"].name, src["script"].stem
        if not learning.should_run(memory, stem):
            print(f"[LEARN] {name}: nothing working lately, skipping this run", flush=True)
            continue
        previous, started, code = learning.snapshot(src["output"]), time.monotonic(), None
        print(f"[ENGINE] running {name}", flush=True)
        try:
            code = subprocess.run(
                [sys.executable, str(src["script"]), *map(str, src["args"])],
                env=env, timeout=src["timeout"] * 60,
            ).returncode
            print(f"[ENGINE] {name} exit={code}", flush=True)
        except subprocess.TimeoutExpired:
            print(f"[ENGINE] {name} timed out after {src['timeout']:g} min", flush=True)
        learning.finish_run(memory, stem, src["output"], previous, code == 0, time.monotonic() - started)
    learning.save(memory)


def resolve_rebase_conflicts() -> bool:
    """A file deleted on GitHub during the run stays deleted; otherwise keep this run's copy."""
    def run(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-c", "core.editor=true", "-c", "core.quotePath=false", *args],
                              capture_output=True, text=True)

    stages: dict[str, set[str]] = {}
    for line in run("ls-files", "-u").stdout.splitlines():
        info, path = line.split("\t", 1)
        stages.setdefault(path, set()).add(info.split()[2])
    if not stages:
        return False
    for path, present in stages.items():
        # During a rebase, stage 2 is GitHub's copy and stage 3 is this run's.
        if "2" in present and "3" in present:
            run("checkout", "--theirs", "--", path)
            run("add", "-f", "--", path)
        else:
            print(f"[ENGINE] {path} was deleted on one side; keeping it deleted")
            run("rm", "-f", "-q", "--", path)
    if run("diff", "--cached", "--quiet").returncode == 0:
        return run("rebase", "--skip").returncode == 0
    return run("rebase", "--continue").returncode == 0


def commit(group: str) -> int:
    """Commit what this group produced, then push (this run's copy wins on conflicts)."""
    paths = []
    for src in load_sources():
        if src["group"] == group:
            paths += [str(src["output"]), *src["data"]]
    if group == "build":
        paths += ["master_playlist.m3u", "clean_playlist.m3u", "custom_playlist.m3u",
                  "playlists/checked_playlist.m3u", str(DEAD_CACHE), str(MISSING_REPORT)]
    paths.append(str(learning.STORE))
    if group == "build":
        paths.append(str(learning.REPORT))
    paths = [p for p in paths if Path(p).exists()]

    def git(*args: str) -> int:
        return subprocess.run(["git", *args]).returncode

    git("config", "user.name", "github-actions[bot]")
    git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    if not paths or git("add", "-f", "--", *paths) != 0:
        return 1 if paths else 0
    if git("diff", "--cached", "--quiet") == 0:
        print("[ENGINE] nothing to commit")
        return 0
    if git("commit", "-m", f"chore: update {group} playlists [skip ci]") != 0:
        return 1
    branch = os.getenv("GITHUB_REF_NAME", "main")
    for attempt in range(1, 6):
        pulled = git("pull", "--rebase", "--autostash", "-X", "theirs", "origin", branch) == 0
        if pulled or resolve_rebase_conflicts():
            if git("push", "origin", f"HEAD:{branch}") == 0:
                return 0
        else:
            git("rebase", "--abort")
        time.sleep(attempt * 3)
    print("[ENGINE] push failed after 5 attempts")
    return 1


def clean_stream_url(raw_url: str) -> str:
    """Remove pipe header suffixes; keep query auth tokens."""
    url = (raw_url or "").strip().replace("\\/", "/")
    if "|" in url:
        url = url.split("|", 1)[0].strip()
    return url.strip()


def _parse_kv_headers(raw_spec: str) -> dict[str, str]:
    found: dict[str, str] = {}
    mapping = {
        "user-agent": "User-Agent",
        "http-user-agent": "User-Agent",
        "referrer": "Referer",
        "referer": "Referer",
        "http-referrer": "Referer",
        "origin": "Origin",
        "http-origin": "Origin",
    }
    for part in raw_spec.split("&"):
        if "=" not in part:
            continue
        k, v = part.split("=", 1)
        header_name = mapping.get(k.strip().lower())
        if header_name and v.strip():
            found[header_name] = v.strip()
    return found


def parse_m3u_entries(path: Path, source_tag: str) -> list[tuple[str, str, str]]:
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    entries: list[tuple[str, str, str]] = []
    pending_extinf: str | None = None
    pending_props: list[str] = []

    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#EXTM3U"):
            continue
        if EXTINF_RE.match(line):
            pending_extinf = line
            pending_props = []
            continue
        if line.startswith("#"):
            pending_props.append(line)
            continue

        pipe_extra = line.partition("|")[2]
        url = clean_stream_url(line)
        if not url.lower().startswith(("http://", "https://")):
            pending_extinf = None
            pending_props = []
            continue

        if pipe_extra:
            parsed_pipe = _parse_kv_headers(pipe_extra)
            vlc_map = {
                "Referer": "http-referrer",
                "User-Agent": "http-user-agent",
                "Origin": "http-origin",
            }
            for h_key, h_val in parsed_pipe.items():
                opt_name = vlc_map.get(h_key)
                if opt_name and not any(p.startswith(f"#EXTVLCOPT:{opt_name}=") for p in pending_props):
                    pending_props.append(f"#EXTVLCOPT:{opt_name}={h_val}")

        extinf = pending_extinf or f'#EXTINF:-1 group-title="{source_tag}",{source_tag}'
        if "group-title=" not in extinf:
            if "," in extinf:
                prefix, suffix = extinf.split(",", 1)
                extinf = f'{prefix} group-title="{source_tag}",{suffix}'
            else:
                extinf = f'{extinf} group-title="{source_tag}"'

        meta_block = "\n".join([extinf, *pending_props])
        entries.append((url, meta_block, source_tag))
        pending_extinf = None
        pending_props = []

    return entries


def key(url: str) -> str:
    """Ignore scheme/host case and default port; preserve path and query."""
    p = urlsplit(clean_stream_url(url))
    scheme = p.scheme.lower()
    host = p.netloc.lower()
    if scheme == "http" and host.endswith(":80"):
        host = host[:-3]
    elif scheme == "https" and host.endswith(":443"):
        host = host[:-4]
    return urlunsplit((scheme, host, p.path, p.query, ""))


def headers_for(meta: list[str], raw_url: str) -> dict[str, str]:
    h = {"User-Agent": UA}
    for m in meta:
        if m.startswith("#EXTVLCOPT:"):
            spec = m.split(":", 1)[1].strip()
            h.update(_parse_kv_headers(spec))
    if "|" in raw_url:
        h.update(_parse_kv_headers(raw_url.split("|", 1)[1]))
    return h


def fetch(url: str, headers: dict[str, str], timeout: float, max_redirects: int = 4) -> tuple[str, bytes]:
    current_url = clean_stream_url(url)
    opener = urllib.request.build_opener(_NoRedirectHandler())

    for _ in range(max_redirects + 1):
        scheme = urlsplit(current_url).scheme.lower()
        if scheme not in ("http", "https"):
            raise ValueError(f"Unsupported URL scheme: {scheme}")
        req = urllib.request.Request(current_url, headers=headers)
        try:
            with opener.open(req, timeout=timeout) as r:
                kind = (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
                if kind in ("audio/mpeg", "audio/aac", "audio/aacp", "audio/ogg"):
                    raise ValueError("audio only")
                first = r.read(4096)
                if first[:1] == b"G":  # MPEG-TS: read enough to find the stream table
                    first += r.read(60_000)
                if first.lstrip().startswith(b"#EXTM3U"):
                    first += r.read(250_000)
                return r.geturl(), first
        except urllib.error.HTTPError as err:
            if err.code in (301, 302, 303, 307, 308):
                location = err.headers.get("Location")
                err.close()
                if not location:
                    raise
                current_url = urljoin(current_url, location.strip())
                continue
            err.close()
            raise
    raise ValueError("Too many redirects")


VIDEO_CODECS = re.compile(r"avc|hvc1|hev1|vp0?[89]|av01|dvh|mp4v")
TS_VIDEO = {0x01, 0x02, 0x10, 0x1B, 0x20, 0x24, 0x42, 0xD1, 0xEA}
TS_AUDIO = {0x03, 0x04, 0x0F, 0x11, 0x81, 0x87}


def media_has_video(data: bytes) -> bool | None:
    """True/False for video/audio-only media; None when it cannot be told."""
    if data.startswith((b"ID3", b"\xff\xf1", b"\xff\xf9", b"\xff\xfb", b"\xff\xf3")):
        return False  # raw AAC or MP3
    if len(data) < 376 or data[0] != 0x47 or data[188] != 0x47:
        return None
    pmt_pids: set[int] = set()
    for i in range(0, len(data) - 187, 188):
        packet = data[i:i + 188]
        if packet[0] != 0x47 or not packet[1] & 0x40:  # only packets that start a table
            continue
        pid = ((packet[1] & 0x1F) << 8) | packet[2]
        if pid and pid not in pmt_pids:
            continue
        start = 4 + (1 + packet[4] if packet[3] & 0x20 else 0)  # skip adaptation field
        if start >= 188:
            continue
        table = packet[start + 1 + packet[start]:]
        if len(table) < 12:
            continue
        end = min(len(table), 3 + (((table[1] & 0x0F) << 8) | table[2]) - 4)
        if pid == 0:
            for j in range(8, end - 3, 4):
                if table[j] or table[j + 1]:
                    pmt_pids.add(((table[j + 2] & 0x1F) << 8) | table[j + 3])
            continue
        types, j = set(), 12 + (((table[10] & 0x0F) << 8) | table[11])
        while j + 5 <= end:
            types.add(table[j])
            j += 5 + (((table[j + 3] & 0x0F) << 8) | table[j + 4])
        if types & TS_VIDEO:
            return True
        return False if types and types <= TS_AUDIO | {0x15, 0x86} else None
    return None


def master_video(lines: list[str]) -> tuple[bool, str | None]:
    """(audio_only, variant to probe) for a master playlist."""
    variants = []
    for i, line in enumerate(lines):
        if line.startswith("#EXT-X-STREAM-INF"):
            uri = next((x for x in lines[i + 1:] if x and not x.startswith("#")), None)
            if uri:
                codecs = re.search(r'CODECS="([^"]*)"', line)
                video = "RESOLUTION=" in line or bool(codecs and VIDEO_CODECS.search(codecs.group(1)))
                variants.append((video, bool(codecs), uri))
    for video, _, uri in variants:
        if video:
            return False, uri
    audio_only = bool(variants) and all(has_codecs for _, has_codecs, _ in variants)
    return audio_only, variants[0][2] if variants else None


def alive(item: tuple[list[str], str], timeout: float = 6) -> bool:
    """True when the stream answers and is not audio only."""
    meta, url = item
    try:
        target, headers = clean_stream_url(url), headers_for(meta, url)
        for _ in range(3):  # master -> variant -> segment
            final, body = fetch(target, headers, timeout)
            head = body.lstrip()[:200].lower()
            if not head.startswith(b"#extm3u"):
                if not head or head.startswith((b"<!doctype", b"<html", b"{")):
                    return False
                return media_has_video(body) is not False
            lines = [x.strip() for x in body.decode("utf-8", errors="ignore").splitlines()]
            uris = [x for x in lines if x and not x.startswith("#")]
            if not uris:
                return False
            if b"#EXT-X-STREAM-INF" in body:
                audio_only, variant = master_video(lines)
                if audio_only:
                    return False
                target = urljoin(final, variant or uris[0])
            else:
                target = urljoin(final, uris[-1])
        return media_has_video(fetch(target, headers, timeout)[1]) is not False
    except Exception:
        return False


def write_atomic(target: Path, content: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(f".{target.name}.{time.time_ns()}.tmp")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(target)


def save_channels(path: str, items: list[dict]) -> None:
    """Save scraper results as an M3U playlist; keep previous file if empty."""
    if not items:
        return
    lines = ["#EXTM3U"]
    for it in items:
        cleaned = clean_stream_url(it.get("url") or "")
        if not cleaned.lower().startswith(("http://", "https://")):
            continue
        group = (it.get("group") or "Unsorted").replace('"', "'")
        name = (it.get("name") or "Unknown").replace("\r", " ").replace("\n", " ").strip()
        tvg_id = (it.get("tvg_id") or "").replace('"', "").strip()
        tvg = f'tvg-id="{tvg_id}" ' if tvg_id else ""
        lines.append(f'#EXTINF:-1 {tvg}group-title="{group}",{name}')
        for field, opt in (("referer", "http-referrer"), ("user_agent", "http-user-agent")):
            val = (it.get(field) or "").strip()
            if val:
                lines.append(f"#EXTVLCOPT:{opt}={val}")
        lines.append(cleaned)
    if len(lines) > 1:
        write_atomic(Path(path), "\n".join(lines) + "\n")


def channel_key(name: str) -> str:
    """Normalize channel names by removing quality tags and brackets."""
    cleaned = re.sub(
        r"\[.*?\]|\(.*?\)|\b(?:fhd|uhd|hd|sd|4k|\d{3,4}p)\b",
        " ",
        (name or "").lower(),
    )
    return "".join(c for c in cleaned if unicodedata.category(c)[0] in "LMN")


def entry_name(block: str) -> str:
    """Return clean channel name or empty string if generic/domain-only."""
    parts = block.split("\n")
    meta = parts[0]
    url = parts[-1]
    cleaned_meta = ATTR_RE.sub("", meta)
    name = cleaned_meta.partition(",")[2].strip()
    host = (urlsplit(clean_stream_url(url)).hostname or "").lower()
    if not name or name.lower() == "unknown" or (host and host in name.lower()):
        return ""
    return name


def custom_names(path: Path = Path("custom_channels.txt")) -> list[str]:
    if not path.exists():
        return []
    lines = [line.strip() for line in path.read_text(encoding="utf-8-sig", errors="ignore").splitlines()]
    return [line.split("|", 1)[0].strip() for line in lines
            if line and not line.startswith("#") and not line.lower().startswith("category:")]


def pinned_links(path: Path = Path("custom_channels.txt")) -> dict[str, tuple[str, str]]:
    """{name key: (name, url)} for lines written as 'Channel Name | http://link'."""
    if not path.exists():
        return {}
    pinned = {}
    for line in path.read_text(encoding="utf-8-sig", errors="ignore").splitlines():
        name, _, url = (part.strip() for part in line.partition("|"))
        if name and not name.startswith("#") and url.lower().startswith(("http://", "https://")):
            pinned[channel_key(name)] = (name, url)
    return pinned


def selected_categories(path: Path = Path("custom_channels.txt")) -> set[str]:
    """Categories named on 'category: X' lines; every category if there is no such line."""
    if not path.exists():
        return set(CATEGORY_ORDER)
    lines = [line.strip().lower() for line in path.read_text(encoding="utf-8-sig", errors="ignore").splitlines()]
    named = {line.partition(":")[2].strip() for line in lines if line.startswith("category:")}
    return {c for c in CATEGORY_ORDER if c.lower() in named} if named else set(CATEGORY_ORDER)


# ---- Categories: edit these lists to move or add channels ------------------------
LANGUAGES = ("Hindi", "English", "Kolkata")
KINDS = ("Movies", "Music", "Sports", "Cartoon")
# Playlist order after your custom list: Bangladesh, then type by type (Hindi, English, Kolkata).
# "Bangladesh" holds every Bangladeshi channel, whatever its type.
CATEGORY_ORDER = ["Bangladesh"] + [f"{lang} {kind}" for kind in KINDS for lang in LANGUAGES]
CATEGORY_ORDER.append("Documentary")  # one group for all languages
HIDDEN = re.compile(r"geo[\s_-]?block|\bads?[\s_-]?only\b", re.IGNORECASE)  # left out of the playlists
CUSTOM_GROUP = "My Channels"  # group shown for custom_channels.txt entries

# Your corrections win over everything: "channel name": "Bangladesh" (or None to exclude).
OVERRIDES: dict[str, str | None] = {
    # foreign channels that share a name with a Bangladeshi one
    "RTV Rwanda": None, "TR: NTV HD": None, "АВТО 24": None, "IL: Channel 24": None,
    "IL: Health Channel HD": None, "AM: BunTV HD": None, "AM: JanTV": None,
}

# iptv-org's channel database: the language and type of each channel.
DATABASE = "https://raw.githubusercontent.com/iptv-org/database/master/data/"
LANGUAGE_CODES = {"ben": "Kolkata", "hin": "Hindi", "eng": "English"}
COUNTRY_ORDER = ("BD", "IN", "US", "UK", "CA", "AU")  # which namesake wins

# Scripts that are never Bangla, Hindi or English (Cyrillic, Arabic, Thai, Korean, Japanese, Chinese).
FOREIGN_SCRIPT = re.compile("[\u0400-\u04ff\u0600-\u06ff\u0e00-\u0e7f\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")

# Only for channels the database does not know.
KNOWN_CHANNELS = {
    "Kolkata Movies": r"jalsha movies|zee bangla cinema|colors bangla cinema|ruposhi bangla",
    "Kolkata Music": r"sangeet bangla",
    "Bangladesh": r"btv|bangladesh television|sangsad|atn (bangla|news)|channel (i|9|24)|ntv|rtv|ekushey"
                  r"|etv bangla|boishakhi|banglavision|bangla ?vision|desh tv|my tv|mohona|bijoy|somoy"
                  r"|independent (tv|television)|maasranga|gazi tv|gtv|ekattor|71 tv|asian tv|sa tv"
                  r"|ananda tv|gaan bangla|jamuna|deepto|dbc|news ?24|duronto|nagorik|bangla tv|t sports"
                  r"|ekhon tv|nexus tv|global tv",
    "Hindi Movies": r"zee cinema|zee action|zee bollywood|zee classic|sony max|sony wah|star gold"
                    r"|and pictures?|colors cineplex|b4u movies|b4u kadak",
    "Hindi Music": r"9xm|9x jalwa|b4u music|mtv beats|mastiii?|zoom tv|zing",
    "Hindi Sports": r"star sports [123] hindi|star sports hindi|sony sports ten 3|sony ten 3",
    "Hindi Cartoon": r"pogo|hungama|super hungama|nick sonic|sonic(?! the)|nick hindi|sony yay|disney channel india",
    "English Movies": r"star movies|sony pix|hbo|cinemax|movies now|mnx|romedy now|mn plus",
    "English Music": r"mtv hits|vh1|trace urban|clubland",
    "English Sports": r"star sports select|sony sports ten [125]|sony ten [125]|willow"
                      r"|sky sports|tnt sports|bein sports english|euro ?sport",
    "English Cartoon": r"cartoon network|disney (junior|xd)|nickelodeon|nick jr|boomerang|cbeebies",
}
KIND_WORDS = {
    "Cartoon": r"cartoons?|kids|animation|toons?",
    "Sports": r"sports?|cricket|football",
    "Movies": r"movies?|cinema|films?",
    "Music": r"music|sangeet|songs",
}
# Other languages: never guess Bangla, Hindi or English for these.
OTHER_LANGUAGE = (r"tamil|telugu|kannada|malayalam|marathi|punjabi|bhojpuri|gujarati|odia|urdu|arabic"
                  r"|espanol|español|latino|french|francais|deutsch|italia|turk|russian|persian|hindko"
                  r"|latin america|brazil|brasil|czech|poland|polska|hungary|germany|italy|romania|russia|vietnam"
                  r"|arabia|franco|franc[e]|spain|portugal|cee|mundi|canzoni|oman")


def _download_csv(name: str) -> list[dict]:
    req = urllib.request.Request(DATABASE + name, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as response:
        return list(csv.DictReader(io.StringIO(response.read().decode("utf-8"))))


@functools.lru_cache(maxsize=1)
def channel_database() -> tuple[dict, dict, dict, dict]:
    """({tvg-id: category}, {name key: category}, {tvg-id: keep?}, {name key: keep?}).

    Category None means known, but not one of ours. "keep" is True for Bangla, Hindi,
    English and Bangladeshi channels.
    """
    try:
        channels, feeds = _download_csv("channels.csv"), _download_csv("feeds.csv")
    except (OSError, ValueError, csv.Error) as exc:
        print(f"[CATEGORY] channel database unavailable ({type(exc).__name__}); using name rules")
        return {}, {}, {}, {}

    def category(kinds: set[str], languages: str, country: str) -> str | None:
        if country == "BD":
            return "Bangladesh"
        kind = next((k for code, k in (("sports", "Sports"), ("movies", "Movies"), ("music", "Music"),
                                       ("animation", "Cartoon"), ("kids", "Cartoon")) if code in kinds), None)
        lang = next((LANGUAGE_CODES[c] for c in languages.split(";") if c in LANGUAGE_CODES), None)
        if not kind and "documentary" in kinds and lang:
            return "Documentary"
        if lang == "Kolkata" and country != "IN":
            return None
        return f"{lang} {kind}" if kind and lang else None

    kinds_of = {c["id"]: set(c["categories"].split(";")) for c in channels}
    country_of = {c["id"]: c["country"] for c in channels}
    def keep(languages: str, country: str) -> bool:
        return country == "BD" or bool(LANGUAGE_CODES.keys() & set(languages.split(";")))

    by_id: dict[str, str | None] = {}
    keep_id: dict[str, bool] = {}
    keep_name: dict[str, bool] = {}
    main_language: dict[str, str] = {}
    for feed in feeds:
        cid = feed["channel"]
        by_id[f"{cid}@{feed['id']}".lower()] = category(
            kinds_of.get(cid, set()), feed["languages"], country_of.get(cid, ""))
        keep_id[f"{cid}@{feed['id']}".lower()] = keep(feed["languages"], country_of.get(cid, ""))
        if feed["is_main"] == "TRUE":
            main_language[cid] = feed["languages"]

    def preference(c: dict) -> tuple[bool, int]:
        country = c["country"]
        return bool(c["closed"]), (COUNTRY_ORDER.index(country) if country in COUNTRY_ORDER else 99)

    by_name: dict[str, str | None] = {}
    for c in sorted(channels, key=preference):
        if c.get("is_nsfw") == "TRUE":
            continue
        result = category(kinds_of[c["id"]], main_language.get(c["id"], ""), c["country"])
        by_id[c["id"].lower()] = result
        wanted = keep(main_language.get(c["id"], ""), c["country"])
        keep_id[c["id"].lower()] = wanted
        for alias in [c["name"], *c["alt_names"].split(";")]:
            if len(k := channel_key(alias)) >= 3:
                by_name.setdefault(k, result)
                keep_name.setdefault(k, wanted)
    # Feed names such as "DW English" are channels of their own in playlists.
    name_of = {c["id"]: c["name"] for c in channels}
    for feed in feeds:
        if feed["name"] in ("English", "Hindi", "Bangla", "Bengali") and feed["channel"] in name_of:
            keep_name.setdefault(channel_key(f"{name_of[feed['channel']]} {feed['name']}"),
                                 keep(feed["languages"], country_of.get(feed["channel"], "")))
    print(f"[CATEGORY] channel database: {len(channels)} channels")
    return by_id, by_name, keep_id, keep_name


# Bangladeshi channels whose names do not say "Bangla". The whole name must match.
BD_NAMES = re.compile(
    r"(?:atn|atn news|btv(?: ctg| national| world| news)?|sangsad|channel (?:i|1|9|16|24|s)|ntv|rtv"
    r"|ekushey|boishakhi|desh|my|mohona|bijoy|somoy(?: news)?|independent|maasranga|gazi|gtv|ekattor"
    r"|71|asian|sa|ananda|jamuna|deepto|dbc(?: news)?|news ?24(?: bd)?|duronto|nagorik|t sports|ekhon"
    r"|nexus|global|deshi|rajdhani|matribhumi|news ?21|nrb|green)(?: tv)?")


def is_bangla(block: str) -> bool:
    """True only for Bangladeshi or Bangla-language channels, not foreign namesakes."""
    info = block.split("\n")[0]
    name = entry_name(block).lower()
    if re.search(r"bangla|bengali|বাংলা", name) or re.search(r'tvg-id="[^"]*\.bd\b', info):
        return True
    if re.match(r"\s*bd\s*[:|]", name):
        return True
    if re.match(r"\s*[a-z]{2,3}\s*:", name) or re.search(r'tvg-id="[^"]*\.(?!bd\b)[a-z]{2}(?:@|")', info):
        return False
    plain = re.sub(r"\[.*?\]|\(.*?\)|\b(?:fhd|uhd|hd|sd|4k|\d{3,4}p)\b", " ", name)
    return bool(BD_NAMES.fullmatch(" ".join(plain.split())))


def categorize(block: str) -> str | None:
    """Like guess_category, but "Bangladesh" is only for Bangladeshi or Bangla channels."""
    category = guess_category(block)
    if category == "Bangladesh" and not is_bangla(block):
        name = channel_key(entry_name(block))
        if not any(channel_key(k) == name and v == "Bangladesh" for k, v in OVERRIDES.items()):
            return None
    return category


def guess_category(block: str) -> str | None:
    """Return one of CATEGORY_ORDER, or None when the language or type is unclear."""
    info = block.split("\n")[0]
    words = lambda text: " ".join(re.sub(r"[^\w\u0980-\u09ff]+", " ", text.lower()).split())
    name = words(entry_name(block).replace("&", " and "))
    group_match = re.search(r'group-title="([^"]*)"', info)
    group = words(group_match.group(1)) if group_match else ""
    text = f"{name} {group}"
    has = lambda pattern, where: re.search(rf"\b(?:{pattern})\b", where)
    if not name:
        return None
    k = channel_key(entry_name(block))
    for wanted, category in OVERRIDES.items():
        if channel_key(wanted) == k:
            return category

    by_id, by_name, _, _ = channel_database()
    tvg = re.search(r'tvg-id="([^"]+)"', info)
    if tvg:
        for candidate in (tvg.group(1).lower(), tvg.group(1).lower().split("@")[0]):
            if candidate in by_id:
                return by_id[candidate]
    if k in by_name:
        return by_name[k]
    if has(OTHER_LANGUAGE, text):
        return None
    for category, pattern in KNOWN_CHANNELS.items():
        if has(pattern, name):
            return category

    if re.search(r'tvg-id="[^"]*\.bd\b', info) or has(r"bangladesh|বাংলা", text) or has("bangla channel", group):
        return "Bangladesh"

    # The name is more reliable than the group, so look there first.
    kind = next((k for k, p in KIND_WORDS.items() if has(p, name)), None) or next(
        (k for k, p in KIND_WORDS.items() if has(p, group)), None)
    if has(r"bangla|bengali|kolkata", text):
        if has(r"zee|star|colors|jalsha|ruposhi|sony aath|enter ?10|kolkata", name):
            return f"Kolkata {kind}" if kind else None
        return "Bangladesh"
    if not kind:
        return "Documentary" if has(r"documentary|documentaries", text) else None
    if has(r"hindi|bollywood", text):
        return f"Hindi {kind}"
    if has(r"english", text) or re.search(r'tvg-id="[^"]*\.(?:us|uk|ca|au)\b', info):
        return f"English {kind}"
    return None


def name_variants(name: str) -> list[str]:
    """Spellings to look up: 'BD: Somoy TV HD' -> somoytv, somoy."""
    plain = re.sub(r"^\s*[A-Za-z]{2}\s*[:|\u2013-]\s+", "", name)
    found = []
    for k in (channel_key(name), channel_key(plain)):
        found += [k, k[:-2] if k.endswith("tv") else k + "tv"]
    return [k for k in found if len(k) >= 3]


def is_real_channel(block: str, wanted: set[str]) -> bool:
    """True for your own list, and for known Bangla, Hindi, English or Bangladeshi channels."""
    name = entry_name(block)
    if not name:
        return False
    k = channel_key(name)
    if k in wanted or any(channel_key(n) == k and v for n, v in OVERRIDES.items()):
        return True
    words = " ".join(re.sub(r"[^\w\u0980-\u09ff]+", " ", name.lower()).split())
    says_ours = re.search(r"\b(?:english|hindi|bangla|bengali)\b", words)
    if FOREIGN_SCRIPT.search(name) or (not says_ours and re.search(rf"\b(?:{OTHER_LANGUAGE})\b", words)):
        return False
    _, _, keep_id, keep_name = channel_database()
    tvg = re.search(r'tvg-id="([^"]+)"', block.split("\n")[0])
    if tvg:
        for candidate in (tvg.group(1).lower(), tvg.group(1).lower().split("@")[0]):
            if candidate in keep_id:
                return keep_id[candidate]
    for variant in name_variants(name):
        if variant in keep_name:
            return keep_name[variant]
    # Bangladeshi channels the database spells differently.
    return bool(re.search(rf"\b(?:{KNOWN_CHANNELS['Bangladesh']})\b", words))


def set_group(block: str, group: str) -> str:
    info, newline, rest = block.partition("\n")
    if 'group-title="' in info:
        info = re.sub(r'group-title="[^"]*"', f'group-title="{group}"', info)
    else:
        info = re.sub(r"^(#EXTINF:\s*-?[\d.]+)", rf'\1 group-title="{group}"', info)
    return info + newline + rest


def apply_category(block: str) -> str:
    category = categorize(block)
    if category:
        return set_group(block, category)
    # A source's own "Bangladesh" group is not trusted either.
    if re.search(r'group-title="[^"]*bangla[^"]*"', block.split("\n")[0], re.IGNORECASE) and not is_bangla(block):
        return set_group(block, "Others")
    return block


def category_sort_key(block: str) -> tuple[int, str]:
    category = categorize(block)
    rank = CATEGORY_ORDER.index(category) if category else len(CATEGORY_ORDER)
    return rank, entry_name(block).lower()


def custom_source_rank():
    """Rank a custom-channel link by its source's priority, or by HOST_PRIORITY."""
    priorities: dict[str, float] = {}
    memory = learning.load()
    for src in load_sources():
        priority = src["priority"]
        if priority >= LEARNED_FROM:  # fixed favourites stay; the rest are ordered by success rate
            priority = LEARNED_FROM + 1 - learning.score(memory, src["script"].stem)
        for url, _, _ in parse_m3u_entries(src["output"], src["script"].stem):
            u_key = key(clean_stream_url(url))
            priorities[u_key] = min(priority, priorities.get(u_key, priority))

    def rank(block: str) -> int:
        url = block.split("\n")[-1]
        host = (urlsplit(url).hostname or "").lower()
        best = priorities.get(key(url), 1000)
        for pattern, priority in HOST_PRIORITY:
            if pattern.search(host):
                best = min(best, priority)
        return best

    return rank


def check_and_export(blocks: list[str], args, scores: dict[str, float] | None = None):
    wanted = [channel_key(n) for n in custom_names() if channel_key(n)]
    wanted_set = set(wanted)
    # Check custom channels first, then category channels, so the time limit drops neither.
    blocks = sorted(blocks, key=lambda b: (channel_key(entry_name(b)) not in wanted_set,
                                           categorize(b) is None,
                                           -(scores or {}).get(b.split("\n")[-1], 0.5)))
    deadline = time.monotonic() + max(0.0, args.max_minutes) * 60.0

    try:
        cache = json.loads(DEAD_CACHE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cache = {}
    now = int(time.time())
    cache = {h: t for h, t in cache.items() if now - t < DEAD_RETRY_HOURS * 3600}

    def link_id(block: str) -> str:
        return hashlib.sha1(block.split("\n")[-1].encode()).hexdigest()[:16]

    def check(block: str):
        # Custom channels are always rechecked; other recently dead links are skipped.
        if link_id(block) in cache and channel_key(entry_name(block)) not in wanted_set:
            return "skipped"
        if time.monotonic() >= deadline:
            return None
        lines = block.split("\n")
        start = time.monotonic()
        return (time.monotonic() - start) if alive((lines[:-1], lines[-1])) else False

    workers = max(1, min(args.workers, 128))
    with ThreadPoolExecutor(workers) as pool:
        results = list(pool.map(check, blocks))

    active = [(b, t) for b, t in zip(blocks, results) if isinstance(t, float)]
    skipped = results.count("skipped")
    dead_count = sum(r is False for r in results)
    unchecked_count = results.count(None)
    print(f"[CHECK] active={len(active)} dead={dead_count} unchecked={unchecked_count} skipped_dead={skipped}")
    if not active:
        print("[CHECK] No active links found; keeping previous files.")
        return

    # Do not remember failures from a run where almost everything failed (network trouble).
    if len(active) >= 0.2 * (len(active) + dead_count):
        for block, result in zip(blocks, results):
            if result is False:
                cache[link_id(block)] = now
            elif isinstance(result, float):
                cache.pop(link_id(block), None)
        write_atomic(DEAD_CACHE, json.dumps(cache, separators=(",", ":")))

    def save(path: str | Path, items: list[str]) -> None:
        write_atomic(Path(path), "\n".join(["#EXTM3U", *items]) + "\n")
        print(f"[SAVE] {path}: {len(items)}")

    save(args.checked, [b for b, _ in active])
    best: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: x[1]):
        k = channel_key(entry_name(block))
        if k and not HIDDEN.search(block.split("\n")[0]):
            best.setdefault(k, block)
    # Bangladesh and the other categories first (in CATEGORY_ORDER), everything else after them by name.
    save("clean_playlist.m3u",
         [apply_category(b) for b in sorted(best.values(), key=category_sort_key)])
    # Custom channels first, in custom_channels.txt order; then the rest of the clean list.
    # Per custom channel: best source first, then the fastest link within that source.
    rank = custom_source_rank()
    preferred: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: (rank(x[0]), x[1])):
        k = channel_key(entry_name(block))
        if k in wanted_set and not HIDDEN.search(block.split("\n")[0]):
            preferred.setdefault(k, block)
    # A pinned link always wins, whether or not it passed the check.
    pinned = pinned_links()
    top = []
    for k in dict.fromkeys(wanted):
        if k in pinned:
            name, url = pinned[k]
            info = preferred[k].split("\n")[0] if k in preferred else f"#EXTINF:-1,{name}"
            top.append(f"{info}\n{url}")
        elif k in preferred:
            top.append(preferred[k])
    missing = {channel_key(n): n for n in custom_names()
               if channel_key(n) and channel_key(n) not in preferred and channel_key(n) not in pinned}
    write_atomic(MISSING_REPORT, "".join(f"{n}\n" for n in missing.values()))
    print(f"[CUSTOM] found={len(top)} missing={len(missing)} (see {MISSING_REPORT})")
    open_best: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: x[1]):
        k = channel_key(entry_name(block))
        if k and k not in wanted_set and not HIDDEN.search(block.split("\n")[0]):
            open_best.setdefault(k, block)
    selected = selected_categories()
    rest = sorted((b for b in open_best.values() if categorize(b) in selected), key=category_sort_key)
    save("custom_playlist.m3u",
         [set_group(b, CUSTOM_GROUP) for b in top] + [apply_category(b) for b in rest])
    outcome = {
        "good": {key(b.split("\n")[-1]) for b, _ in active},
        "bad": {key(b.split("\n")[-1]) for b, r in zip(blocks, results) if r is False or r == "skipped"},
        "preferred": preferred,
    }
    counts = Counter(categorize(b) for b in best.values())
    print("[CATEGORY] " + ", ".join(f"{c}={counts[c]}" for c in CATEGORY_ORDER))
    return outcome


def is_radio(meta: str) -> bool:
    """Radio stations are audio only, so they are left out."""
    info = meta.split("\n")[0]
    group = re.search(r'group-title="([^"]*)"', info)
    text = f"{info.rpartition(',')[2]} {group.group(1) if group else ''}".lower()
    return bool(re.search(r"\b(?:radio|fm)\b", text)) and not re.search(r"\btv\b", text)


def build(args) -> int:
    """Merge every source playlist (best priority first), check streams, export."""
    seen_urls: set[str] = set()
    blocks: list[str] = []
    memory = learning.load()
    links: dict[str, set] = {}  # which source offered which link
    scores: dict[str, float] = {}
    for src in sorted(load_sources(), key=lambda x: x["priority"]):
        tag, path = src["script"].stem, src["output"]
        added = 0
        for url, meta, _ in parse_m3u_entries(path, tag):
            cleaned = clean_stream_url(url)
            if not cleaned.lower().startswith(("http://", "https://")):
                continue
            host = (urlsplit(cleaned).hostname or "").lower()
            if any(host == d or host.endswith("." + d) for d in BLOCKED_HOSTS):
                continue
            if is_radio(meta):
                continue
            u_key = key(cleaned)
            links.setdefault(tag, set()).add(u_key)
            scores[cleaned] = max(scores.get(cleaned, 0.0), learning.score(memory, tag))
            if u_key in seen_urls:
                continue
            seen_urls.add(u_key)
            blocks.append(f"{meta}\n{cleaned}")
            added += 1
        print(f"[MERGE] {tag}: {added} unique entries from {path}")

    print(f"[MERGE] Total unique links: {len(blocks)}")
    # Keep only channels that exist; each source file still holds everything it collected.
    if not channel_database()[1]:
        print("[FILTER] channel database unavailable; keeping previous playlists.")
        return 0
    wanted = {channel_key(n) for n in custom_names()} - {""}
    remembered = 0
    for block in learning.recall(memory, wanted):
        url = block.split("\n")[-1]
        host = (urlsplit(url).hostname or "").lower()
        if key(url) not in seen_urls and not any(host == d or host.endswith("." + d) for d in BLOCKED_HOSTS):
            seen_urls.add(key(url))
            blocks.append(block)
            remembered += 1
    print(f"[LEARN] retrying {remembered} remembered custom-channel links")
    total = len(blocks)
    blocks = [b for b in blocks if is_real_channel(b, wanted)]
    print(f"[FILTER] matched={len(blocks)} dropped={total - len(blocks)}")
    if not blocks:
        print("[MERGE] Nothing to merge; keeping previous files.")
        return 1
    write_atomic(args.output, "\n".join(["#EXTM3U", *blocks]) + "\n")
    if not args.no_check and (outcome := check_and_export(blocks, args, scores)):
        learning.record_results(memory, links, outcome["good"], outcome["bad"])
        for channel, block in outcome["preferred"].items():
            learning.remember(memory, channel, block)
        learning.save(memory)
        learning.write_report(memory)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="IPTV main engine")
    parser.add_argument("command", choices=["list", "discovery", "build", "commit"])
    parser.add_argument("group", nargs="?", choices=["discovery", "build"])
    parser.add_argument("--no-collect", action="store_true", help="build from existing files")
    parser.add_argument("--output", type=Path, default=Path("master_playlist.m3u"))
    parser.add_argument("--checked", type=Path, default=Path("playlists/checked_playlist.m3u"))
    parser.add_argument("--no-check", action="store_true")
    parser.add_argument("--workers", type=int, default=64)
    parser.add_argument("--max-minutes", type=float, default=None)
    args = parser.parse_args()
    os.chdir(ROOT)

    if args.command == "list":
        for src in load_sources():
            print(f"{src['group']:9} {src['priority']:4} {src['script'].name} -> {src['output']}")
        return 0
    if args.command == "commit":
        if not args.group:
            parser.error("commit needs a group: discovery or build")
        return commit(args.group)
    if args.command == "discovery":
        run_sources("discovery")
        return 0

    started = time.monotonic()
    if not args.no_collect:
        run_sources("build")
    if args.max_minutes is None:
        # Whatever the collectors used comes out of the checking time.
        used = (time.monotonic() - started) / 60
        args.max_minutes = max(10.0, min(MAX_CHECK_MIN, BUILD_LIMIT_MIN - used))
    return build(args)


if __name__ == "__main__":
    raise SystemExit(main())
