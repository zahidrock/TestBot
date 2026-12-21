#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Universal CDN IPTV discovery v1.2.

Collects publicly available playlist/manifest URLs. It does not bypass DRM,
authentication, paywalls, signed-URL expiry, geo restrictions, or access controls.
"""
import argparse
import configparser
import json
import logging
import os
import re
import sqlite3
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, urljoin, urlparse

try:
    import requests
except ImportError:
    print("Missing dependency. Install with: python -m pip install requests")
    raise SystemExit(2)

VERSION = "1.2"
CDNS = (
    "cloudfront.net", "akamaized.net", "akamaihd.net", "fastly.net",
    "cloudflarestream.com", "googlevideo.com", "b-cdn.net", "cdn77.org",
    "gcorelabs.com", "edgecastcdn.net", "llnwd.net", "azureedge.net",
)
URL_RE = re.compile(r"""(?i)(?:https?:)?//[^\s"'<>\\]+""")
MANIFEST_RE = re.compile(r"(?i)\.(?:m3u8?|mpd)(?:[?#].*)?$")
ATTR_RE = re.compile(r'([A-Z0-9_-]+)="([^"]*)"', re.I)
QUERIES = (
    "iptv m3u playlist", "public tv m3u8 playlist", "live tv m3u8 github",
    "cloudfront m3u8 playlist", "cloudfront iptv playlist",
    "akamaized m3u8 live tv", "fastly m3u8 live stream", "b-cdn m3u8 tv",
)

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def clean_url(raw, base=""):
    raw = raw.strip().strip("`'\"<>[](){};,")
    if raw.startswith("//"):
        raw = "https:" + raw
    if base:
        raw = urljoin(base, raw)
    try:
        p = urlparse(raw)
        host = (p.hostname or "").lower()
        if p.scheme not in ("http", "https") or not host:
            return ""
        if host in ("localhost", "127.0.0.1", "0.0.0.0") or host.endswith(".local"):
            return ""
        if any(x in host for x in ("doubleclick.net", "googlesyndication.com")):
            return ""
        return raw
    except (ValueError, TypeError):
        return ""

def cdn_name(url):
    host = (urlparse(url).hostname or "").lower()
    for suffix in CDNS:
        if host == suffix or host.endswith("." + suffix):
            return suffix
    return "other"

def is_candidate(url):
    low = url.lower()
    return bool(MANIFEST_RE.search(low)) or (
        cdn_name(url) != "other"
        and any(x in low for x in (".m3u8", ".mpd", "/hls/", "/live/", "/manifest"))
    )

def infer_group(name, url=""):
    value = f"{name} {url}".lower()
    rules = [
        ("Bangladesh", ("bangla", "bangladesh", "jamuna", "somoy", "ekattor",
                        "channel i", "ntv", "atn", "gazi", "maasranga", "bijoy")),
        ("Sports", ("sport", "cricket", "football", "soccer", "tennis", "bein",
                    "espn", "match", "odi", "ipl", "racing", "formula")),
        ("Kids", ("kids", "children", "cartoon", "nickelodeon", "disney junior", "pogo")),
        ("Movies", ("movie", "cinema", "film", "hbo", "cinemax", "star movies", "zee cinema")),
        ("Music", ("music", "mtv", "vh1", "9xm", "b4u music", "radio")),
        ("News", ("news", "cnn", "bbc", "dw", "wion", "euronews", "bloomberg",
                  "cnbc", "al jazeera", "france 24")),
        ("Documentary", ("documentary", "discovery", "animal planet", "nat geo",
                         "national geographic", "history", "nature")),
        ("Islamic", ("islam", "quran", "qur'an", "makkah", "madinah", "madina", "mecca")),
        ("Education", ("education", "educational", "learning", "university")),
    ]
    for group, terms in rules:
        if any(term in value for term in terms):
            return group
    return "General"

def parse_playlist(text, source):
    rows, name, group, logo, country = [], "", "", "", ""
    for raw in text.replace("\ufeff", "").splitlines():
        line = raw.strip()
        if line.upper().startswith("#EXTINF"):
            attrs = {k.upper(): v for k, v in ATTR_RE.findall(line)}
            group = attrs.get("GROUP-TITLE", "")
            logo = attrs.get("TVG-LOGO", "")
            country = attrs.get("TVC-COUNTRY", attrs.get("COUNTRY", ""))
            name = line.split(",", 1)[1].strip() if "," in line else attrs.get("TVG-NAME", "Unknown")
        elif line and not line.startswith("#"):
            url = clean_url(line, source)
            if url and is_candidate(url):
                channel = name or "Unknown channel"
                rows.append({
                    "name": channel, "url": url,
                    "group": group if group and group.lower() != "uncategorized" else infer_group(channel, url),
                    "country": country, "logo": logo, "cdn": cdn_name(url), "source": source,
                })
            name = ""
    return rows

