<p align="center">
  <img src="assets/logo.svg" alt="Extensions" width="160"/>
</p>

<p align="center">
  <a href="https://github.com/tpc-pascal/extensions/stargazers"><img src="https://img.shields.io/github/stars/tpc-pascal/extensions?label=Stars" alt="Stars"></a>
  <a href="https://github.com/tpc-pascal/extensions/actions/workflows/repo-ci.yml"><img src="https://github.com/tpc-pascal/extensions/actions/workflows/repo-ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
</p>

Shared, platform-neutral extensions for AI agents and developer tools.

## Contents

| Category | Purpose | Installation | Entries |
| --- | --- | --- | --- |
| [`skills/`](catalog/skills/) | Reusable workflows and operating guidance | Copy the skill directory into the host's skills directory; follow its `SKILL.md` for setup. | 10 |
| [`plugins/`](catalog/plugins/) | Host integrations and plugins | Install through the host's plugin mechanism; follow the bundle README. | 15 |
| [`mcps/`](catalog/mcps/) | Model Context Protocol server definitions and integrations | Register the server and its settings in an MCP-compatible client. | 22 |
| [`commands/`](catalog/commands/) | Reusable agent commands | Copy the command file into the host's commands directory. | 4 |
| [`prompts/`](catalog/prompts/) | Reusable agent prompts and instructions | Add the prompt to the host's prompt library or workflow. | 1 |
| [`providers/`](catalog/providers/) | AI model provider references, base URLs, tiers, and key links | Configure the listed base URL in the provider's client and use the linked key source. | 39 |
| [`notebooks/`](catalog/notebooks/) | AI notebooks with custom launch pages | Open the notebook's page and follow its README to launch it in a runtime. | 1 |

## File tree

```text
extensions/
├── .github/
│   └── workflows/
│       ├── notebooks-deploy-pages.yml
│       ├── notebooks-deploy-worker.yml
│       ├── providers-add-provider.yml
│       └── repo-ci.yml
├── assets/
│   ├── logo.svg
│   ├── social-preview.png
│   └── social-preview.svg
├── catalog/
│   ├── commands/
│   ├── mcps/
│   ├── notebooks/
│   ├── plugins/
│   ├── prompts/
│   ├── providers/
│   └── skills/
├── docs/
│   ├── templates/
│   ├── COMMIT.md
│   ├── CONVENTIONS.md
│   └── VALIDATION.md
├── scripts/
│   ├── notebooks/
│   ├── providers/
│   └── repo/
├── tests/
│   ├── notebooks/
│   ├── providers/
│   └── repo/
├── .gitignore
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

## Validation

Run the repository check with Python 3:

```bash
python3 scripts/repo/check.py
```

See [docs/VALIDATION.md](docs/VALIDATION.md) for what the check covers and
additional validation guidance.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow, validation steps, and
selected repository profiles. Participation is covered by the
[Code of Conduct](CODE_OF_CONDUCT.md).

Notable changes are recorded in [CHANGELOG.md](CHANGELOG.md).

## Security

For security concerns, see [SECURITY.md](SECURITY.md). Do not include
credentials or personal data in a report.

## License

[MIT](LICENSE) © tpc-pascal.
