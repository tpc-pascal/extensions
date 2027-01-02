#!/usr/bin/env python3
"""Shared HTML rendering helpers for the README Contents aggregate tables.

Generators parse their catalog into rows of cells; the cells are rendered to
HTML here (escaped, with optional code/link markup) and wrapped in a
<details> dropdown. catalog_counts.py assembles those dropdowns into the
single HTML Contents table.
"""

import html


def esc(value):
    """HTML-escape text content (quotes left alone; used inside element text)."""
    return html.escape(str(value), quote=False)


def attr(value):
    """HTML-escape a value used inside an attribute (quotes escaped)."""
    return html.escape(str(value), quote=True)


def code(value):
    return f"<code>{esc(value)}</code>"


def link(url, label=None):
    text = label if label is not None else url
    return f'<a href="{attr(url)}">{esc(text)}</a>'


def table(headers, rows):
    """Build an HTML table. `rows` cells are pre-rendered HTML strings."""
    head = "".join(f"<th>{esc(h)}</th>" for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
        for row in rows
    )
    return (
        "<table>\n"
        f"<thead>\n<tr>{head}</tr>\n</thead>\n"
        f"<tbody>\n{body}\n</tbody>\n"
        "</table>"
    )


def details(summary, inner):
    """Wrap rendered content in a collapsible <details> dropdown."""
    return f"<details>\n<summary>{esc(summary)}</summary>\n{inner}\n</details>"


def truncate(value, limit):
    """Collapse whitespace and truncate to a word boundary, appending an ellipsis."""
    value = " ".join(str(value).split())
    if len(value) <= limit:
        return value
    cut = value[:limit].rsplit(" ", 1)[0]
    return cut.rstrip(",.;:") + "…"


def prose(text):
    """Render free-text prose: escape HTML, but turn `code` spans into <code>.

    Used for the Contents Purpose/Installation columns, which contain inline
    backtick code (e.g. `SKILL.md`) that must survive into HTML.
    """
    parts = str(text).split("`")
    out = []
    for i, part in enumerate(parts):
        out.append(f"<code>{esc(part)}</code>" if i % 2 else esc(part))
    return "".join(out)