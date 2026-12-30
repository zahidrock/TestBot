"""
Merge individual source M3U playlists into a deduplicated master playlist.
Usage:
    python merge_source_playlists.py [--no-check]
"""
from __future__ import annotations

import argparse
import re
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

UA = "Mozilla/5.0"
EXTINF_RE = re.compile(r"^#EXTINF", re.IGNORECASE)
ATTR_RE = re.compile(r'\s+[a-zA-Z0-9_-]+="[^"]*"')


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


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
                first = r.read(4096)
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


def alive(item: tuple[list[str], str], timeout: float = 6) -> bool:
    meta, url = item
    try:
        target, headers = clean_stream_url(url), headers_for(meta, url)
        for _ in range(3):  # master -> variant -> segment
            final, body = fetch(target, headers, timeout)
            head = body.lstrip()[:200].lower()
            if not head.startswith(b"#extm3u"):
                return bool(head) and not head.startswith((b"<!doctype", b"<html", b"{"))
            uris = [
                line.strip()
                for line in body.decode("utf-8", errors="ignore").splitlines()
                if line.strip() and not line.startswith("#")
            ]
            if not uris:
                return False
            is_master = b"#EXT-X-STREAM-INF" in body
            target = urljoin(final, uris[0] if is_master else uris[-1])
        fetch(target, headers, timeout)
        return True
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
        lines.append(f'#EXTINF:-1 group-title="{group}",{name}')
        for field, opt in (("referer", "http-referrer"), ("user_agent", "http-user-agent")):
            val = (it.get(field) or "").strip()
            if val:
                lines.append(f"#EXTVLCOPT:{opt}={val}")
        lines.append(cleaned)
    if len(lines) > 1:
        write_atomic(Path(path), "\n".join(lines) + "\n")


def build_individual(folder: Path = Path("playlists")) -> list[tuple[str, Path]]:
    """Build individual M3U files for active collectors only."""
    folder.mkdir(exist_ok=True)
    names = ["aynaott", "jagobd", "public", "cdn_discovery", "source_discovery", "github"]
    return [(n, folder / f"{n}.m3u") for n in names]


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
    lines = [line.strip() for line in path.read_text(encoding="utf-8", errors="ignore").splitlines()]
    return [line.split("|", 1)[0].strip() for line in lines if line and not line.startswith("#")]


def custom_source_rank(folder: Path = Path("playlists")):
    """Source priority for custom channels: AynaOTT, gpcdn.net, JagoBD, then the rest."""
    def urls(name: str) -> set[str]:
        return {key(u) for u, _, _ in parse_m3u_entries(folder / f"{name}.m3u", name)}

    aynaott, jagobd = urls("aynaott"), urls("jagobd")

    def rank(block: str) -> int:
        url = block.split("\n")[-1]
        host = (urlsplit(url).hostname or "").lower()
        if key(url) in aynaott:
            return 0
        if host == "gpcdn.net" or host.endswith(".gpcdn.net"):
            return 1
        return 2 if key(url) in jagobd else 3

    return rank


def check_and_export(blocks: list[str], args) -> None:
    wanted = [channel_key(n) for n in custom_names() if channel_key(n)]
    wanted_set = set(wanted)
    blocks = sorted(blocks, key=lambda b: channel_key(entry_name(b)) not in wanted_set)
    deadline = time.monotonic() + max(0.0, args.max_minutes) * 60.0

    def check(block: str):
        if time.monotonic() >= deadline:
            return None
        lines = block.split("\n")
        start = time.monotonic()
        return (time.monotonic() - start) if alive((lines[:-1], lines[-1])) else False

    workers = max(1, min(args.workers, 64))
    with ThreadPoolExecutor(workers) as pool:
        results = list(pool.map(check, blocks))

    active = [(b, t) for b, t in zip(blocks, results) if t is not None and t is not False]
    dead_count = sum(r is False for r in results)
    unchecked_count = results.count(None)
    print(f"[CHECK] active={len(active)} dead={dead_count} unchecked={unchecked_count}")
    if not active:
        print("[CHECK] No active links found; keeping previous files.")
        return

    def save(path: str | Path, items: list[str]) -> None:
        write_atomic(Path(path), "\n".join(["#EXTM3U", *items]) + "\n")
        print(f"[SAVE] {path}: {len(items)}")

    save(args.checked, [b for b, _ in active])
    best: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: x[1]):
        k = channel_key(entry_name(block))
        if k:
            best.setdefault(k, block)
    save("clean_playlist.m3u", sorted(best.values(), key=lambda b: entry_name(b).lower()))
    # Custom channels first, in custom_channels.txt order; then the rest of the clean list.
    # Per custom channel: best source first, then the fastest link within that source.
    rank = custom_source_rank()
    preferred: dict[str, str] = {}
    for block, _ in sorted(active, key=lambda x: (rank(x[0]), x[1])):
        k = channel_key(entry_name(block))
        if k in wanted_set:
            preferred.setdefault(k, block)
    top = [preferred[k] for k in dict.fromkeys(wanted) if k in preferred]
    rest = sorted(
        (b for k, b in best.items() if k not in wanted_set),
        key=lambda b: entry_name(b).lower(),
    )
    save("custom_playlist.m3u", top + rest)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Merge separate M3U playlists into master playlist."
    )
    parser.add_argument("--sources", nargs="*", help="Optional source=path pairs")
    parser.add_argument("--output", type=Path, default=Path("master_playlist.m3u"))
    parser.add_argument(
        "--checked", type=Path, default=Path("playlists/checked_playlist.m3u")
    )
    parser.add_argument("--min-entries", type=int, default=1)
    parser.add_argument("--no-check", action="store_true")
    parser.add_argument("--workers", type=int, default=32)
    parser.add_argument("--max-minutes", type=float, default=90)
    args = parser.parse_args()
    individual = build_individual()

    pairs: list[tuple[str, Path]] = individual
    if args.sources:
        pairs = []
        for item in args.sources:
            if "=" in item:
                tag, p = item.split("=", 1)
                pairs.append((tag.strip(), Path(p.strip())))
            else:
                p = Path(item.strip())
                pairs.append((p.stem, p))

    seen_urls: set[str] = set()
    merged_blocks: list[str] = ["#EXTM3U"]
    counts: dict[str, int] = {}

    for tag, path in pairs:
        items = parse_m3u_entries(path, tag)
        added = 0
        for url, meta, _ in items:
            cleaned = clean_stream_url(url)
            if not cleaned.lower().startswith(("http://", "https://")):
                continue
            u_key = key(cleaned)
            if u_key in seen_urls:
                continue
            seen_urls.add(u_key)
            merged_blocks.append(f"{meta}\n{cleaned}")
            added += 1
        counts[tag] = added
        print(f"[MERGE] {tag}: {added} unique entries from {path}")

    total = len(seen_urls)
    print(f"[MERGE] Total unique channels: {total}")

    if total < args.min_entries:
        print(f"[MERGE] Aborting write: total {total} < min-entries {args.min_entries}")
        return 1

    output_text = "\n".join(merged_blocks) + "\n"
    write_atomic(args.output, output_text)
    if args.no_check:
        return 0

    check_and_export(merged_blocks[1:], args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
