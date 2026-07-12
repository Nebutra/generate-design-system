#!/usr/bin/env python3
"""Validate a portable production Design System delivery folder."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


PLACEHOLDERS = re.compile(r"\b(TODO|FIXME|Lorem ipsum|replace me|placeholder (?:copy|text|content))\b", re.I)
LOCAL_REF = re.compile(r"(?:src|href)=[\"']([^\"']+)[\"']", re.I)


def dtcg_stats(node, path=""):
    leaves = 0
    malformed = []
    if isinstance(node, dict):
        if "$value" in node:
            leaves += 1
            if "$type" not in node:
                malformed.append(path or "<root>")
        else:
            for key, value in node.items():
                if key.startswith("$"):
                    continue
                child = f"{path}.{key}" if path else key
                child_leaves, child_bad = dtcg_stats(value, child)
                leaves += child_leaves
                malformed.extend(child_bad)
    return leaves, malformed


def check_html_refs(root: Path, html: Path):
    missing = []
    text = html.read_text(encoding="utf-8", errors="ignore")
    for ref in LOCAL_REF.findall(text):
        if ref.startswith(("http://", "https://", "data:", "#", "mailto:", "javascript:")):
            continue
        clean = ref.split("?", 1)[0].split("#", 1)[0]
        if clean and not (html.parent / clean).exists():
            missing.append(f"{html.relative_to(root)} -> {clean}")
    return missing


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--require-tailwind", action="store_true")
    parser.add_argument("--require-demo", action="store_true")
    parser.add_argument("--require-compact-extended", action="store_true")
    parser.add_argument("--require-adapter", action="append", default=[])
    args = parser.parse_args()

    root = args.directory.expanduser().resolve()
    errors = []
    warnings = []
    checks = []
    if not root.is_dir():
        parser.error(f"delivery directory does not exist: {root}")

    required = ["DESIGN.md", "design-tokens.json", "variables.css", "design-system.html"]
    if args.require_tailwind:
        required.append("tailwind-v4.css")
    if args.require_demo:
        required.append("demo.html")
    for adapter in args.require_adapter:
        required.append(adapter)
    for rel in required:
        if not (root / rel).exists():
            errors.append(f"missing required deliverable: {rel}")
        else:
            checks.append(f"present: {rel}")

    has_compact = (root / "compact").is_dir()
    has_extended = (root / "extended").is_dir()
    if args.require_compact_extended or has_compact or has_extended:
        if not has_compact or not has_extended:
            errors.append("compact/ and extended/ must be delivered together")
        else:
            for variant in ("compact", "extended"):
                for name in ("DESIGN.md", "design-tokens.json", "variables.css"):
                    if not (root / variant / name).is_file():
                        errors.append(f"missing variant file: {variant}/{name}")
            checks.append("compact/extended pair present")

    token_files = sorted(root.glob("**/*tokens*.json"))
    if not token_files:
        errors.append("no design token JSON files found")
    for path in token_files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid JSON: {path.relative_to(root)}: {exc}")
            continue
        leaves, malformed = dtcg_stats(data)
        if leaves == 0:
            warnings.append(f"no DTCG token leaves found: {path.relative_to(root)}")
        if malformed:
            warnings.append(f"tokens missing $type in {path.relative_to(root)}: {', '.join(malformed[:8])}")
        checks.append(f"JSON parsed: {path.relative_to(root)} ({leaves} token leaves)")

    html_files = sorted(root.glob("*.html"))
    for path in html_files:
        for missing in check_html_refs(root, path):
            errors.append(f"missing local reference: {missing}")
        checks.append(f"local references checked: {path.name}")

    explorer = root / "design-system.html"
    if explorer.exists():
        text = explorer.read_text(encoding="utf-8", errors="ignore")
        for marker, label in (("data-copy", "token copy affordance"), ("download", "download affordance"), ("focus-visible", "keyboard focus styling")):
            if marker not in text:
                warnings.append(f"explorer may be missing {label}")

    text_files = [
        path for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() in {".md", ".css", ".html", ".js", ".ts", ".tsx", ".json"}
    ]
    for path in text_files:
        if path.stat().st_size > 2_000_000:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        match = PLACEHOLDERS.search(text)
        if match:
            warnings.append(f"possible placeholder in {path.relative_to(root)}: {match.group(0)}")

    fonts = list(root.glob("assets/**/*.woff2")) + list(root.glob("assets/**/*.woff"))
    if fonts:
        licenses = list(root.glob("assets/**/LICENSE*")) + list(root.glob("assets/**/*license*"))
        if not licenses:
            errors.append("font assets are bundled without a license file under assets/")
        checks.append(f"font assets: {len(fonts)}; license files: {len(licenses)}")

    result = {
        "directory": str(root),
        "status": "PASS" if not errors else "FAIL",
        "checks": checks,
        "warnings": sorted(set(warnings)),
        "errors": sorted(set(errors)),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
