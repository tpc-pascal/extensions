from pathlib import Path
import tempfile
import unittest

from scripts.repo.check import notebook_entry_errors


class NotebookCatalogTests(unittest.TestCase):
    def test_accepts_complete_notebook_folder_with_extra_assets(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            notebooks = root / "catalog" / "notebooks"
            entry = notebooks / "example"
            (entry / "worker").mkdir(parents=True)
            (entry / "notebook.ipynb").write_text("{}", encoding="utf-8")
            (entry / "README.md").write_text("# Example\n", encoding="utf-8")
            (entry / "index.html").write_text("<!doctype html>\n", encoding="utf-8")
            (entry / "worker" / "worker.js").write_text("", encoding="utf-8")

            self.assertEqual(notebook_entry_errors(notebooks, root), [])

    def test_reports_missing_required_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            notebooks = root / "catalog" / "notebooks"
            entry = notebooks / "example"
            entry.mkdir(parents=True)

            errors = notebook_entry_errors(notebooks, root)

        self.assertIn(
            "catalog/notebooks/example/README.md: missing required file",
            errors,
        )
        self.assertIn(
            "catalog/notebooks/example/notebook.ipynb: missing required file",
            errors,
        )
        self.assertIn(
            "catalog/notebooks/example/index.html: missing required file",
            errors,
        )

    def test_rejects_notebook_files_outside_entry_folders(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            notebooks = root / "catalog" / "notebooks"
            notebooks.mkdir(parents=True)
            (notebooks / "loose.ipynb").write_text("{}", encoding="utf-8")

            errors = notebook_entry_errors(notebooks, root)

        self.assertEqual(
            errors,
            ["catalog/notebooks/loose.ipynb: notebook entries must be directories"],
        )


if __name__ == "__main__":
    unittest.main()
