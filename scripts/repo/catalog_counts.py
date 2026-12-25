#!/usr/bin/env python3
"""Generate and validate the entry counts in the README Contents table."""

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "catalog"
README = ROOT / "README.md"
CATEGORY_ROW_RE = re.compile(
    r"^\|\s*\[`(?P<category>[a-z][a-z0-9-]*)/`\]"
    r"\(catalog/(?P=category)/\)\s*\|"
)
HEADER = ["Category", "Purpose", "Installation", "Entries"]


def category_entry_count(category, catalog=CATALOG):
    directory = catalog / category
    if not directory.is_dir():
        return 0

    entries = [entry for entry in directory.iterdir() if not entry.name.startswith(".")]
    if category == "notebooks":
        entries = [entry for entry in entries if entry.is_dir()]
    return len(entries)


def _cells(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _table_row(cells):
    return "| " + " | ".join(cells) + " |"


def render_counts(readme_text, catalog=CATALOG):
    lines = readme_text.splitlines()
    contents_index = next(
        (index for index, line in enumerate(lines) if line.strip() == "## Contents"),
        None,
    )
    if contents_index is None:
        raise ValueError("README.md: missing `## Contents` section")

    section_end = next(
        (
            index
            for index in range(contents_index + 1, len(lines))
            if lines[index].startswith("## ")
        ),
        len(lines),
    )
    header_index = next(
        (
            index
            for index in range(contents_index + 1, section_end)
            if lines[index].startswith("|")
        ),
        None,
    )
    if header_index is None:
        raise ValueError("README.md: missing Contents table")

    header = _cells(lines[header_index])
    if header == HEADER[:3]:
        header.append(HEADER[3])
    elif header != HEADER:
        raise ValueError("README.md: Contents table must end with an `Entries` column")
    lines[header_index] = _table_row(header)

    separator_index = header_index + 1
    if separator_index >= section_end or not lines[separator_index].startswith("|"):
        raise ValueError("README.md: Contents table is missing its separator row")
    separator = _cells(lines[separator_index])
    if len(separator) == 3:
        separator.append("---")
    elif len(separator) != 4:
        raise ValueError("README.md: Contents table separator must have four columns")
    lines[separator_index] = _table_row(separator)

    seen = set()
    row_index = separator_index + 1
    while row_index < section_end and lines[row_index].strip().startswith("|"):
        line = lines[row_index]
        match = CATEGORY_ROW_RE.match(line)
        if not match:
            raise ValueError(f"README.md: unrecognized Contents row: {line}")

        category = match.group("category")
        if category in seen:
            raise ValueError(f"README.md: duplicate Contents row for `{category}`")
        seen.add(category)

        cells = _cells(line)
        if len(cells) == 3:
            cells.append(str(category_entry_count(category, catalog)))
        elif len(cells) == 4:
            cells[3] = str(category_entry_count(category, catalog))
        else:
            raise ValueError(
                f"README.md: Contents row for `{category}` must have four columns"
            )
        lines[row_index] = _table_row(cells)
        row_index += 1

    rendered = "\n".join(lines)
    return rendered + ("\n" if readme_text.endswith("\n") else "")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--update",
        action="store_true",
        help="refresh the README Contents counts from catalog entries",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="fail if README Contents counts are stale",
    )
    args = parser.parse_args()

    current = README.read_text(encoding="utf-8")
    try:
        rendered = render_counts(current)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1

    if args.check:
        if current != rendered:
            print(
                "README.md: category entry counts are stale; run "
                "`python3 scripts/repo/catalog_counts.py --update`",
                file=sys.stderr,
            )
            return 1
        print("README.md: category entry counts are current")
        return 0

    if current != rendered:
        README.write_text(rendered, encoding="utf-8")
        print("README.md: refreshed category entry counts")
    else:
        print("README.md: category entry counts are already current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
