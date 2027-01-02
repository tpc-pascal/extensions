---
description: Switch command work groups (groups/core/all/off/show) with command-profile
---

Run `command-profile $ARGUMENTS` via shell. `$ARGUMENTS` is one or more work groups
(`plannotator`), `core`, `all`, `off`, `show`, or empty (same as `show`).

| Mode | Effect |
| --- | --- |
| `show` | Print each command by work group and its state |
| `core` | Enable `core` and disable every other classified command |
| `<group>...` | Enable the chosen groups and `core`, disable every other classified command |
| `all` | Enable every classified command |
| `off` | Disable every classified command, including `core` |

- Discovery: the script reads the local registry and client command directories on each run; a command without a registry entry is left untouched and shown as unclassified.
- Classification: each command carries one work group in the local registry; `core` is always enabled when any group is selected.
- Applying: shared commands stay in the shared source directory and are linked per client; local command files are moved between the active directory and the local store without deleting definitions.
- Report: the applied groups and the commands that changed, then ask to reopen the client if it does not reload itself. Do not edit any config beyond what `command-profile` changed.

## Command classification

The registry is the source of truth; this table reflects the current local set, named as in this repository.

| Group | Purpose | Commands |
| --- | --- | --- |
| `core` | Always enabled | `command-profile`, `mcp-profile`, `plugin-profile`, `skill-profile` |
| `plannotator` | Review and annotation workflows | `plannotator-annotate`, `plannotator-inbox`, `plannotator-last`, `plannotator-review` |

Selecting a group enables it plus `core`; `off` disables every classified command
including `core`; `all` enables every classified command.

## Examples

```bash
command-profile core
command-profile plannotator
command-profile off
command-profile all
```
