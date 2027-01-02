#!/usr/bin/env python3
"""Parse the commands catalog and render its README Contents dropdown as HTML.

Command entries are Markdown files whose YAML frontmatter carries a
`description:`; each row pairs the command name (the file stem) with that
description.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.repo.readme_html import code, details, esc, table, truncate

COMMANDS_DIR = ROOT / "catalog" / "commands"
HEADERS = ("Name", "Description")
SUMMARY_LIMIT = 160


def parse_command(path):
    text = path.read_text(encoding="utf-8")
    description = ""
    parts = text.split("---\n", 2)
    if len(parts) == 3 and parts[0] == "":
        desc_match = re.search(r"^description:\s*(.+?)\s*$", parts[1], re.M)
        if desc_match:
            description = " ".join(desc_match.group(1).split())
    return path.stem, description


def load_commands(catalog=COMMANDS_DIR):
    if not catalog.is_dir():
        return []
    entries = [parse_command(path) for path in sorted(catalog.glob("*.md"))]
    entries.sort(key=lambda entry: entry[0].casefold())
    return entries


def render_details_html(catalog=COMMANDS_DIR):
    entries = load_commands(catalog)
    rows = [
        [code(name), esc(truncate(description, SUMMARY_LIMIT)) if description else "—"]
        for name, description in entries
    ]
    return details("#", table(HEADERS, rows))