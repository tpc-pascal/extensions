---
description: Switch plugin work groups (groups/core/all/off/show) with plugin-profile
---

Run `plugin-profile $ARGUMENTS` via shell. `$ARGUMENTS` is one or more work groups
(`code`, `ui`), `core`, `all`, `off`, `show`, or empty (same as `show`).

| Mode | Effect |
| --- | --- |
| `show` | Print each plugin by work group and its state |
| `core` | Enable `core` and disable every other classified plugin |
| `<group>...` | Enable the chosen groups and `core`, disable every other classified plugin |
| `all` | Enable every classified plugin |
| `off` | Disable every classified plugin, including `core` |

- Discovery: the script reads the local registry and configured client files on each run; a plugin without a registry entry is left untouched and shown as unclassified.
- Classification: each plugin carries one work group in the local registry; `core` is always enabled when any group is selected.
- Applying: package plugins are added or removed as configuration entries in place; single-file plugins are moved between their active directory and the local store without deleting definitions.
- Report: the applied groups and the plugins that changed, then ask to reopen the client if it does not reload itself. Do not edit any config beyond what `plugin-profile` changed.

## Plugin classification

The registry is the source of truth; this table reflects the current local set, named as in this repository.

| Group | Purpose | Plugins |
| --- | --- | --- |
| `core` | Always enabled | `graphify`, `opencode-quota`, `plannotator`, `ponytail`, `rtk` |
| `code` | Programming, repository, and terminal helpers | `opencode-dir-tree-tui`, `opencode-goal-plugin`, `opencode-vim-plugin` |
| `ui` | Sidebar, notification, and display helpers | `opencode-agents-sidebar`, `opencode-notifier`, `opencode-skills-tui`, `opencode-visual-cache` |

Selecting a group enables it plus `core`; `off` disables every classified plugin
including `core`; `all` enables every classified plugin.

## Examples

```bash
plugin-profile core
plugin-profile code
plugin-profile off
plugin-profile all
```
