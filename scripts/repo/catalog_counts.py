#!/usr/bin/env python3
"""Generate and validate the README Contents table.

The Contents section is an HTML <table> (between BEGIN/END markers) whose rows
give each category's purpose, installation, entry count, and a <details>
dropdown listing every entry. The dropdowns are rendered by the per-category
generators' `render_details_html`.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.repo import (
    readme_commands,
    readme_mcps,
    readme_notebooks,
    readme_plugins,
    readme_prompts,
    readme_providers,
    readme_skills,
)
from scripts.repo.readme_html import prose

CATALOG = ROOT / "catalog"
README = ROOT / "README.md"
BEGIN = "<!-- BEGIN GENERATED CONTENTS TABLE -->"
END = "<!-- END GENERATED CONTENTS TABLE -->"
HEADERS = ("Category", "Purpose", "Installation", "Entries", "Details")

CATEGORY_ORDER = [
    "skills",
    "plugins",
    "mcps",
    "commands",
    "prompts",
    "providers",
    "notebooks",
]

# category -> (Purpose, Installation) free text; backticks become <code>.
PROSE = {
    "skills": (
        "Reusable workflows and operating guidance",
        "Copy the skill directory into the host's skills directory; follow its"
        " `SKILL.md` for setup.",
    ),
    "plugins": (
        "Host integrations and plugins",
        "Install through the host's plugin mechanism; follow the bundle README.",
    ),
    "mcps": (
        "Model Context Protocol server definitions and integrations",
        "Register the server and its settings in an MCP-compatible client.",
    ),
    "commands": (
        "Reusable agent commands",
        "Copy the command file into the host's commands directory.",
    ),
    "prompts": (
        "Reusable agent prompts and instructions",
        "Add the prompt to the host's prompt library or workflow.",
    ),
    "providers": (
        "AI model provider references, base URLs, tiers, and key links",
        "Configure the listed base URL in the provider's client and use the"
        " linked key source.",
    ),
    "notebooks": (
        "AI notebook references and setup guides",
        "Follow the linked upstream notebook instructions in a compatible"
        " runtime.",
    ),
}

RENDERERS = {
    "skills": readme_skills.render_details_html,
    "plugins": readme_plugins.render_details_html,
    "mcps": readme_mcps.render_details_html,
    "commands": readme_commands.render_details_html,
    "prompts": readme_prompts.render_details_html,
    "providers": readme_providers.render_details_html,
    "notebooks": readme_notebooks.render_details_html,
}


def category_entry_count(category, catalog=CATALOG):
    directory = catalog / category
    if not directory.is_dir():
        return 0
    return len([e for e in directory.iterdir() if not e.name.startswith(".")])


def render_table(catalog=CATALOG):
    head = "".join(f"<th>{h}</th>" for h in HEADERS)
    rows = []
    for category in CATEGORY_ORDER:
        purpose, installation = PROSE[category]
        count = category_entry_count(category, catalog)
        category_cell = f'<a href="catalog/{category}/"><code>{category}/</code></a>'
        dropdown = RENDERERS[category](catalog / category)
        rows.append(
            "<tr>\n"
            f"<td>{category_cell}</td>\n"
            f"<td>{prose(purpose)}</td>\n"
            f"<td>{prose(installation)}</td>\n"
            f"<td>{count}</td>\n"
            f"<td>{dropdown}</td>\n"
            "</tr>"
        )
    return (
        "<table>\n"
        f"<thead>\n<tr>{head}</tr>\n</thead>\n"
        "<tbody>\n" + "\n".join(rows) + "\n</tbody>\n"
        "</table>"
    )


def render_readme(readme_text, catalog=CATALOG):
    """Replace the body of the `## Contents` section with the generated table."""
    lines = readme_text.split("\n")
    try:
        contents_idx = next(
            i for i, line in enumerate(lines) if line.strip() == "## Contents"
        )
    except StopIteration:
        raise ValueError("README.md: missing `## Contents` section")
    section_end = next(
        (i for i in range(contents_idx + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    block = ["", BEGIN, render_table(catalog), END, ""]
    return "\n".join(lines[: contents_idx + 1] + block + lines[section_end:])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--update",
        action="store_true",
        help="refresh the README Contents table from the catalog",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="fail if the README Contents table is stale",
    )
    args = parser.parse_args()

    current = README.read_text(encoding="utf-8")
    try:
        rendered = render_readme(current)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1

    if args.check:
        if current != rendered:
            print(
                "README.md: the Contents table is stale; run "
                "`python3 scripts/repo/catalog_counts.py --update`",
                file=sys.stderr,
            )
            return 1
        print("README.md: the Contents table is current")
        return 0

    if current != rendered:
        README.write_text(rendered, encoding="utf-8")
        print("README.md: refreshed the Contents table")
    else:
        print("README.md: the Contents table is already current")
    return 0


if __name__ == "__main__":
    sys.exit(main())