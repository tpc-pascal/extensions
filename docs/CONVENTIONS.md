# Repository conventions

## Language and scope

- Write everything in English and keep it platform-neutral: no client names,
  local paths, machine state, or launcher glue.

## Layout

- Categories: `catalog/skills/`, `catalog/plugins/`, `catalog/mcps/`,
- Scaffold categories lazily: each category gets a dedicated scaffold commit
  immediately before its first entry, adds `.gitkeep`, and registers in
  `REQUIRED_CATEGORIES`; the first entry removes the marker.
  The same commit adds its `README.md` Contents row with its purpose and
  category-specific installation instructions and refreshed entry count.
  `catalog/mods/`, `catalog/commands/`, `catalog/prompts/`,
  `catalog/providers/`, and `catalog/notebooks/`.
- Classification: one entry per bundle under its primary integration; a
  plugin that also ships an MCP server stays in `catalog/plugins/`, and
  standalone MCP references live in `catalog/mcps/` by upstream repository
  slug.
- `catalog/skills/<name>/` is a first-party skill: `SKILL.md` plus the
  references, scripts, and assets it needs.
- `catalog/skills/<name>.md` is a third-party reference only: a title,
  `## Upstream` with the official GitHub URL, and `## Functionality`. Never
  copy the upstream source.
- `catalog/providers/<slug>.md` is a provider record: an H1 with the backticked
  provider name and one four-column table row for `Provider`, `Base URL`,
  `Tier`, and `Get key`; the filename is the provider slug.
- `catalog/notebooks/<notebook>/` contains one notebook: the original
  `notebook.ipynb`, one `README.md` with `## Upstream` and `## Functionality`,
  and a custom `index.html` based on the
  [shared page template](templates/notebook-page.html). Keep notebook bytes
  and text unchanged; supporting assets and proxy files may stay in the folder.

## Naming

- Wrap the name of every bundle (skill, MCP, plugin, mod, command, prompt) and
  provider in backticks, in the commit subject, the commit body, the changelog,
  the docs, and the H1 of its reference or provider file.
- Use the name this repository gives the bundle: the folder or file stem for
  first-party entries, the upstream repository slug for third-party ones.
- Keep one name per bundle everywhere.

## Extension reference file

Every extension `<name>.md` reference has exactly: `` # `name` ``,
`## Upstream` with one official GitHub URL, and `## Functionality` in one or
two sentences. No configuration, credentials, or local state.

## Changelog and commits

- Every commit updates `CHANGELOG.md` under `Unreleased` with its own entries,
  using the same backticked names.
- Messages follow `COMMIT.md`; run the checks in `VALIDATION.md` before pushing.
