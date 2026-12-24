"""
Inspect which Python scripts and GitHub Actions workflows currently produce or reference .m3u files.
Usage:
    python map_m3u_producers.py
"""
from __future__ import annotations

import ast
import json
import os
import re
from pathlib import Path

SKIP_DIRS = {
    ".git",
    ".pruner_snapshots",
    "__pycache__",
    ".pytest_cache",
    "node_modules",
    ".venv",
    "venv",
}

M3U_PATTERN = re.compile(r"""[A-Za-z0-9_./-]*\.m3u8?""", re.IGNORECASE)


def iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in sorted(filenames):
            files.append(Path(dirpath) / fname)
    return files


def extract_m3u_literals_python(path: Path, text: str) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    try:
        tree = ast.parse(text)
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                for m in M3U_PATTERN.findall(node.value):
                    found.append((getattr(node, "lineno", 0), m))
    except SyntaxError:
        pass

    if not found:
        for lineno, line in enumerate(text.splitlines(), start=1):
            for m in M3U_PATTERN.findall(line):
                found.append((lineno, m))
    return found


def main() -> int:
    root = Path(".").resolve()
    files = iter_repo_files(root)

    py_files = [p for p in files if p.suffix.lower() == ".py" and p.name != "map_m3u_producers.py"]
    wf_files = [p for p in files if ".github" in p.parts and "workflows" in p.parts and p.suffix.lower() in {".yml", ".yaml"}]
    m3u_files = [p for p in files if p.suffix.lower() in {".m3u", ".m3u8"}]

    script_map: dict[str, list[dict[str, object]]] = {}
    for p in py_files:
        rel = p.relative_to(root).as_posix()
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        refs = extract_m3u_literals_python(p, text)
        if not refs:
            continue
        lines = text.splitlines()
        entries = []
        for lineno, m3u_name in sorted(set(refs)):
            ctx = lines[lineno - 1].strip() if 1 <= lineno <= len(lines) else ""
            is_write = any(
                k in ctx.lower()
                for k in ("write_text", "open(", "output", "out_path", "save", "playlist_path", "target", "export")
            )
            entries.append({
                "m3u": m3u_name,
                "line": lineno,
                "role": "write/output-candidate" if is_write else "reference",
                "snippet": ctx[:160],
            })
        script_map[rel] = entries

    workflow_map: dict[str, list[dict[str, object]]] = {}
    for p in wf_files:
        rel = p.relative_to(root).as_posix()
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        entries = []
        for lineno, line in enumerate(text.splitlines(), start=1):
            matches = M3U_PATTERN.findall(line)
            if matches:
                entries.append({
                    "line": lineno,
                    "m3u_list": sorted(set(matches)),
                    "snippet": line.strip()[:160],
                })
        if entries:
            workflow_map[rel] = entries

    existing_m3u_info = []
    for p in m3u_files:
        rel = p.relative_to(root).as_posix()
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            extinf_count = sum(1 for ln in txt.splitlines() if ln.strip().startswith("#EXTINF"))
            size_bytes = p.stat().st_size
        except Exception:
            extinf_count = -1
            size_bytes = -1
        existing_m3u_info.append({
            "file": rel,
            "extinf": extinf_count,
            "bytes": size_bytes,
        })

    # Build Markdown report
    md_lines = [
        "# M3U Producers & Workflow Map",
        "",
        "## 1. Existing M3U Files in Repo",
        "| File | #EXTINF Count | Bytes |",
        "|---|---:|---:|",
    ]
    for item in existing_m3u_info:
        md_lines.append(f"| `{item['file']}` | {item['extinf']} | {item['bytes']} |")

    md_lines.extend(["", "## 2. Python Scripts -> M3U References", ""])
    if not script_map:
        md_lines.append("_No .m3u references found in Python scripts._")
    else:
        for script_rel, entries in sorted(script_map.items()):
            md_lines.append(f"### `{script_rel}`")
            for e in entries:
                md_lines.append(f"- Line {e['line']} (`{e['role']}`): `{e['m3u']}` — `{e['snippet']}`")
            md_lines.append("")

    md_lines.extend(["## 3. GitHub Actions Workflows -> M3U References", ""])
    if not workflow_map:
        md_lines.append("_No .m3u references found in workflows._")
    else:
        for wf_rel, entries in sorted(workflow_map.items()):
            md_lines.append(f"### `{wf_rel}`")
            for e in entries:
                md_lines.append(f"- Line {e['line']}: `{', '.join(e['m3u_list'])}` — `{e['snippet']}`")
            md_lines.append("")

    md_text = "\n".join(md_lines).strip() + "\n"
    (root / "m3u_producer_map.md").write_text(md_text, encoding="utf-8")

    json_payload = {
        "existing_m3u": existing_m3u_info,
        "python_scripts": script_map,
        "workflows": workflow_map,
    }
    (root / "m3u_producer_map.json").write_text(json.dumps(json_payload, indent=2), encoding="utf-8")

    print(md_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
