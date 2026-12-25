# Validation

After adding or removing a category entry, refresh the README counts:

```bash
python3 scripts/catalog_counts.py --update
```

Then run the check before every commit:

```bash
python3 scripts/check.py
```

The regular check fails when the counts are stale.

It checks the category layout, `SKILL.md` frontmatter, relative Markdown
links, and Python and shell syntax. CI runs it on every push and pull request;
wait for it to pass before the next commit.

Missing categories are allowed until their scaffold commit registers them
in `REQUIRED_CATEGORIES`. The first entry removes the category `.gitkeep`.

Also confirm:

- Every link resolves.
- No credentials, personal data, local paths, or local state.
- Bundle names are backticked and match their paths.
- `CHANGELOG.md` is updated in the same commit.
- The commit body lists every changed file.
