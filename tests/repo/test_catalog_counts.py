import tempfile
import unittest
from pathlib import Path

from scripts.providers.providers import Provider, render_provider
from scripts.repo.catalog_counts import (
    CATEGORY_ORDER,
    category_entry_count,
    render_readme,
    render_table,
)

LOOSE_CATEGORIES = ("skills", "plugins", "mcps", "commands", "prompts", "notebooks")


def populate(catalog):
    """Create one entry per category; providers need a valid record file."""
    for category in LOOSE_CATEGORIES:
        directory = catalog / category
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.md").write_text("# `entry`\n", encoding="utf-8")
    providers = catalog / "providers"
    providers.mkdir(parents=True, exist_ok=True)
    provider = Provider(
        name="AlphaAI",
        base_url="https://alphaai.example/v1",
        tier="Free — 1 token — Once",
        get_key="https://alphaai.example/key",
    )
    (providers / "alphaai.md").write_text(
        render_provider(provider), encoding="utf-8"
    )
    return catalog


class CategoryEntryCountTests(unittest.TestCase):
    def test_counts_direct_entries_and_ignores_hidden_files(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = Path(temp)
            skills = catalog / "skills"
            (skills / "skill-one").mkdir(parents=True)
            (skills / "reference.md").write_text("# Reference\n", encoding="utf-8")
            (skills / ".gitkeep").touch()
            (skills / ".cache").mkdir()
            (skills / "skill-one" / "assets").mkdir()
            self.assertEqual(category_entry_count("skills", catalog), 2)

    def test_missing_category_counts_zero(self):
        with tempfile.TemporaryDirectory() as temp:
            self.assertEqual(category_entry_count("nope", Path(temp)), 0)


class ContentsTableTests(unittest.TestCase):
    def test_render_table_has_every_category_with_count_and_dropdown(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = populate(Path(temp))
            table = render_table(catalog)
            self.assertTrue(table.startswith("<table>"))
            self.assertTrue(table.rstrip().endswith("</table>"))
            for category in CATEGORY_ORDER:
                self.assertIn(f'href="catalog/{category}/"', table)
                self.assertIn(f"<code>{category}/</code>", table)
            # one dropdown per category, each showing the single entry
            self.assertEqual(table.count("<details>"), len(CATEGORY_ORDER))
            self.assertEqual(table.count("<summary>#</summary>"), len(CATEGORY_ORDER))
            self.assertIn("<td>AlphaAI</td>", table)

    def test_render_table_counts_match_catalog(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = Path(temp)
            (catalog / "mcps").mkdir()
            (catalog / "mcps" / "a.md").write_text("# `a`\n", encoding="utf-8")
            (catalog / "mcps" / "b.md").write_text("# `b`\n", encoding="utf-8")
            table = render_table(catalog)
            self.assertEqual(category_entry_count("mcps", catalog), 2)
            # the count now lives in the Entries cell of the mcps row
            mcps_idx = table.index('href="catalog/mcps/"')
            self.assertIn("<td>2</td>", table[mcps_idx : mcps_idx + 400])

    def test_render_readme_replaces_contents_section_idempotently(self):
        readme = (
            "# Doc\n\n## Contents\n\nstale | markdown | table\n\n"
            "<!-- BEGIN GENERATED SKILLS TABLE -->\nold block\n"
            "<!-- END GENERATED SKILLS TABLE -->\n\n## Validation\n\nbody\n"
        )
        with tempfile.TemporaryDirectory() as temp:
            catalog = populate(Path(temp))
            rendered = render_readme(readme, catalog)
            self.assertIn("## Contents", rendered)
            self.assertIn("<!-- BEGIN GENERATED CONTENTS TABLE -->", rendered)
            self.assertIn("<!-- END GENERATED CONTENTS TABLE -->", rendered)
            self.assertIn("## Validation", rendered)
            # old markdown table and old per-category block are gone
            self.assertNotIn("stale | markdown | table", rendered)
            self.assertNotIn("BEGIN GENERATED SKILLS TABLE", rendered)
            self.assertEqual(render_readme(rendered, catalog), rendered)

    def test_render_readme_requires_contents_heading(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                render_readme("# Doc\n\n## No Contents\n", Path(temp))


if __name__ == "__main__":
    unittest.main()