#!/usr/bin/env python3
"""Parse the skills catalog and render its README Contents dropdown as HTML.

The skills catalog mixes reference `.md` files (an H1 with a backticked name
plus a `## Functionality` section) and first-party skill folders (`SKILL.md`
with YAML frontmatter). Both become Name | Description rows.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.repo.readme_html import code, details, esc, table, truncate

SKILLS_DIR = ROOT / "catalog" / "skills"
HEADERS = ("Name", "Description")
SUMMARY_LIMIT = 160


def parse_frontmatter(text):
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0] != "":
        return None, ""
    front = parts[1]
    name_match = re.search(r"^name:\s*(.+?)\s*$", front, re.M)
    desc_match = re.search(r"^description:\s*(.+?)\s*$", front, re.M)
    name = name_match.group(1).strip() if name_match else None
    description = " ".join(desc_match.group(1).split()) if desc_match else ""
    return name, description


def parse_skill_md(path):
    text = path.read_text(encoding="utf-8")
    name_match = re.search(r"^# `([^`\n]+)`", text, re.M)
    name = name_match.group(1) if name_match else path.stem
    desc_match = re.search(
        r"^## Functionality\s*\n+(.*?)(?:\n\s*\n|\Z)", text, re.M | re.S
    )
    description = " ".join(desc_match.group(1).split()) if desc_match else ""
    return name, description


def parse_skill_folder(path):
    skill_md = path / "SKILL.md"
    if not skill_md.is_file():
        return None
    name, description = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    return name or path.name, description


def load_skills(catalog=SKILLS_DIR):
    if not catalog.is_dir():
        return []
    entries = []
    for path in sorted(catalog.iterdir()):
        if path.name.startswith("."):
            continue
        if path.is_dir():
            entry = parse_skill_folder(path)
        elif path.suffix == ".md":
            entry = parse_skill_md(path)
        else:
            entry = None
        if entry:
            entries.append(entry)
    entries.sort(key=lambda entry: entry[0].casefold())
    return entries


def render_details_html(catalog=SKILLS_DIR):
    entries = load_skills(catalog)
    rows = [
        [code(name), esc(truncate(description, SUMMARY_LIMIT)) if description else "—"]
        for name, description in entries
    ]
    return details("#", table(HEADERS, rows))