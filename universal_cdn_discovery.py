#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Public Universal CDN IPTV discovery. Requires: pip install requests
Does not bypass DRM, logins, paywalls, signed URL expiry, or access controls.
"""
import argparse, configparser, json, logging, re, sqlite3, sys
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlparse, urljoin, quote
try:
    import requests
except ImportError:
    print("Install dependency: pip install requests")
    sys.exit(2)

VERSION = "1.1"
CDNS = ("cloudfront.net", "akamaized.net", "akamaihd.net", "fastly.net",
        "cloudflarestream.com", "googlevideo.com", "b-cdn.net", "cdn77.org",
        "gcorelabs.com", "edgecastcdn.net", "llnwd.net", "azureedge.net")
URL_RE = re.compile(r"(?i)(?:https?:)?//[^\s\"'<>\\]+")
MANIFEST_RE = re.compile(r"(?i)\.(?:m3u8?|mpd)(?:[?#][^\s\"'<>]*)?$")
ATTR_RE = re.compile(r'([A-Z0-9_-]+)="([^"]*)"', re.I)
QUERIES = ("iptv m3u playlist", "public tv m3u8 playlist", "live tv m3u8 github",
           "cloudfront m3u8 playlist", "cloudfront iptv playlist",
           "akamaized m3u8 live tv", "fastly m3u8 live stream", "b-cdn m3u8 tv")

def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def clean(raw, base=""):
    raw = raw.strip().strip("`'\\\"<>[](){};,")
    if raw.startswith("//"):
        raw = "https:" + raw
    if base:
        raw = urljoin(base, raw)
    try:
        p = urlparse(raw)
        if p.scheme not in ("http", "https") or not p.netloc:
            return ""
        if any(x in raw.lower() for x in ("localhost", "127.0.0.1", "example.com", "doubleclick")):
            return ""
        return raw
    except Exception:
        return ""

def cdn(url):
    host = (urlparse(url).hostname or "").lower()
    for domain in CDNS:
        if host == domain or host.endswith("." + domain):
            return domain
    return "other"

def candidate(url):
    return bool(MANIFEST_RE.search(url)) or (
        cdn(url) != "other" and any(x in url.lower() for x in (".m3u8", ".mpd", "/hls/", "/live/", "/manifest"))
    )

def extract(text, base=""):
    result = set()
    text = text.replace("\\\\/", "/").replace("&amp;", "&")
    for item in URL_RE.findall(text):
        url = clean(item, base)
        if url and candidate(url):
            result.add(url)
    return sorted(result)

def infer_group(name, url=""):
    """Infer a useful broad category when a source playlist has no group metadata."""
    value = f"{name} {url}".lower()
    rules = [
        ("Sports", ("sport", "cricket", "football", "soccer", "tennis", "bein", "espn", "match", "odi", "ipl", "racing", "formula")),
        ("Kids", ("kids", "children", "cartoon", "baby", "nick", "nickelodeon", "disney junior", "pogo", "anim")),
        ("Movies", ("movie", "cinema", "film", "hbo", "cinemax", "star movies", "zee cinema", "sony pix")),
        ("Music", ("music", "mtv", "vh1", "9xm", "b4u music", "sound", "radio")),
        ("News", ("news", "cnn", "bbc", "dw", "wion", "euronews", "bloomberg", "cnbc", "al jazeera", " france 24", "news nation")),
        (("Bangladesh"), ("bangla", "bangladesh", "bd ", "jamuna", "somoy", "ekattor", "channel i", "ntv", "atn", "gazi", "maasranga", "bijoy")),
        ("Documentary", ("documentary", "discovery", "animal planet", "nat geo", "national geographic", "history", "wild", "nature", "earth")),
    ]
    for group, terms in rules:
        if any(term in value for term in terms):
            return group
    return "General"

def parse_playlist(text, source):
    result, name, group, logo, country = [], "", "Uncategorized", "", ""
    for raw in text.replace("\\ufeff", "").splitlines():
        line = raw.strip()
        if line.upper().startswith("#EXTINF"):
            attrs = {k.upper(): v for k, v in ATTR_RE.findall(line)}
            group, logo = attrs.get("GROUP-TITLE", "").strip(), attrs.get("TVG-LOGO", "")
            country = attrs.get("TVC-COUNTRY", attrs.get("COUNTRY", ""))
            name = line.split(",", 1)[1].strip() if "," in line else attrs.get("TVG-NAME", "Unknown channel")
        elif line and not line.startswith("#"):
            url = clean(line, source)
            if url and candidate(url):
                channel_name = name or "Unknown channel"
                final_group = group if group and group.lower() != "uncategorized" else infer_group(channel_name, url)
                result.append({"name": channel_name, "url": url, "group": final_group,
                               "country": country, "logo": logo, "cdn": cdn(url), "source": source})
            name = ""
    return result

class Discovery:
    def __init__(self, cfg, root, no_verify=False):
        self.cfg, self.root = cfg, root
        self.out = root / cfg.get("discovery", "output_dir", fallback="cloudfront_discovery")
        self.out.mkdir(parents=True, exist_ok=True)
        self.timeout = cfg.getint("discovery", "request_timeout", fallback=15)
        # Preserve the configured SSL setting; default remains false if absent.
        self.ssl = cfg.getboolean("discovery", "verify_ssl", fallback=False)
        self.do_verify = cfg.getboolean("discovery", "verify_streams", fallback=True) and not no_verify
        self.max_repos = cfg.getint("discovery", "max_repositories_per_provider", fallback=15)
        self.max_files = cfg.getint("discovery", "max_files_per_repository", fallback=25)
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": "UniversalCDNDiscovery/1.0", "Accept": "*/*"})
        self.channels, self.sources = {}, []
        self.stats = {"repositories_seen": 0, "files_checked": 0, "errors": 0, "verified": 0, "failed": 0, "restricted": 0, "unconfirmed": 0}
        self.db = sqlite3.connect(self.out / "cloudfront_learning.db")
        self.db.execute("CREATE TABLE IF NOT EXISTS discoveries(url TEXT PRIMARY KEY,name TEXT,cdn TEXT,source TEXT,status TEXT,first_seen TEXT,last_seen TEXT)")
        self.db.commit()

    def get(self, url, **kw):
        return self.s.get(url, timeout=self.timeout, verify=self.ssl, allow_redirects=True, **kw)

    def add(self, text, source, base=""):
        rows = parse_playlist(text, base or source)
        if rows:
            for row in rows:
                self.channels[row["url"]] = row
        else:
            for url in extract(text, base):
                self.channels.setdefault(url, {"name": urlparse(url).path.rsplit("/", 1)[-1] or "Unknown",
                    "url": url, "group": infer_group(urlparse(url).path.rsplit("/", 1)[-1], url), "country": "", "logo": "",
                    "cdn": cdn(url), "source": source})

    def indexes(self):
        raw = self.cfg.get("public_indexes", "urls", fallback="")
        for url in (x.strip() for x in raw.splitlines()):
            if not url or url.startswith("#"):
                continue
            try:
                r = self.get(url)
                if r.ok:
                    self.add(r.text, url, url)
                    self.sources.append({"provider": "configured_public_index", "url": url, "http": r.status_code})
            except requests.RequestException as e:
                logging.warning("Index failed %s: %s", url, e)
                self.stats["errors"] += 1

    def github(self):
        if not self.cfg.getboolean("github", "enabled", fallback=True):
            return
        headers = {"Accept": "application/vnd.github+json"}
        token = self.cfg.get("github", "token", fallback="").strip()
        if token:
            headers["Authorization"] = "Bearer " + token
        for q in QUERIES:
            try:
                r = self.s.get("https://api.github.com/search/repositories",
                    params={"q": q, "sort": "updated", "per_page": self.max_repos},
                    headers=headers, timeout=self.timeout, verify=self.ssl)
                if not r.ok:
                    logging.info("GitHub search HTTP %s: %s", r.status_code, q)
                    continue
                for repo in r.json().get("items", []):
                    self.stats["repositories_seen"] += 1
                    full, branch = repo.get("full_name", ""), repo.get("default_branch", "main")
                    tree = self.get(f"https://api.github.com/repos/{full}/git/trees/{branch}?recursive=1", headers=headers)
                    if not tree.ok:
                        continue
                    paths = [x["path"] for x in tree.json().get("tree", []) if x.get("type") == "blob" and
                             x.get("path", "").lower().endswith((".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js"))]
                    for path in paths[:self.max_files]:
                        raw = f"https://raw.githubusercontent.com/{full}/{branch}/{quote(path, safe='/')}"
                        try:
                            f = self.get(raw)
                            if f.ok and len(f.content) <= 2000000:
                                self.stats["files_checked"] += 1
                                self.add(f.text, raw, raw)
                        except requests.RequestException:
                            self.stats["errors"] += 1
                    self.sources.append({"provider": "github", "repository": full, "url": repo.get("html_url", "")})
            except (requests.RequestException, ValueError) as e:
                logging.warning("GitHub error: %s", e)
                self.stats["errors"] += 1

    def gitlab(self):
        if not self.cfg.getboolean("gitlab", "enabled", fallback=True):
            return
        token = self.cfg.get("gitlab", "token", fallback="").strip()
        headers = {"PRIVATE-TOKEN": token} if token else {}
        for q in QUERIES[:5]:
            try:
                r = self.get("https://gitlab.com/api/v4/projects",
                    params={"search": q, "simple": "true", "per_page": min(self.max_repos, 20)}, headers=headers)
                if not r.ok:
                    continue
                for repo in r.json():
                    self.stats["repositories_seen"] += 1
                    pid, branch = repo.get("id"), repo.get("default_branch") or "main"
                    tree = self.get(f"https://gitlab.com/api/v4/projects/{pid}/repository/tree",
                        params={"ref": branch, "recursive": "true", "per_page": 100}, headers=headers)
                    if not tree.ok:
                        continue
                    paths = [x["path"] for x in tree.json() if x.get("type") == "blob" and
                             x.get("path", "").lower().endswith((".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js"))]
                    for path in paths[:self.max_files]:
                        raw = f"https://gitlab.com/api/v4/projects/{pid}/repository/files/{quote(path, safe='')}/raw"
                        try:
                            f = self.get(raw, params={"ref": branch}, headers=headers)
                            if f.ok and len(f.content) <= 2000000:
                                self.stats["files_checked"] += 1
                                self.add(f.text, raw, repo.get("web_url", ""))
                        except requests.RequestException:
                            self.stats["errors"] += 1
                    self.sources.append({"provider": "gitlab", "repository": repo.get("path_with_namespace"), "url": repo.get("web_url", "")})
            except (requests.RequestException, ValueError) as e:
                logging.warning("GitLab error: %s", e)
                self.stats["errors"] += 1

    def codeberg(self):
        if not self.cfg.getboolean("codeberg", "enabled", fallback=True):
            return
        for q in QUERIES[:5]:
            try:
                r = self.get("https://codeberg.org/api/v1/repos/search", params={"q": q, "limit": self.max_repos})
                if not r.ok:
                    continue
                for repo in r.json().get("data", [])[:self.max_repos]:
                    full, branch = repo.get("full_name", ""), repo.get("default_branch") or "main"
                    tree = self.get(f"https://codeberg.org/api/v1/repos/{full}/git/trees/{branch}", params={"recursive": "true"})
                    if not tree.ok:
                        continue
                    paths = [x["path"] for x in tree.json().get("tree", []) if x.get("type") == "blob" and
                             x.get("path", "").lower().endswith((".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js"))]
                    for path in paths[:self.max_files]:
                        raw = f"https://codeberg.org/{full}/raw/branch/{branch}/{quote(path, safe='/')}"
                        try:
                            f = self.get(raw)
                            if f.ok and len(f.content) <= 2000000:
                                self.stats["files_checked"] += 1
                                self.add(f.text, raw, raw)
                        except requests.RequestException:
                            self.stats["errors"] += 1
                    self.stats["repositories_seen"] += 1
                    self.sources.append({"provider": "codeberg", "repository": full, "url": repo.get("html_url", "")})
            except (requests.RequestException, ValueError) as e:
                logging.warning("Codeberg error: %s", e)
                self.stats["errors"] += 1

    def verify(self, row):
        row.update({"checked_at": stamp(), "http_status": 0, "status": "not_checked", "note": ""})
        if not self.do_verify:
            return row
        try:
            r = self.get(row["url"], headers={"Range": "bytes=0-65535"})
            row["http_status"] = r.status_code
            body, ctype = r.content[:65536], r.headers.get("Content-Type", "").lower()
            if r.status_code in (401, 403):
                row.update(status="restricted", note="Access denied; no bypass attempted.")
                self.stats["restricted"] += 1
            elif not r.ok:
                row.update(status="failed", note=f"HTTP {r.status_code}")
                self.stats["failed"] += 1
            elif b"#EXTM3U" in body or "mpegurl" in ctype:
                row.update(status="verified_manifest", note="HLS manifest detected; playback is not guaranteed.")
                self.stats["verified"] += 1
            elif ".mpd" in row["url"].lower() and (b"<MPD" in body or "dash+xml" in ctype):
                row.update(status="verified_manifest", note="DASH manifest detected; playback is not guaranteed.")
                self.stats["verified"] += 1
            else:
                row.update(status="unconfirmed", note="Response received; manifest signature not detected.")
                self.stats["unconfirmed"] += 1
        except requests.RequestException as e:
            row.update(status="failed", note=str(e)[:180])
            self.stats["failed"] += 1
        return row

    def save(self):
        rows = [self.verify(x.copy()) for x in self.channels.values()]
        for x in rows:
            self.db.execute("""INSERT INTO discoveries VALUES(?,?,?,?,?,?,?)
                ON CONFLICT(url) DO UPDATE SET name=excluded.name,cdn=excluded.cdn,
                source=excluded.source,status=excluded.status,last_seen=excluded.last_seen""",
                (x["url"], x["name"], x["cdn"], x["source"], x["status"], stamp(), stamp()))
        self.db.commit()
        def dump(name, data):
            (self.out / name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        dump("cloudfront_channels.json", rows)
        dump("cloudfront_sources.json", self.sources)
        dump("cloudfront_working.json", [x for x in rows if x["status"] == "verified_manifest"])
        dump("cloudfront_failed.json", [x for x in rows if x["status"] in ("failed", "restricted", "unconfirmed")])
        domains = {}
        for x in rows:
            host = urlparse(x["url"]).hostname or "unknown"
            d = domains.setdefault(host, {"cdn": x["cdn"], "total": 0, "verified_manifest": 0})
            d["total"] += 1
            d["verified_manifest"] += int(x["status"] == "verified_manifest")
        dump("cloudfront_domains.json", domains)
        lines = ["#EXTM3U"]
        for x in rows:
            if x["status"] == "verified_manifest":
                lines.extend([f'#EXTINF:-1 tvg-logo="{x["logo"]}" group-title="{x["group"]}",{x["name"]}', x["url"]])
        (self.out / "cloudfront_channels.m3u").write_text("\\n".join(lines) + "\\n", encoding="utf-8")
        if self.cfg.getboolean("discovery", "merge_into_imported", fallback=True):
            self.merge(rows)
        status_counts = {}
        category_counts = {}
        for x in rows:
            status_counts[x["status"]] = status_counts.get(x["status"], 0) + 1
            category_counts[x["group"]] = category_counts.get(x["group"], 0) + 1
        dump("cloudfront_stats.json", {"version": VERSION, "updated_at": stamp(),
             **self.stats, "status_counts": status_counts, "category_counts": category_counts,
             "total_unique_candidates": len(rows),
             "not_verified_total": sum(1 for x in rows if x["status"] != "verified_manifest")})

    def merge(self, rows):
        target = self.root / "discovered_imported.m3u"
        old = target.read_text(encoding="utf-8", errors="ignore").splitlines() if target.exists() else ["#EXTM3U"]
        known = {clean(x) for x in old if x.strip() and not x.lstrip().startswith("#")}
        extra = []
        for x in rows:
            if x["status"] == "verified_manifest" and x["url"] not in known:
                extra.extend([f'#EXTINF:-1 group-title="{x["group"]}",{x["name"]}', x["url"]])
        if extra:
            if not any(x.strip().upper() == "#EXTM3U" for x in old):
                old.insert(0, "#EXTM3U")
            target.write_text("\\n".join(old + extra) + "\\n", encoding="utf-8")

    def run(self):
        logging.info("Universal CDN Discovery v%s | SSL verify=%s", VERSION, self.ssl)
        self.indexes()
        self.github()
        self.gitlab()
        self.codeberg()
        self.save()
        logging.info("Candidates=%d verified manifests=%d output=%s",
                     len(self.channels), self.stats["verified"], self.out.resolve())
        self.db.close()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.ini")
    ap.add_argument("--no-verify", action="store_true")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
    cfg = configparser.ConfigParser()
    cfg.read(args.config, encoding="utf-8")
    for section in ("discovery", "github", "gitlab", "codeberg", "public_indexes"):
        if not cfg.has_section(section):
            cfg.add_section(section)
    Discovery(cfg, Path.cwd(), args.no_verify).run()

if __name__ == "__main__":
    main()
