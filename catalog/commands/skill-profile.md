---
description: Switch skill work groups (groups/core/all/off/show) with skill-profile
---

Run `skill-profile $ARGUMENTS` via shell. `$ARGUMENTS` is one or more work groups
(`code`, `writing`, `design`, `research`, `ops`, `omarchy`), `core`, `all`,
`off`, `show`, or empty (same as `show`).

| Mode | Effect |
| --- | --- |
| `show` | Print each skill by work group and its state |
| `core` | Enable `core` and disable every other classified skill |
| `<group>...` | Enable the chosen groups and `core`, disable every other classified skill |
| `all` | Enable every classified skill |
| `off` | Disable every classified skill, including `core` |

- Discovery: the script reads the local registry and client skill directories on each run; a skill without a registry entry is left untouched and shown as unclassified.
- Classification: each skill carries one work group in the local registry; `core` is always enabled when any group is selected.
- Applying: shared skill definitions stay in the shared source directory; enabling or disabling adds or removes links per client, and local skill copies are moved between the active directory and the local store without deleting definitions.
- Report: the applied groups and the skills that changed, then ask to reopen the client if it does not reload itself. Do not edit any config beyond what `skill-profile` changed.

## Skill classification

The registry is the source of truth; this table reflects the current local set, named as in this repository.

| Group | Purpose | Skills |
| --- | --- | --- |
| `core` | Always enabled | `graphify`, `plannotator`, `plannotator-annotate`, `plannotator-inbox`, `plannotator-last`, `plannotator-review` |
| `code` | Workspace and repository conventions | `project-memory` |
| `writing` | Writing, editing, and presentation | `avoid-ai-writing`, `humanizer`, `stop-slop`, `thesis` |
| `design` | UI, UX, and diagram work | `archify`, `de-slopify-designs`, `diagram`, `impeccable` |
| `research` | Document analysis | `docling` |
| `ops` | Archive and backup workflows | `version-backup` |
| `omarchy` | Desktop and shell customization | `omarchy`, `omarchy-contribute`, `omarchy-diagnose-crash`, `omarchy-make-app`, `omarchy-make-game`, `omarchy-make-plugin`, `omarchy-make-theme` |

Selecting a group enables it plus `core`; `off` disables every classified skill
including `core`; `all` enables every classified skill.

## Examples

```bash
skill-profile core
skill-profile writing design
skill-profile off
skill-profile all
```
