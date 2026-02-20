#!/usr/bin/env python3
"""Tests for provider reference validation and upsert behavior."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts.providers.providers import (
    Provider,
    append_changelog_entry,
    build_provider_commit_message,
    parse_provider,
    render_provider,
    upsert_provider,
    validate_app_slug,
    validate_catalog,
)


class ProviderReferenceTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.directory = self.root / "catalog" / "providers"
        self.directory.mkdir(parents=True)
        self.changelog = self.root / "CHANGELOG.md"
        self.changelog.write_text(
            "# Changelog\n\n## [Unreleased]\n\n### Added\n\n- Existing item.\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp.cleanup()

    def make_provider(self, **overrides):
        values = {
            "name": "Example AI",
            "base_url": "https://api.example.test/v1",
            "tier": "Free — 100M tokens; 2 RPM — Daily",
            "get_key": "https://example.test/keys",
        }
        values.update(overrides)
        return Provider(**values)

    def test_round_trip_preserves_row_shape_and_escapes_pipes(self):
        provider = self.make_provider()
        path = self.directory / "example-ai.md"
        content = render_provider(provider)
        path.write_text(content, encoding="utf-8")

        parsed = parse_provider(path)

        self.assertEqual(parsed, provider)
        self.assertEqual(
            content,
            "# `Example AI`\n\n"
            "| Provider | Base URL | Tier | Get key |\n"
            "| --- | --- | --- | --- |\n"
            "| Example AI | https://api.example.test/v1 | "
            "Free — 100M tokens; 2 RPM — Daily | "
            "[→](https://example.test/keys) |\n",
        )

    def test_upsert_updates_case_insensitively(self):
        action, path, changed = upsert_provider(
            "Example AI",
            "https://api.example.test/v1",
            "Free — 100M tokens — Daily",
            "https://example.test/keys",
            directory=self.directory,
        )
        self.assertEqual((action, changed), ("added", True))

        action, updated_path, changed = upsert_provider(
            "example ai",
            "https://api.example.test/v2",
            "Paid — 3,000 requests/day — Daily",
            "https://example.test/keys",
            directory=self.directory,
        )

        self.assertEqual((action, changed), ("updated", True))
        self.assertEqual(path, updated_path)
        self.assertEqual(
            parse_provider(path),
            Provider(
                "example ai",
                "https://api.example.test/v2",
                "Paid — 3,000 requests/day — Daily",
                "https://example.test/keys",
            ),
        )
        self.assertEqual(len(list(self.directory.glob("*.md"))), 1)

    def test_unchanged_upsert_does_not_report_a_change(self):
        args = (
            "Example AI",
            "https://api.example.test/v1",
            "Free — 100M tokens — Daily",
            "https://example.test/keys",
        )
        upsert_provider(*args, directory=self.directory)
        action, _, changed = upsert_provider(*args, directory=self.directory)

        self.assertEqual(action, "unchanged")
        self.assertFalse(changed)

    def test_empty_catalog_is_valid_before_first_provider(self):
        (self.directory / ".gitkeep").touch()

        self.assertEqual(validate_catalog(self.directory), 0)

    def test_first_upsert_removes_gitkeep(self):
        marker = self.directory / ".gitkeep"
        marker.touch()

        _, path, changed = upsert_provider(
            "Fresh Provider",
            "https://api.fresh.test/v1",
            "Free — 100M tokens — Daily",
            "https://fresh.test/keys",
            directory=self.directory,
        )

        self.assertTrue(changed)
        self.assertTrue(path.is_file())
        self.assertFalse(marker.exists())

    def test_invalid_url_and_credential_like_tier_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "absolute HTTP"):
            render_provider(self.make_provider(base_url="file:///tmp/provider"))
        with self.assertRaisesRegex(ValueError, "credential-like"):
            render_provider(
                self.make_provider(tier="Leaked value: sk-123456789012345678901234")
            )

    def test_tier_requires_status_quota_and_supported_reset_cycle(self):
        invalid_tiers = (
            "Free tier",
            "Unknown — 100M tokens — Daily",
            "Free — 100M tokens",
            "Free — 100M tokens — Every 12 hours",
        )
        for tier in invalid_tiers:
            with self.subTest(tier=tier), self.assertRaises(ValueError):
                render_provider(self.make_provider(tier=tier))

    def test_provider_commit_message_has_app_bot_coauthor_trailer(self):
        subject, body = build_provider_commit_message(
            "Example AI",
            "added",
            ["CHANGELOG.md", "catalog/providers/example-ai.md"],
            348848148,
        )

        self.assertEqual(subject, "feat(providers): add `Example AI` reference")
        self.assertIn("Files changed\n- CHANGELOG.md", body)
        self.assertIn(
            "Co-authored-by: pascal-automation-agent[bot] "
            "<348848148+pascal-automation-agent[bot]@users.noreply.github.com>",
            body,
        )
        self.assertNotIn("Copilot", body)
        self.assertNotIn("github-actions", body)

    def test_app_slug_guard_rejects_other_github_apps(self):
        with self.assertRaisesRegex(ValueError, "not the expected 'pascal-automation-agent'"):
            validate_app_slug("pascal-automation-agent", "github-actions")

        self.assertIsNone(
            validate_app_slug(
                "pascal-automation-agent",
                "pascal-automation-agent",
            )
        )

    def test_parser_rejects_metadata_after_the_row(self):
        path = self.directory / "example-ai.md"
        path.write_text(
            render_provider(self.make_provider()) + "\n## API compatibility\n\nUnknown\n",
            encoding="utf-8",
        )

        with self.assertRaisesRegex(ValueError, "only an H1 and one table row"):
            parse_provider(path)

    def test_parser_rejects_more_than_one_provider_row(self):
        path = self.directory / "example-ai.md"
        content = render_provider(self.make_provider())
        content += (
            "| Other | https://other.test/v1 | Free | "
            "[→](https://other.test/keys) |\n"
        )
        path.write_text(content, encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "only an H1 and one table row"):
            parse_provider(path)

    def test_catalog_rejects_noncanonical_file_names(self):
        path = self.directory / "provider.md"
        path.write_text(render_provider(self.make_provider()), encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "filename must be"):
            validate_catalog(self.directory)

    def test_changelog_adds_provider_under_expected_unreleased_section(self):
        append_changelog_entry(
            self.changelog,
            "added",
            self.make_provider(),
            "catalog/providers/example-ai.md",
        )
        text = self.changelog.read_text(encoding="utf-8")

        self.assertIn(
            "- Add the `Example AI` provider reference in "
            "`catalog/providers/example-ai.md`.",
            text,
        )
        self.assertLess(text.index("- Add the"), text.index("- Existing item."))

    def test_changelog_places_updates_under_changed(self):
        append_changelog_entry(
            self.changelog,
            "updated",
            self.make_provider(),
            "catalog/providers/example-ai.md",
        )
        text = self.changelog.read_text(encoding="utf-8")

        self.assertIn("### Changed\n\n- Update the `Example AI` provider", text)

    def test_cli_upsert_writes_row_and_changelog(self):
        root = self.root
        scripts = root / "scripts"
        provider_scripts = scripts / "providers"
        provider_scripts.mkdir(parents=True)
        providers = root / "catalog" / "providers"
        scripts.mkdir(exist_ok=True)
        (providers / ".gitkeep").touch()
        repo_root = Path(__file__).resolve().parents[2]
        shutil.copy(repo_root / "scripts" / "providers" / "providers.py", provider_scripts / "providers.py")
        changelog = root / "CHANGELOG.md"
        changelog.write_text(
            "# Changelog\n\n## [Unreleased]\n\n### Added\n",
            encoding="utf-8",
        )

        result = subprocess.run(
            [
                sys.executable,
                str(provider_scripts / "providers.py"),
                "upsert",
                "--provider",
                "CLI Example",
                "--base-url",
                "https://api.cli-example.test/v1",
                "--tier",
                "Free — 100M tokens — Daily",
                "--get-key",
                "https://cli-example.test/keys",
            ],
            cwd=root,
            capture_output=True,
            check=True,
            text=True,
        )

        provider_path = providers / "cli-example.md"
        self.assertIn('"action": "added"', result.stdout)
        self.assertTrue(provider_path.is_file())
        self.assertFalse((providers / ".gitkeep").exists())
        self.assertNotIn("## ", provider_path.read_text(encoding="utf-8"))
        self.assertIn("`CLI Example` provider reference", changelog.read_text())


if __name__ == "__main__":
    unittest.main()
