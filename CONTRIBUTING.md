# Contributing to Extensions

Thanks for your interest in Extensions. This repository collects shared,
platform-neutral extensions for AI agents and developer tools. Focused fixes
and new extensions are welcome. Participation is covered by the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Adding an extension

1. Pick the category that matches the extension: `catalog/skills/`,
   `catalog/plugins/`, `catalog/mcps/`, `catalog/mods/`, `catalog/commands/`,
   `catalog/prompts/`, `catalog/providers/`, or `catalog/notebooks/`.
   For `catalog/skills/`: use a folder (`catalog/skills/<name>/SKILL.md` plus
   references, scripts, or assets) for a first-party skill maintained here, and
   a single `catalog/skills/<name>.md` reference (title, `## Upstream` official
   GitHub URL, `## Functionality`, no copied source) for a third-party skill.
   For `catalog/notebooks/`: give each notebook its own folder containing
   `notebook.ipynb`, `README.md`, and a custom `index.html` based on the
   [notebook page template](docs/templates/notebook-page.html). Keep the source
   notebook unchanged; additional assets and proxy files may stay in the folder.
2. Keep the extension usable from any compatible platform. Platform-specific
   launchers, aliases, permission files, and client glue stay outside this
   repository.
3. Give each extension its own focused commit with a Conventional Commit
   subject and a body containing `Work done`, `Effect`, `Benefits`, and
   `Files changed` listing every changed path.
4. Scaffold an uncreated category immediately before its first entry. Add
   `.gitkeep` and register it in `REQUIRED_CATEGORIES` in `scripts/repo/check.py`.
   In the same commit, add its row to the `README.md` Contents table with its
   purpose and category-specific installation instructions in the
   `Installation` column. Remove the marker when the first entry is added.
5. Confirm the extension's own `README.md` or `SKILL.md` describes reproducible
   prerequisites and installation steps.

## Validation

- Run the repository check before publishing: `python3 scripts/repo/check.py`. It
  validates the category layout, required notebook files, `SKILL.md`
  frontmatter, relative Markdown links, and the syntax of shipped Python and
  shell scripts. CI runs the same check and focused tests on every push and
  pull request.
- Check that every `SKILL.md` has valid `name` and `description` frontmatter.
- Run any script shipped with an extension against a throwaway directory before
  publishing it.
- Review the complete diff and confirm no credentials, tokens, personal data,
  or local state are included.

## Commits and releases

This repository does not publish versioned releases or tags yet. Notable
changes are recorded under `Unreleased` in [CHANGELOG.md](CHANGELOG.md) using
the format from [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Provider submissions

The `add-provider` workflow uses the `pascal-automation-agent` GitHub App.
Configure the repository variable `PASCAL_AUTOMATION_APP_ID` and secret
`PASCAL_AUTOMATION_PRIVATE_KEY`, and install the app on this repository with
Contents and Pull requests write permissions. The workflow verifies the
token action's app slug before making changes and uses the app bot as commit
author and `Co-authored-by` trailer for provider commits. Do not replace it
with `GITHUB_TOKEN` or add Copilot or GitHub Actions co-author trailers.

## Repository profiles and exceptions

Selected profiles: Plugin, extension, or integration; Documentation or content.

Exception: Extensions is a collection of independent extensions rather than a
single application or published package. There is no build step or release
artifact yet, so changes are validated per extension and documented in the
changelog under `Unreleased`. Safeguards: each extension stays platform-neutral
and self-contained, secrets and local state are excluded by `.gitignore` and
review, platform-specific sync scripts remain outside this repository, and CI
runs `scripts/repo/check.py` on every push and pull request.
