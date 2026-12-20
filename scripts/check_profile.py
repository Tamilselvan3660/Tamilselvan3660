#!/usr/bin/env python3
"""Validate a GitHub profile repository without making network calls or edits."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

MARKDOWN_LINK_RE = re.compile(
    r"!?\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))", re.MULTILINE
)
HTML_ATTR_RE = re.compile(
    r"<(?:img|source|a)\b[^>]*?\b(?:src|srcset|href)\s*=\s*['\"]([^'\"]+)['\"]",
    re.IGNORECASE | re.DOTALL,
)
SECRET_PATTERNS = [
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def tracked_files() -> list[Path]:
    """Prefer Git's tracked-file list so .git and ignored files are excluded."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=ROOT,
            check=True,
            capture_output=True,
        )
        names = [item for item in result.stdout.decode().split("\0") if item]
        return [ROOT / name for name in names if (ROOT / name).is_file()]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]


def readme_targets(text: str) -> list[str]:
    targets: list[str] = []
    for match in MARKDOWN_LINK_RE.finditer(text):
        target = match.group(1) or match.group(2)
        if target:
            targets.append(target)
    for match in HTML_ATTR_RE.finditer(text):
        raw = match.group(1)
        # srcset may contain several URL + descriptor pairs.
        for candidate in raw.split(","):
            parts = candidate.strip().split()
            if parts:
                targets.append(parts[0])
    return targets


def is_external(target: str) -> bool:
    parsed = urlsplit(target)
    return bool(parsed.scheme or target.startswith("//") or target.startswith("#"))


def check_local_links(text: str, errors: list[str]) -> None:
    for target in readme_targets(text):
        if is_external(target):
            continue
        clean_path = unquote(urlsplit(target).path)
        if not clean_path:
            continue
        candidate = (ROOT / clean_path).resolve()
        try:
            candidate.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"README link escapes repository root: {target}")
            continue
        if not candidate.exists():
            errors.append(f"README local link does not exist: {target}")


def check_svg_files(files: list[Path], errors: list[str]) -> int:
    count = 0
    for path in files:
        if path.suffix.lower() != ".svg":
            continue
        try:
            ET.parse(path)
            count += 1
        except ET.ParseError as exc:
            errors.append(f"Invalid SVG XML: {path.relative_to(ROOT)} ({exc})")
    return count


def check_secrets(files: list[Path], errors: list[str]) -> int:
    scanned = 0
    for path in files:
        try:
            raw = path.read_bytes()
        except OSError as exc:
            errors.append(f"Could not read {path.relative_to(ROOT)}: {exc}")
            continue
        if b"\0" in raw[:8192]:
            continue  # Binary file.
        scanned += 1
        text = raw.decode("utf-8", errors="replace")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(
                    f"Possible credential/private key pattern in {path.relative_to(ROOT)}; inspect and rotate if real."
                )
                break
    return scanned


def check_source_syntax(files: list[Path], errors: list[str]) -> tuple[int, int]:
    js_count = 0
    shell_count = 0
    node = shutil.which("node")
    bash = shutil.which("bash")
    for path in files:
        rel = path.relative_to(ROOT)
        if node and path.suffix.lower() in {".js", ".cjs", ".mjs"}:
            result = subprocess.run([node, "--check", str(path)], capture_output=True, text=True)
            js_count += 1
            if result.returncode:
                errors.append(f"JavaScript syntax error in {rel}: {result.stderr.strip()}")
        if bash and path.suffix.lower() == ".sh":
            result = subprocess.run([bash, "-n", str(path)], capture_output=True, text=True)
            shell_count += 1
            if result.returncode:
                errors.append(f"Shell syntax error in {rel}: {result.stderr.strip()}")
    return js_count, shell_count


def main() -> int:
    errors: list[str] = []
    if not README.is_file():
        print("ERROR: README.md is missing at the repository root.")
        return 1

    readme_text = README.read_text(encoding="utf-8", errors="replace")
    files = tracked_files()
    check_local_links(readme_text, errors)
    svg_count = check_svg_files(files, errors)
    scanned_count = check_secrets(files, errors)
    js_count, shell_count = check_source_syntax(files, errors)

    print("Profile repository validation")
    print(f"- Tracked files inspected: {len(files)}")
    print(f"- SVG assets parsed: {svg_count}")
    print(f"- Text files scanned for common secret patterns: {scanned_count}")
    print(f"- JavaScript files syntax-checked: {js_count}")
    print(f"- Shell scripts syntax-checked: {shell_count}")
    print("- README local links: checked")

    if errors:
        print("\nValidation issues:")
        for item in errors:
            print(f"::error::{item}")
        print(f"\nFAILED: {len(errors)} issue(s) found.")
        return 1

    print("\nPASSED: no issues found by these checks.")
    print("Note: this lightweight scanner is not a replacement for GitHub secret scanning.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
