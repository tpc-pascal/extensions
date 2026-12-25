from pathlib import Path
import tempfile
import unittest

from scripts.repo.catalog_counts import category_entry_count, render_counts


class CatalogCountsTests(unittest.TestCase):
    def test_counts_direct_entries_and_ignores_hidden_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            catalog = Path(temp_dir)
            skills = catalog / "skills"
            (skills / "skill-one").mkdir(parents=True)
            (skills / "reference.md").write_text("# Reference\n", encoding="utf-8")
            (skills / ".gitkeep").touch()
            (skills / ".cache").mkdir()
            (skills / "skill-one" / "assets").mkdir()

            self.assertEqual(category_entry_count("skills", catalog), 2)

    def test_counts_notebook_folders_not_loose_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            catalog = Path(temp_dir)
            notebooks = catalog / "notebooks"
            (notebooks / "example").mkdir(parents=True)
            (notebooks / "loose.ipynb").touch()
            (notebooks / ".gitkeep").touch()

            self.assertEqual(category_entry_count("notebooks", catalog), 1)

    def test_adds_and_refreshes_entries_column_idempotently(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            catalog = Path(temp_dir)
            (catalog / "skills" / "skill-one").mkdir(parents=True)
            (catalog / "skills" / "reference.md").touch()
            (catalog / "providers").mkdir()
            (catalog / "providers" / "provider.md").touch()

            readme = (
                "# Example\n\n"
                "## Contents\n\n"
                "| Category | Purpose | Installation |\n"
                "| --- | --- | --- |\n"
                "| [`skills/`](catalog/skills/) | Skills | Copy them. |\n"
                "| [`providers/`](catalog/providers/) | Providers | Configure them. |\n\n"
                "## Validation\n"
            )

            rendered = render_counts(readme, catalog)
            self.assertIn(
                "| Category | Purpose | Installation | Entries |",
                rendered,
            )
            self.assertIn(
                "| [`skills/`](catalog/skills/) | Skills | Copy them. | 2 |",
                rendered,
            )
            self.assertIn(
                "| [`providers/`](catalog/providers/) | Providers | Configure them. | 1 |",
                rendered,
            )
            self.assertEqual(render_counts(rendered, catalog), rendered)

    def test_accepts_empty_contents_table_before_categories_are_scaffolded(self):
        readme = (
            "## Contents\n\n"
            "| Category | Purpose | Installation |\n"
            "| --- | --- | --- |\n\n"
            "## Validation\n"
        )

        rendered = render_counts(readme, Path("/missing/catalog"))

        self.assertIn(
            "| Category | Purpose | Installation | Entries |",
            rendered,
        )
        self.assertIn("| --- | --- | --- | --- |", rendered)


if __name__ == "__main__":
    unittest.main()