class Discovery:
    def __init__(self, cfg, root, no_verify=False):
        self.cfg, self.root = cfg, root
        self.out = root / cfg.get("discovery", "output_dir", fallback="cloudfront_discovery")
        self.out.mkdir(parents=True, exist_ok=True)
        self.timeout = cfg.getint("discovery", "request_timeout", fallback=15)
        self.ssl = cfg.getboolean("discovery", "verify_ssl", fallback=False)  # Preserve existing SSL behavior.
        self.do_verify = cfg.getboolean("discovery", "verify_streams", fallback=True) and not no_verify
        self.max_repos = cfg.getint("discovery", "max_repositories_per_provider", fallback=15)
        self.max_files = cfg.getint("discovery", "max_files_per_repository", fallback=25)
        self.max_per_domain = cfg.getint("discovery", "max_candidates_per_domain", fallback=500)
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": "UniversalCDNDiscovery/1.2", "Accept": "*/*"})
        self.channels, self.sources = {}, []
        self.stats = Counter()
        self.db = sqlite3.connect(self.out / "cloudfront_learning.db")
        self.db.execute("""CREATE TABLE IF NOT EXISTS discoveries(
            url TEXT PRIMARY KEY, name TEXT, cdn TEXT, source TEXT, status TEXT,
            first_seen TEXT, last_seen TEXT)""")
        self.db.commit()

    def get(self, url, **kwargs):
        return self.s.get(url, timeout=self.timeout, verify=self.ssl, allow_redirects=True, **kwargs)

    def add(self, text, source, base=""):
        rows = parse_playlist(text, base or source)
        if rows:
            for row in rows:
                self.channels.setdefault(row["url"], row)
            return
        text = text.replace("\\\\/", "/").replace("&amp;", "&")
        for item in URL_RE.findall(text):
            url = clean_url(item, base)
            if url and is_candidate(url):
                name = urlparse(url).path.rsplit("/", 1)[-1] or "Unknown"
                self.channels.setdefault(url, {
                    "name": name, "url": url, "group": infer_group(name, url),
                    "country": "", "logo": "", "cdn": cdn_name(url), "source": source,
                })

    def indexes(self):
        for url in self.cfg.get("public_indexes", "urls", fallback="").splitlines():
            url = url.strip()
            if not url or url.startswith("#"):
                continue
            try:
                r = self.get(url)
                if r.ok:
                    self.add(r.text, url, url)
                    self.sources.append({"provider": "configured_public_index", "url": url, "http": r.status_code})
            except requests.RequestException as exc:
                self.stats["errors"] += 1
                logging.warning("Index failed %s: %s", url, exc)

    def github(self):
        if not self.cfg.getboolean("github", "enabled", fallback=True):
            return
        headers = {"Accept": "application/vnd.github+json"}
        token = os.getenv("GITHUB_TOKEN") or self.cfg.get("github", "token", fallback="")
        if token.strip():
            headers["Authorization"] = "Bearer " + token.strip()
        for query in QUERIES:
            try:
                r = self.get("https://api.github.com/search/repositories",
                             params={"q": query, "sort": "updated", "per_page": self.max_repos},
                             headers=headers)
                if not r.ok:
                    self.stats["provider_errors"] += 1
                    logging.info("GitHub search HTTP %s for %s", r.status_code, query)
                    continue
                for repo in r.json().get("items", []):
                    self.stats["repositories_seen"] += 1
                    full, branch = repo.get("full_name", ""), repo.get("default_branch") or "main"
                    tree = self.get(f"https://api.github.com/repos/{full}/git/trees/{quote(branch, safe='')}?recursive=1",
                                    headers=headers)
                    if not tree.ok:
                        self.stats["provider_errors"] += 1
                        continue
                    paths = [x["path"] for x in tree.json().get("tree", [])
                             if x.get("type") == "blob" and x.get("path", "").lower().endswith(
                                 (".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js"))]
                    for path in paths[:self.max_files]:
                        raw = f"https://raw.githubusercontent.com/{full}/{branch}/{quote(path, safe='/')}"
                        try:
                            f = self.get(raw)
                            if f.ok and len(f.content) <= 2_000_000:
                                self.stats["files_checked"] += 1
                                self.add(f.text, raw, raw)
                        except requests.RequestException:
                            self.stats["errors"] += 1
                    self.sources.append({"provider": "github", "repository": full, "url": repo.get("html_url", "")})
            except (requests.RequestException, ValueError) as exc:
                self.stats["errors"] += 1
                logging.warning("GitHub error: %s", exc)

    def gitlab(self):
        if not self.cfg.getboolean("gitlab", "enabled", fallback=True):
            return
        token = self.cfg.get("gitlab", "token", fallback="").strip()
        headers = {"PRIVATE-TOKEN": token} if token else {}
        for query in QUERIES[:5]:
            try:
                r = self.get("https://gitlab.com/api/v4/projects",
                             params={"search": query, "simple": "true", "per_page": min(self.max_repos, 20)},
                             headers=headers)
                if not r.ok:
                    self.stats["provider_errors"] += 1
                    continue
                for repo in r.json():
                    self.stats["repositories_seen"] += 1
                    pid, branch = repo.get("id"), repo.get("default_branch") or "main"
                    tree = self.get(f"https://gitlab.com/api/v4/projects/{pid}/repository/tree",
                                    params={"ref": branch, "recursive": "true", "per_page": 100}, headers=headers)
                    if not tree.ok:
                        self.stats["provider_errors"] += 1
                        continue
                    paths = [x["path"] for x in tree.json() if x.get("type") == "blob" and
                             x.get("path", "").lower().endswith((".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js"))]
                    for path in paths[:self.max_files]:
                        raw = f"https://gitlab.com/api/v4/projects/{pid}/repository/files/{quote(path, safe='')}/raw"
                        try:
                            f = self.get(raw, params={"ref": branch}, headers=headers)
                            if f.ok and len(f.content) <= 2_000_000:
                                self.stats["files_checked"] += 1
                                self.add(f.text, raw, repo.get("web_url", ""))
                        except requests.RequestException:
                            self.stats["errors"] += 1
                    self.sources.append({"provider": "gitlab", "repository": repo.get("path_with_namespace"),
                                         "url": repo.get("web_url", "")})
            except (requests.RequestException, ValueError) as exc:
                self.stats["errors"] += 1
                logging.warning("GitLab error: %s", exc)

    def codeberg(self):
        if not self.cfg.getboolean("codeberg", "enabled", fallback=True):
            return
        for query in QUERIES[:5]:
            try:
                r = self.get("https://codeberg.org/api/v1/repos/search",
                             params={"q": query, "limit": self.max_repos})
                if not r.ok:
                    self.stats["provider_errors"] += 1
                    continue
                for repo in r.json().get("data", [])[:self.max_repos]:
                    full, branch = repo.get("full_name", ""), repo.get("default_branch") or "main"
                    tree = self.get(f"https://codeberg.org/api/v1/repos/{full}/git/trees/{branch}",
                                    params={"recursive": "true"})
                    if not tree.ok:
                        self.stats["provider_errors"] += 1
                        continue
                    paths = [x["path"] for x in tree.json().get("tree", []) if x.get("type") == "blob" and
                             x.get("path", "").lower().endswith((".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js"))]
                    for path in paths[:self.max_files]:
                        raw = f"https://codeberg.org/{full}/raw/branch/{branch}/{quote(path, safe='/')}"
                        try:
                            f = self.get(raw)
                            if f.ok and len(f.content) <= 2_000_000:
                                self.stats["files_checked"] += 1
                                self.add(f.text, raw, raw)
                        except requests.RequestException:
                            self.stats["errors"] += 1
                    self.stats["repositories_seen"] += 1
                    self.sources.append({"provider": "codeberg", "repository": full,
                                         "url": repo.get("html_url", "")})
            except (requests.RequestException, ValueError) as exc:
                self.stats["errors"] += 1
                logging.warning("Codeberg error: %s", exc)

    def verify(self, row):
        row.update({"checked_at": now(), "http_status": 0, "status": "not_checked", "note": ""})
        if not self.do_verify:
            return row
        try:
            r = self.get(row["url"], headers={"Range": "bytes=0-65535"})
            row["http_status"] = r.status_code
            body = r.content[:65536]
            ctype = r.headers.get("Content-Type", "").lower()
            if r.status_code in (401, 403):
                row.update(status="restricted", note="Access denied; no bypass attempted.")
            elif not r.ok:
                row.update(status="failed", note=f"HTTP {r.status_code}")
            elif b"#EXTM3U" in body or "mpegurl" in ctype:
                # A manifest signature is evidence of a manifest, not proof of playback.
                row.update(status="verified_manifest", note="HLS manifest detected; playback not guaranteed.")
            elif ".mpd" in row["url"].lower() and (b"<MPD" in body or "dash+xml" in ctype):
                row.update(status="verified_manifest", note="DASH manifest detected; playback not guaranteed.")
            else:
                row.update(status="unconfirmed", note="Response received; manifest signature not detected.")
        except requests.RequestException as exc:
            row.update(status="failed", note=str(exc)[:180])
        self.stats[row["status"]] += 1
        return row

    def save(self):
        # Domain cap avoids one host dominating the candidate set.
        limited, per_domain = {}, Counter()
        for url, row in self.channels.items():
            host = (urlparse(url).hostname or "").lower()
            if per_domain[host] >= self.max_per_domain:
                self.stats["domain_cap_skipped"] += 1
                continue
            per_domain[host] += 1
            limited[url] = row

        rows = [self.verify(row.copy()) for row in limited.values()]
        stamp = now()
        with self.db:
            for row in rows:
                self.db.execute("""INSERT INTO discoveries
                    (url,name,cdn,source,status,first_seen,last_seen) VALUES(?,?,?,?,?,?,?)
                    ON CONFLICT(url) DO UPDATE SET name=excluded.name, cdn=excluded.cdn,
                    source=excluded.source, status=excluded.status, last_seen=excluded.last_seen""",
                    (row["url"], row["name"], row["cdn"], row["source"], row["status"], stamp, stamp))

        def dump(filename, data):
            (self.out / filename).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

        dump("cloudfront_channels.json", rows)
        dump("cloudfront_sources.json", self.sources)
        dump("cloudfront_working.json", [x for x in rows if x["status"] == "verified_manifest"])
        dump("cloudfront_failed.json", [x for x in rows if x["status"] in ("failed", "restricted", "unconfirmed")])

        domains = {}
        for row in rows:
            host = urlparse(row["url"]).hostname or "unknown"
            item = domains.setdefault(host, {"cdn": row["cdn"], "total": 0, "verified_manifest": 0})
            item["total"] += 1
            item["verified_manifest"] += int(row["status"] == "verified_manifest")
        dump("cloudfront_domains.json", domains)

        playlist = ["#EXTM3U"]
        for row in rows:
            if row["status"] == "verified_manifest":
                playlist.extend([
                    f'#EXTINF:-1 tvg-logo="{row["logo"]}" group-title="{row["group"]}",{row["name"]}',
                    row["url"],
                ])
        (self.out / "cloudfront_channels.m3u").write_text("\n".join(playlist) + "\n", encoding="utf-8")

        if self.cfg.getboolean("discovery", "merge_into_imported", fallback=True):
            self.merge(rows)

        status_counts = dict(Counter(x["status"] for x in rows))
        category_counts = dict(Counter(x["group"] for x in rows))
        dump("cloudfront_stats.json", {
            "version": VERSION, "updated_at": now(), **dict(self.stats),
            "status_counts": status_counts, "category_counts": category_counts,
            "total_unique_candidates": len(rows),
            "not_verified_total": sum(x["status"] != "verified_manifest" for x in rows),
            "unique_domains": len(domains),
        })

    def merge(self, rows):
        target = self.root / "discovered_imported.m3u"
        old = target.read_text(encoding="utf-8", errors="ignore").splitlines() if target.exists() else ["#EXTM3U"]
        known = {clean_url(line) for line in old if line.strip() and not line.lstrip().startswith("#")}
        extra = []
        for row in rows:
            if row["status"] == "verified_manifest" and row["url"] not in known:
                extra.extend([f'#EXTINF:-1 group-title="{row["group"]}",{row["name"]}', row["url"]])
        if extra:
            if not any(line.strip().upper() == "#EXTM3U" for line in old):
                old.insert(0, "#EXTM3U")
            target.write_text("\n".join(old + extra) + "\n", encoding="utf-8")

    def run(self):
        logging.info("Universal CDN Discovery v%s | SSL verify=%s | stream verify=%s",
                     VERSION, self.ssl, self.do_verify)
        self.indexes()
        self.github()
        self.gitlab()
        self.codeberg()
        self.save()
        logging.info("Candidates=%d | verified manifests=%d | DB=%s",
                     len(self.channels), self.stats["verified_manifest"],
                     (self.out / "cloudfront_learning.db").resolve())
        self.db.close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.ini")
    parser.add_argument("--no-verify", action="store_true")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
    cfg = configparser.ConfigParser()
    cfg.read(args.config, encoding="utf-8")
    for section in ("discovery", "github", "gitlab", "codeberg", "public_indexes"):
        if not cfg.has_section(section):
            cfg.add_section(section)
    Discovery(cfg, Path.cwd(), args.no_verify).run()

if __name__ == "__main__":
    main()
