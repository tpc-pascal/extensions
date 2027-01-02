#!/usr/bin/env python3
"""Parse the notebooks catalog and render its README Contents dropdown as HTML."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.repo.readme_html import code, details, esc, link, table, truncate

NOTEBOOKS_DIR = ROOT / "catalog" / "notebooks"
HEADERS = ("Name", "Upstream", "Functionality")
SUMMARY_LIMIT = 120


def parse_notebook(path):
    text = path.read_text(encoding="utf-8")
    name_match = re.search(r"^# `([^`\n]+)`", text, re.M)
    name = name_match.group(1) if name_match else path.stem
    upstream_match = re.search(r"^## Upstream\s*\n+\s*(\S+)", text, re.M)
    upstream = upstream_match.group(1) if upstream_match else ""
    func_match = re.search(
        r"^## Functionality\s*\n+(.*?)(?:\n\s*\n|\Z)", text, re.M | re.S
    )
    functionality = " ".join(func_match.group(1).split()) if func_match else ""
    return name, upstream, functionality


def load_notebooks(catalog=NOTEBOOKS_DIR):
    if not catalog.is_dir():
        return []
    entries = [parse_notebook(path) for path in sorted(catalog.glob("*.md"))]
    entries.sort(key=lambda entry: entry[0].casefold())
    return entries


def render_details_html(catalog=NOTEBOOKS_DIR):
    entries = load_notebooks(catalog)
    rows = [
        [
            code(name),
            link(upstream) if upstream else "—",
            esc(truncate(functionality, SUMMARY_LIMIT)) if functionality else "—",
        ]
        for name, upstream, functionality in entries
    ]
    return details("#", table(HEADERS, rows))