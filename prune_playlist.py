import os
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

INPUT_M3U = Path(os.getenv("PRUNE_INPUT_M3U", "playlist.m3u"))
OUTPUT_M3U = Path(os.getenv("PRUNE_OUTPUT_M3U", "playlist.m3u"))
BACKUP_M3U = Path(os.getenv("PRUNE_BACKUP_M3U", "playlist.last_good.m3u"))

MIN_KEEP_RATIO = max(0.50, min(0.99, float(os.getenv("PRUNE_MIN_KEEP_RATIO", "0.85"))))
MAX_NETWORK_FAIL_RATIO = max(0.10, min(0.95, float(os.getenv("PRUNE_MAX_NET_FAIL_RATIO", "0.50"))))
HOST_FAILURE_THRESHOLD = max(0.50, min(1.0, float(os.getenv("PRUNE_HOST_FAIL_THRESHOLD", "0.80"))))
MIN_HOST_SAMPLES_FOR_GUARD = max(3, int(os.getenv("PRUNE_MIN_HOST_SAMPLES", "5")))
MAX_WORKERS = max(4, min(32, int(os.getenv("PRUNE_WORKERS", "16"))))
REQUEST_TIMEOUT = max(3, min(20, int(os.getenv("PRUNE_TIMEOUT", "7"))))

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE


def log(msg):
    print(msg, flush=True)


def parse_m3u_entries(text):
    entries = []
    pending_extinf = None
    pending_extvlcopt = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF:"):
            pending_extinf = line
            pending_extvlcopt = []
        elif line.startswith("#EXTVLCOPT:"):
            pending_extvlcopt.append(line)
        elif line.startswith("#"):
            continue
        else:
            if line.startswith(("http://", "https://")):
                entries.append({
                    "extinf": pending_extinf or "#EXTINF:-1,Stream",
                    "vlcopt": list(pending_extvlcopt),
                    "url": line,
                })
            pending_extinf = None
            pending_extvlcopt = []

    return entries


def check_single_stream(url, timeout=REQUEST_TIMEOUT):
    host = (urllib.parse.urlparse(url).hostname or "").lower()
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": UA, "Range": "bytes=0-1023"},
                method=method,
            )
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                status = getattr(resp, "status", 200)
                if status in (200, 206):
                    return {"url": url, "host": host, "alive": True, "reason": "ok", "http_429": False, "net_error": False}
                if status == 429:
                    return {"url": url, "host": host, "alive": False, "reason": "http_429", "http_429": True, "net_error": False}
                if method == "HEAD" and status in (403, 405):
                    continue
                return {"url": url, "host": host, "alive": False, "reason": f"http_{status}", "http_429": False, "net_error": False}
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                return {"url": url, "host": host, "alive": False, "reason": "http_429", "http_429": True, "net_error": False}
            if method == "HEAD" and exc.code in (403, 405):
                continue
            return {"url": url, "host": host, "alive": False, "reason": f"http_{exc.code}", "http_429": False, "net_error": False}
        except (urllib.error.URLError, TimeoutError, ssl.SSLError, OSError):
            if method == "HEAD":
                continue
            return {"url": url, "host": host, "alive": False, "reason": "network_error", "http_429": False, "net_error": True}
        except Exception:
            return {"url": url, "host": host, "alive": False, "reason": "unknown_error", "http_429": True, "net_error": False}

    return {"url": url, "host": host, "alive": False, "reason": "unreachable", "http_429": False, "net_error": True}


def format_m3u(kept_entries):
    lines = ["#EXTM3U"]
    for item in kept_entries:
        lines.append(item["extinf"])
        for opt in item.get("vlcopt", []):
            lines.append(opt)
        lines.append(item["url"])
    return "\n".join(lines) + "\n"


def write_atomic(target_path, content):
    target_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target_path.with_name(f".{target_path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(content, encoding="utf-8")
    tmp_path.replace(target_path)


def prune_playlist():
    if not INPUT_M3U.exists():
        log(f"[PruneGuard] Input playlist not found: {INPUT_M3U}. Skipping.")
        return

    original_text = INPUT_M3U.read_text(encoding="utf-8", errors="ignore")
    entries = parse_m3u_entries(original_text)
    total_count = len(entries)

    if total_count == 0:
        log("[PruneGuard] Input playlist has 0 stream entries. Skipping to protect existing data.")
        return

    results_by_url = {}
    net_errors = 0
    rate_limit_429 = 0
    host_totals = defaultdict(int)
    host_failures = defaultdict(int)

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(check_single_stream, item["url"]): item["url"] for item in entries}
        for fut in as_completed(futures):
            res = fut.result()
            u = res["url"]
            h = res["host"]
            results_by_url[u] = res
            host_totals[h] += 1
            if not res["alive"]:
                host_failures[h] += 1
            if res["net_error"]:
                net_errors += 1
            if res["http_429"]:
                rate_limit_429 += 1

    net_fail_ratio = net_errors / total_count
    if rate_limit_429 > 0:
        log(f"[PruneGuard] ABORT: Detected HTTP 429 rate-limiting ({rate_limit_429} hits). Preserving existing playlist.")
        return

    if net_fail_ratio >= MAX_NETWORK_FAIL_RATIO:
        log(
            f"[PruneGuard] ABORT: Network failure ratio {net_fail_ratio:.1%} >= {MAX_NETWORK_FAIL_RATIO:.1%} "
            f"({net_errors}/{total_count}). Preserving existing playlist."
        )
        return

    failed_hosts = set()
    for host_name, h_total in host_totals.items():
        if h_total >= MIN_HOST_SAMPLES_FOR_GUARD:
            h_fail_ratio = host_failures[host_name] / h_total
            if h_fail_ratio >= HOST_FAILURE_THRESHOLD:
                failed_hosts.add(host_name)

    if failed_hosts:
        log(
            f"[PruneGuard] ABORT: Host-wide failure detected on {len(failed_hosts)} host(s): "
            f"{sorted(failed_hosts)[:8]}. Preserving existing playlist."
        )
        return

    kept_entries = []
    for item in entries:
        res = results_by_url.get(item["url"])
        if res and res["alive"]:
            kept_entries.append(item)

    alive_count = len(kept_entries)
    keep_ratio = alive_count / total_count

    if keep_ratio < MIN_KEEP_RATIO:
        log(
            f"[PruneGuard] ABORT: Keep ratio {keep_ratio:.1%} ({alive_count}/{total_count}) is below "
            f"MIN_KEEP_RATIO ({MIN_KEEP_RATIO:.1%}). Would drop {total_count - alive_count} streams. Preserving existing playlist."
        )
        return

    if not BACKUP_M3U.exists():
        write_atomic(BACKUP_M3U, original_text)

    pruned_text = format_m3u(kept_entries)
    write_atomic(OUTPUT_M3U, pruned_text)
    write_atomic(BACKUP_M3U, pruned_text)

    log(
        f"[PruneGuard] SUCCESS: Kept {alive_count}/{total_count} streams ({keep_ratio:.1%}), "
        f"removed {total_count - alive_count}."
    )


if __name__ == "__main__":
    start_ts = time.time()
    prune_playlist()
    log(f"[PruneGuard] Completed in {time.time() - start_ts:.2f}s.")
