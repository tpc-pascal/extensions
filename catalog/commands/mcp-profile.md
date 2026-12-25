---
description: Switch MCP work groups (groups/core/all/off/show) with mcp-profile
---

Run `mcp-profile $ARGUMENTS` via shell. `$ARGUMENTS` is one or more work groups
(`code`, `research`, `data`, `design`, `comms`, `ops`), `core`, `all`, `off`,
`show`, or empty (same as `show`).

| Mode | Effect |
| --- | --- |
| `show` | Print each configured server by work group and its state |
| `core` | Enable `core` and disable every other classified server |
| `<group>...` | Enable the chosen groups and `core`, disable every other classified server |
| `all` | Enable every MCP server |
| `off` | Disable every classified server, including `core` |

- Discovery: the script reads every configured client's config on each run, so a newly installed server is managed without editing the script.
- Classification: each server carries one work group in the local registry; `core` is always enabled when any group is selected; a server without a group is left untouched and shown as unclassified.
- Applying: it only flips the enable/disable flag in each client's own config and preserves the file's formatting.
- Report: the applied groups and the servers that changed, then ask to reopen the client if it does not reload itself. Do not edit any config beyond what `mcp-profile` changed.

## Server classification

The registry is the source of truth; this table reflects the current local set, named as in this repository.

| Group | Purpose | Servers |
| --- | --- | --- |
| `core` | Always enabled | `context7`, `headroom`, `plannotator`, `playwright-mcp`, `serena`, `tinyfish` |
| `code` | Programming, repositories, browsers | `antigravity-mcp`, `chrome-devtools-mcp`, `github-mcp-server` |
| `research` | Web search, docs, models | `firecrawl-mcp-server`, `hf-mcp-server`, `modelcontextprotocol` |
| `data` | Notebooks, GPU, experiments | `colab-mcp`, `kaggle-mcp`, `kaggle-shell-mcp` |
| `design` | Design, diagrams, images | `canva-developer-agent-kit`, `drawio-mcp`, `figma-mcp-go`, `gemini-webapi-mcp` |
| `comms` | Messaging and mail | `gmail-mcp-server`, `telegram-mcp` |
| `ops` | Automation, integrations, analytics | `composio`, `n8n`, `posthog` |

Selecting a group enables it plus `core`; `off` disables every classified server
including `core`; `all` enables every server.

## Examples

```bash
mcp-profile core
mcp-profile code research
mcp-profile off
mcp-profile all
```
