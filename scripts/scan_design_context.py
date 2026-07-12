#!/usr/bin/env python3
"""Inventory design-system evidence and consumption surfaces in a project."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


IGNORED_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "target", "dist", "build",
    ".next", ".nuxt", ".cache", ".venv", "venv", "__pycache__",
}
TEXT_SUFFIXES = {
    ".css", ".scss", ".sass", ".less", ".html", ".htm", ".js", ".jsx",
    ".ts", ".tsx", ".vue", ".svelte", ".json", ".yaml", ".yml", ".toml",
    ".md", ".mdx", ".swift", ".kt", ".kts", ".dart", ".xml",
}
ASSET_SUFFIXES = {
    ".svg", ".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif", ".ico",
    ".icns", ".woff", ".woff2", ".ttf", ".otf",
}
SIGNAL_NAMES = {
    "package.json", "tailwind.config.js", "tailwind.config.ts", "vite.config.ts",
    "next.config.js", "next.config.mjs", "astro.config.mjs", "pubspec.yaml",
    "Package.swift", "Cargo.toml", "build.gradle", "build.gradle.kts",
    "DESIGN.md", "design-tokens.json", "variables.css", "theme.css",
}
KEYWORDS = {
    "tailwind": ("tailwindcss", "@theme"),
    "react": ("react", "jsx"),
    "vue": ("vue",),
    "svelte": ("svelte",),
    "astryx": ("@astryxdesign/",),
    "storybook": ("@storybook/", ".stories."),
    "figma": ("figma", "code connect"),
    "design_tokens": ("$value", "$type", "design token"),
    "css_variables": ("--color-", "--font-", ":root"),
    "dark_mode": ("prefers-color-scheme", "data-theme", ".dark"),
    "accessibility": ("aria-", "focus-visible", "forced-colors"),
}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.is_file():
            yield path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--max-text-bytes", type=int, default=1_000_000)
    args = parser.parse_args()

    root = args.path.expanduser().resolve()
    if not root.exists():
        parser.error(f"path does not exist: {root}")
    if root.is_file():
        root = root.parent

    files = list(iter_files(root))
    suffixes = Counter(path.suffix.lower() or "<none>" for path in files)
    signals = []
    assets = []
    keyword_hits = {key: [] for key in KEYWORDS}

    for path in files:
        rel = str(path.relative_to(root))
        if path.name in SIGNAL_NAMES or "token" in path.name.lower() or "theme" in path.name.lower():
            signals.append(rel)
        if path.suffix.lower() in ASSET_SUFFIXES:
            assets.append(rel)
        if path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > args.max_text_bytes:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
        except OSError:
            continue
        for key, needles in KEYWORDS.items():
            if any(needle.lower() in text or needle.lower() in rel.lower() for needle in needles):
                if len(keyword_hits[key]) < 20:
                    keyword_hits[key].append(rel)

    report = {
        "root": str(root),
        "file_count": len(files),
        "extensions": dict(suffixes.most_common()),
        "design_and_build_signals": sorted(set(signals))[:200],
        "asset_count": len(assets),
        "asset_samples": sorted(assets)[:100],
        "technology_and_contract_evidence": {k: v for k, v in keyword_hits.items() if v},
        "next_actions": [
            "Read the detected manifests, design/token files, and primary UI entry points.",
            "Identify user workflows, target platforms, locales, and existing component conventions.",
            "Declare each design-system deliverable required, optional, not applicable, or external handoff.",
        ],
    }
    output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
