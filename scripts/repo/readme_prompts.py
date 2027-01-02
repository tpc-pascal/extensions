#!/usr/bin/env python3
"""Parse the prompts catalog and render its README Contents dropdown as HTML.

Prompt entries are free-form Markdown files: an H1 title followed by the prompt
body. Each row pairs the prompt's file stem with a short summary of the body.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.repo.readme_html import code, details, esc, table, truncate

PROMPTS_DIR = ROOT / "catalog" / "prompts"
HEADERS = ("Name", "Summary")
SUMMARY_LIMIT = 160


def parse_prompt(path):
    text = path.read_text(encoding="utf-8")
    body = re.sub(r"^#[^\n]*\n+", "", text, count=1)
    summary = " ".join(body.split())
    return path.stem, summary


def load_prompts(catalog=PROMPTS_DIR):
    if not catalog.is_dir():
        return []
    entries = [parse_prompt(path) for path in sorted(catalog.glob("*.md"))]
    entries.sort(key=lambda entry: entry[0].casefold())
    return entries


def render_details_html(catalog=PROMPTS_DIR):
    entries = load_prompts(catalog)
    rows = [
        [code(name), esc(truncate(summary, SUMMARY_LIMIT)) if summary else "—"]
        for name, summary in entries
    ]
    return details("#", table(HEADERS, rows))