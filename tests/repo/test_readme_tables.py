import tempfile
import unittest
from pathlib import Path

from scripts.providers.providers import Provider, render_provider
from scripts.repo import (
    readme_commands,
    readme_mcps,
    readme_notebooks,
    readme_plugins,
    readme_prompts,
    readme_providers,
    readme_skills,
)


def _write_upstream(catalog, name, func="Does a thing."):
    (catalog / f"{name}.md").write_text(
        f"# `{name}`\n\n## Upstream\n\nhttps://example.invalid/{name}"
        f"\n\n## Functionality\n\n{func}\n",
        encoding="utf-8",
    )


def _write_skill_md(catalog, name):
    (catalog / f"{name}.md").write_text(
        f"# `{name}`\n\n## Upstream\n\nhttps://example.invalid/{name}"
        f"\n\n## Functionality\n\nSkill {name} does things.\n",
        encoding="utf-8",
    )


def _write_skill_folder(catalog, name):
    folder = catalog / name
    folder.mkdir()
    (folder / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: Folder skill {name}.\n---\n\n# {name}\n",
        encoding="utf-8",
    )


def _write_command(catalog, name):
    (catalog / f"{name}.md").write_text(
        f"---\ndescription: The {name} command.\n---\n\nRun {name}.\n",
        encoding="utf-8",
    )


def _write_prompt(catalog, name):
    (catalog / f"{name}.md").write_text(
        f"# {name.replace('-', ' ').title()}\n\nPrompt body for {name}.\n",
        encoding="utf-8",
    )


def _write_provider(catalog, name):
    provider = Provider(
        name=name,
        base_url=f"https://{name.casefold()}.example/v1",
        tier="Free — 1 token — Once",
        get_key=f"https://{name.casefold()}.example/key",
    )
    (catalog / f"{name.casefold()}.md").write_text(
        render_provider(provider), encoding="utf-8"
    )


class RenderDetailsHtmlTests(unittest.TestCase):
    def assert_details(self, html, label=None, count=None):
        self.assertIn("<summary>#</summary>", html)
        self.assertTrue(html.startswith("<details>"))
        self.assertTrue(html.rstrip().endswith("</details>"))
        self.assertIn("<table>", html)

    def test_upstream_categories_render_name_link_and_sort(self):
        for module, label in (
            (readme_mcps, "mcps"),
            (readme_plugins, "plugins"),
            (readme_notebooks, "notebooks"),
        ):
            with self.subTest(category=label), tempfile.TemporaryDirectory() as temp:
                catalog = Path(temp)
                _write_upstream(catalog, "zeta")
                _write_upstream(catalog, "alpha")
                html = module.render_details_html(catalog)
                self.assert_details(html, label, 2)
                self.assertIn("<code>alpha</code>", html)
                self.assertLess(html.index("alpha"), html.index("zeta"))
                self.assertIn('href="https://example.invalid/alpha"', html)

    def test_skills_merges_md_and_folders(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = Path(temp)
            _write_skill_md(catalog, "zeta-ref")
            _write_skill_folder(catalog, "alpha-folder")
            html = readme_skills.render_details_html(catalog)
            self.assert_details(html, "skills", 2)
            self.assertIn("<code>alpha-folder</code>", html)
            self.assertIn("Folder skill alpha-folder.", html)

    def test_commands_use_frontmatter_description(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = Path(temp)
            _write_command(catalog, "mcp-profile")
            html = readme_commands.render_details_html(catalog)
            self.assert_details(html, "commands", 1)
            self.assertIn("<code>mcp-profile</code>", html)
            self.assertIn("The mcp-profile command.", html)

    def test_prompts_summarize_body(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = Path(temp)
            _write_prompt(catalog, "research-first")
            html = readme_prompts.render_details_html(catalog)
            self.assert_details(html, "prompts", 1)
            self.assertIn("<code>research-first</code>", html)
            self.assertIn("Prompt body for research-first.", html)

    def test_providers_render_links(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = Path(temp)
            _write_provider(catalog, "AlphaAI")
            html = readme_providers.render_details_html(catalog)
            self.assert_details(html, "providers", 1)
            self.assertIn("AlphaAI", html)
            self.assertIn('href="https://alphaai.example/v1"', html)
            self.assertIn(">→</a>", html)

    def test_empty_catalog_renders_zero(self):
        with tempfile.TemporaryDirectory() as temp:
            catalog = Path(temp)
            html = readme_mcps.render_details_html(catalog)
            self.assert_details(html, "mcps", 0)
            self.assertNotIn("<tbody>\n<tr>", html)


if __name__ == "__main__":
    unittest.main()