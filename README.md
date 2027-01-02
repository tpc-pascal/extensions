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

<!-- BEGIN GENERATED CONTENTS TABLE -->
<table>
<thead>
<tr><th>Category</th><th>Purpose</th><th>Installation</th><th>Entries</th><th>Details</th></tr>
</thead>
<tbody>
<tr>
<td><a href="catalog/skills/"><code>skills/</code></a></td>
<td>Reusable workflows and operating guidance</td>
<td>Copy the skill directory into the host's skills directory; follow its <code>SKILL.md</code> for setup.</td>
<td>10</td>
<td><details>
<summary>#</summary>
<table>
<thead>
<tr><th>Name</th><th>Description</th></tr>
</thead>
<tbody>
<tr><td><code>archify</code></td><td>Turns requirements, Mermaid, and code repositories into architecture, workflow, sequence, data-flow, lifecycle, ERD, class, tree, timeline, and waterfall…</td></tr><tr><td><code>avoid-ai-writing</code></td><td>Audits and rewrites English prose to remove AI writing patterns ("AI-isms"), with detect-only, in-place edit, and structure modes, optional voice profiles…</td></tr><tr><td><code>backup-your-data-to-github</code></td><td>Archive numbered versions of a report or build (vN) into a zip and push it to a GitHub storage repo with "&lt;file&gt;.zip [n]" commits, then ask before deleting the…</td></tr><tr><td><code>de-slopify-designs</code></td><td>Create product-specific, intentional interfaces instead of generic AI templates for UI, UX, visual design, frontend polish, and design review; prefer clear…</td></tr><tr><td><code>docling</code></td><td>Converts documents such as PDF, DOCX, PPTX, XLSX, HTML, Markdown, CSV, images, and XML into a unified DoclingDocument as Markdown or structured JSON, covering…</td></tr><tr><td><code>humanizer</code></td><td>Rewrites AI-sounding text so it reads like the writer's own voice without changing meaning, targeting AI tells such as forced contrasts, staged openers…</td></tr><tr><td><code>impeccable</code></td><td>Design vocabulary and tooling for frontend work: shapes, redesigns, critiques, audits, and polishes interfaces (UX hierarchy, layout, typography, color…</td></tr><tr><td><code>project-memory</code></td><td>Keep project context across sessions with one AGENTS.md per project pointing to shared WORKSPACE_STANDARD.md at workspace root; use for new project folders…</td></tr><tr><td><code>stop-slop</code></td><td>Removes predictable AI writing patterns from prose, covering filler phrases, formulaic structures, vague wording, passive voice, and rhythm.</td></tr><tr><td><code>thesis</code></td><td>Write and publish academic reports/theses as .pdf from sources with any compatible agent client; handles document extraction, media, web research…</td></tr>
</tbody>
</table>
</details></td>
</tr>
<tr>
<td><a href="catalog/plugins/"><code>plugins/</code></a></td>
<td>Host integrations and plugins</td>
<td>Install through the host's plugin mechanism; follow the bundle README.</td>
<td>15</td>
<td><details>
<summary>#</summary>
<table>
<thead>
<tr><th>Name</th><th>Upstream</th><th>Functionality</th></tr>
</thead>
<tbody>
<tr><td><code>graphify</code></td><td><a href="https://github.com/Graphify-Labs/graphify">https://github.com/Graphify-Labs/graphify</a></td><td>Turns codebases, documentation, PDFs, and other files into a queryable knowledge graph with local deterministic AST…</td></tr><tr><td><code>opencode-agents-sidebar</code></td><td><a href="https://github.com/Mark1708/opencode-agents-sidebar">https://github.com/Mark1708/opencode-agents-sidebar</a></td><td>Terminal UI sidebar for browsing configured agents and subagents.</td></tr><tr><td><code>opencode-dir-tree-tui</code></td><td><a href="https://github.com/aihaipeng/opencode-dir-tree-tui">https://github.com/aihaipeng/opencode-dir-tree-tui</a></td><td>File tree sidebar for the terminal UI with Git status coloring, custom ignore rules, path copying, and quick open of…</td></tr><tr><td><code>opencode-dynamic-context-pruning</code></td><td><a href="https://github.com/Tarquinen/opencode-dynamic-context-pruning">https://github.com/Tarquinen/opencode-dynamic-context-pruning</a></td><td>Automatically reduces token usage by pruning obsolete tool outputs from conversation context.</td></tr><tr><td><code>opencode-goal-plugin</code></td><td><a href="https://github.com/prevalentWare/opencode-goal-plugin">https://github.com/prevalentWare/opencode-goal-plugin</a></td><td>Durable, guarded goal workflows with /goal commands, persistent objectives, and focused coding-agent execution.</td></tr><tr><td><code>opencode-notifier</code></td><td><a href="https://github.com/mohak34/opencode-notifier">https://github.com/mohak34/opencode-notifier</a></td><td>Sends desktop notifications, shows popups, and plays sounds when permission is needed, generation completes, or errors…</td></tr><tr><td><code>opencode-quota</code></td><td><a href="https://github.com/slkiser/opencode-quota">https://github.com/slkiser/opencode-quota</a></td><td>Displays provider subscription quotas and token usage in the terminal sidebar and a usage window without adding context.</td></tr><tr><td><code>opencode-skills-tui</code></td><td><a href="https://github.com/aihaipeng/opencode-skills-tui">https://github.com/aihaipeng/opencode-skills-tui</a></td><td>Terminal UI sidebar showing skills, load status tracking, SKILL.md previews, token estimates, and skill mentions in…</td></tr><tr><td><code>opencode-tabs</code></td><td><a href="https://github.com/Minhir/opencode-tabs">https://github.com/Minhir/opencode-tabs</a></td><td>Session tabs for the terminal UI to switch between sessions with a click and see which sessions are busy or need…</td></tr><tr><td><code>opencode-vim-plugin</code></td><td><a href="https://github.com/leohenon/opencode-vim-plugin">https://github.com/leohenon/opencode-vim-plugin</a></td><td>Adds Vim editing to the prompt: motions, operators, text objects, registers, visual mode, counts, undo/redo, and dot…</td></tr><tr><td><code>opencode-visual-cache</code></td><td><a href="https://github.com/Hotakus/opencode-visual-cache">https://github.com/Hotakus/opencode-visual-cache</a></td><td>Displays the real-time token cache hit rate in the terminal UI sidebar.</td></tr><tr><td><code>plannotator</code></td><td><a href="https://github.com/backnotprop/plannotator">https://github.com/backnotprop/plannotator</a></td><td>Plugin review workspace: annotate plans, specs, markdown, and interactive artifacts, review code diffs and PRs, and…</td></tr><tr><td><code>ponytail</code></td><td><a href="https://github.com/DietrichGebert/ponytail">https://github.com/DietrichGebert/ponytail</a></td><td>Makes AI agents act like a lazy senior developer: the smallest complete change that solves the task, skipping code…</td></tr><tr><td><code>rtk</code></td><td><a href="https://github.com/rtk-ai/rtk">https://github.com/rtk-ai/rtk</a></td><td>CLI proxy that reduces LLM token consumption by rewriting common developer commands, with a host plugin and…</td></tr><tr><td><code>tinyfish</code></td><td><a href="https://github.com/tinyfish-io/tinyfish-web-agent-integrations">https://github.com/tinyfish-io/tinyfish-web-agent-integrations</a></td><td>Plugin bundling hosted web-agent MCP tools and skills to search the web, extract pages, run authenticated automation…</td></tr>
</tbody>
</table>
</details></td>
</tr>
<tr>
<td><a href="catalog/mcps/"><code>mcps/</code></a></td>
<td>Model Context Protocol server definitions and integrations</td>
<td>Register the server and its settings in an MCP-compatible client.</td>
<td>22</td>
<td><details>
<summary>#</summary>
<table>
<thead>
<tr><th>Name</th><th>Upstream</th><th>Functionality</th></tr>
</thead>
<tbody>
<tr><td><code>antigravity-mcp</code></td><td><a href="https://github.com/PyModel/antigravity-mcp">https://github.com/PyModel/antigravity-mcp</a></td><td>MCP bridge that connects AI agents to Gemini through the Antigravity CLI, with model routing, delegation skills, and…</td></tr><tr><td><code>canva-developer-agent-kit</code></td><td><a href="https://github.com/canva-sdks/canva-developer-agent-kit">https://github.com/canva-sdks/canva-developer-agent-kit</a></td><td>Hosted Canva MCP server giving AI assistants tools for Canva designs, folders, assets, brand kits, exports, and…</td></tr><tr><td><code>chrome-devtools-mcp</code></td><td><a href="https://github.com/ChromeDevTools/chrome-devtools-mcp">https://github.com/ChromeDevTools/chrome-devtools-mcp</a></td><td>Controls and inspects a live Chrome browser for coding agents: input automation, navigation, performance traces…</td></tr><tr><td><code>colab-mcp</code></td><td><a href="https://github.com/googlecolab/colab-mcp">https://github.com/googlecolab/colab-mcp</a></td><td>Bridges a local MCP client to a Google Colab session in the browser, letting the agent work with the notebook runtime.</td></tr><tr><td><code>composio</code></td><td><a href="https://github.com/ComposioHQ/composio">https://github.com/ComposioHQ/composio</a></td><td>Gives agents 1000+ pre-authenticated app toolkits, per-user sessions, authentication, triggers, and a sandbox; its…</td></tr><tr><td><code>context7</code></td><td><a href="https://github.com/upstash/context7">https://github.com/upstash/context7</a></td><td>Pulls up-to-date, version-specific documentation and code examples straight from the source into coding agents.</td></tr><tr><td><code>drawio-mcp</code></td><td><a href="https://github.com/jgraph/drawio-mcp">https://github.com/jgraph/drawio-mcp</a></td><td>Official draw.io MCP server: creates diagrams from draw.io XML, Mermaid, PlantUML, or CSV and opens them in the draw.io…</td></tr><tr><td><code>figma-mcp-go</code></td><td><a href="https://github.com/RamenSV/figma-mcp-go">https://github.com/RamenSV/figma-mcp-go</a></td><td>Zero-cost Figma MCP server (no API key or rate limits) with tools to read, edit, and create nodes, styles, and…</td></tr><tr><td><code>firecrawl-mcp-server</code></td><td><a href="https://github.com/firecrawl/firecrawl-mcp-server">https://github.com/firecrawl/firecrawl-mcp-server</a></td><td>Web data MCP server: search, scrape, crawl, map, parse documents, extract structured data, and run agent/monitor tasks.</td></tr><tr><td><code>gemini-webapi-mcp</code></td><td><a href="https://github.com/AndyShaman/gemini-webapi-mcp">https://github.com/AndyShaman/gemini-webapi-mcp</a></td><td>MCP server for Google Gemini that generates and edits images, chats, and analyzes files through browser cookies, so no…</td></tr><tr><td><code>github-mcp-server</code></td><td><a href="https://github.com/github/github-mcp-server">https://github.com/github/github-mcp-server</a></td><td>Connects AI agents to GitHub repositories, issues, pull requests, actions, code security, discussions, projects, and…</td></tr><tr><td><code>gmail-mcp-server</code></td><td><a href="https://github.com/GongRzhe/Gmail-MCP-Server">https://github.com/GongRzhe/Gmail-MCP-Server</a></td><td>Gmail MCP server with auto-OAuth: search, read, send, and manage Gmail messages, labels, and attachments.</td></tr><tr><td><code>headroom</code></td><td><a href="https://github.com/headroomlabs-ai/headroom">https://github.com/headroomlabs-ai/headroom</a></td><td>Compresses tool outputs, logs, files, and RAG chunks before they reach the LLM, cutting token usage for coding agents…</td></tr><tr><td><code>hf-mcp-server</code></td><td><a href="https://github.com/huggingface/hf-mcp-server">https://github.com/huggingface/hf-mcp-server</a></td><td>Official Hugging Face MCP server connecting an assistant to the Hugging Face Hub and Gradio Spaces: search…</td></tr><tr><td><code>kaggle-mcp</code></td><td><a href="https://github.com/parkseokjune/kaggle-mcp">https://github.com/parkseokjune/kaggle-mcp</a></td><td>Safety-first MCP server for Kaggle competitions, datasets, kernels, models, and discussions, with confirm-token gates…</td></tr><tr><td><code>kaggle-shell-mcp</code></td><td><a href="https://github.com/NguyenQuocDat06-AI/kaggle-shell-mcp">https://github.com/NguyenQuocDat06-AI/kaggle-shell-mcp</a></td><td>MCP server that turns Kaggle GPU notebooks into remote terminals and detached job runners, with interactive sessions…</td></tr><tr><td><code>modelcontextprotocol</code></td><td><a href="https://github.com/perplexityai/modelcontextprotocol">https://github.com/perplexityai/modelcontextprotocol</a></td><td>Official Perplexity API Platform MCP server providing real-time web search, reasoning, and research capabilities.</td></tr><tr><td><code>n8n</code></td><td><a href="https://github.com/n8n-io/n8n">https://github.com/n8n-io/n8n</a></td><td>n8n's built-in MCP server exposes an instance to MCP clients: search for workflows, interact with workflows marked…</td></tr><tr><td><code>playwright-mcp</code></td><td><a href="https://github.com/microsoft/playwright-mcp">https://github.com/microsoft/playwright-mcp</a></td><td>Browser automation through Playwright's accessibility tree: navigates, clicks, types, and inspects pages with…</td></tr><tr><td><code>posthog</code></td><td><a href="https://github.com/PostHog/posthog">https://github.com/PostHog/posthog</a></td><td>Official PostHog MCP server exposing analytics and SQL, dashboards, experiments, feature flags, surveys, session…</td></tr><tr><td><code>serena</code></td><td><a href="https://github.com/oraios/serena">https://github.com/oraios/serena</a></td><td>Semantic code retrieval, editing, refactoring, and debugging at the symbol level; an IDE-like MCP toolkit for coding…</td></tr><tr><td><code>telegram-mcp</code></td><td><a href="https://github.com/chigwell/telegram-mcp">https://github.com/chigwell/telegram-mcp</a></td><td>Telethon-based MCP server for a Telegram account: search conversations, read chats, manage groups, send/edit messages…</td></tr>
</tbody>
</table>
</details></td>
</tr>
<tr>
<td><a href="catalog/commands/"><code>commands/</code></a></td>
<td>Reusable agent commands</td>
<td>Copy the command file into the host's commands directory.</td>
<td>4</td>
<td><details>
<summary>#</summary>
<table>
<thead>
<tr><th>Name</th><th>Description</th></tr>
</thead>
<tbody>
<tr><td><code>command-profile</code></td><td>Switch command work groups (groups/core/all/off/show) with command-profile</td></tr><tr><td><code>mcp-profile</code></td><td>Switch MCP work groups (groups/core/all/off/show) with mcp-profile</td></tr><tr><td><code>plugin-profile</code></td><td>Switch plugin work groups (groups/core/all/off/show) with plugin-profile</td></tr><tr><td><code>skill-profile</code></td><td>Switch skill work groups (groups/core/all/off/show) with skill-profile</td></tr>
</tbody>
</table>
</details></td>
</tr>
<tr>
<td><a href="catalog/prompts/"><code>prompts/</code></a></td>
<td>Reusable agent prompts and instructions</td>
<td>Add the prompt to the host's prompt library or workflow.</td>
<td>1</td>
<td><details>
<summary>#</summary>
<table>
<thead>
<tr><th>Name</th><th>Summary</th></tr>
</thead>
<tbody>
<tr><td><code>research-open-source-first</code></td><td>For unfamiliar/complex features, research existing open-source GitHub projects before implementing; compare approaches, architecture, licenses, trade-offs…</td></tr>
</tbody>
</table>
</details></td>
</tr>
<tr>
<td><a href="catalog/providers/"><code>providers/</code></a></td>
<td>AI model provider references, base URLs, tiers, and key links</td>
<td>Configure the listed base URL in the provider's client and use the linked key source.</td>
<td>52</td>
<td><details>
<summary>#</summary>
<table>
<thead>
<tr><th>Provider</th><th>Base URL</th><th>Tier</th><th>Get key</th></tr>
</thead>
<tbody>
<tr><td>100MilionSeek</td><td><a href="https://100milionseek.top/v1">https://100milionseek.top/v1</a></td><td>Free — 100M tokens — Once</td><td><a href="https://100milionseek.top/?ref=9keksayn">→</a></td></tr><tr><td>Agnes AI</td><td><a href="https://apihub.agnes-ai.com/v1">https://apihub.agnes-ai.com/v1</a></td><td>Free — 20 RPM (text); 1 RPM (video) — Minute</td><td><a href="https://app.agnes-ai.com/referral/BPIX9M">→</a></td></tr><tr><td>AIqou</td><td><a href="https://aiqou.com/v1">https://aiqou.com/v1</a></td><td>Free — $15 per 5 hours; $105 per week — Mixed</td><td><a href="https://aiqou.com/signup?ref=tpcpascal-e92c">→</a></td></tr><tr><td>Alibaba Model Studio</td><td><a href="https://dashscope-intl.aliyuncs.com/compatible-mode/v1">https://dashscope-intl.aliyuncs.com/compatible-mode/v1</a></td><td>Free — 1M tokens per model — Once</td><td><a href="https://www.alibabacloud.com/campaign/benefits?referral_code=A92W2U">→</a></td></tr><tr><td>AnyModel</td><td><a href="https://anymodel.org/v1">https://anymodel.org/v1</a></td><td>Free — 5M tokens via Telegram link; pay-per-token — Once</td><td><a href="https://anymodel.org/?ref=GW2C3W3">→</a></td></tr><tr><td>AnyRouter</td><td><a href="https://anyrouter.dev/api/v1">https://anyrouter.dev/api/v1</a></td><td>Free — 500 requests/day — Daily</td><td><a href="https://anyrouter.dev/sign-up?ref=2VXPCND7">→</a></td></tr><tr><td>Api.Airforce</td><td><a href="https://api.airforce/v1">https://api.airforce/v1</a></td><td>Free — 1 RPM; 1,000 requests/day — Mixed</td><td><a href="https://api.airforce/signup?ref=fPP4J9oJjnjJJyBM">→</a></td></tr><tr><td>Apify</td><td><a href="https://api.apify.com/v2">https://api.apify.com/v2</a></td><td>Free — $5 usage credit/month — Monthly</td><td><a href="https://apify.com?fpr=jkx02g">→</a></td></tr><tr><td>APINex</td><td><a href="https://api.apinex.bond/v1">https://api.apinex.bond/v1</a></td><td>Paid — 25M tokens/day — Daily</td><td><a href="https://apinex.bond/?ref=GKSX2DP6">→</a></td></tr><tr><td>AshnaAI</td><td><a href="https://api.ashna.ai/v1/api">https://api.ashna.ai/v1/api</a></td><td>Free — Basic tier; up to $6 API credit for eligible new users — Once</td><td><a href="https://app.ashna.ai/signup?referral_code=NQ94LO">→</a></td></tr><tr><td>B.AI</td><td><a href="https://api.b.ai/v1">https://api.b.ai/v1</a></td><td>Paid — 50-500 messages/12h (Pro); 500-5,000 messages/12h (Max) — Mixed</td><td><a href="https://chat.b.ai/chat?invite_code=47GVHF">→</a></td></tr><tr><td>BansosGratis</td><td><a href="https://bansos.gratis/v1">https://bansos.gratis/v1</a></td><td>Free — Unknown — Unknown</td><td><a href="https://t.me/bansosgratis_bot?start=ref_5559704154">→</a></td></tr><tr><td>BazaarLink</td><td><a href="https://bazaarlink.ai/api/v1">https://bazaarlink.ai/api/v1</a></td><td>Free — 10 RPM; 60 weighted units/day — Mixed</td><td><a href="https://bazaarlink.ai/r/IU6VUcC-u4YxlzWL">→</a></td></tr><tr><td>BeatAPI</td><td><a href="https://api.beatapi.io/v1">https://api.beatapi.io/v1</a></td><td>Free — 1 request/minute — Minute</td><td><a href="https://beatapi.io/sign-up?aff=9c5L">→</a></td></tr><tr><td>BlazeAPI</td><td><a href="https://api.blazeapi.org/paid/v1">https://api.blazeapi.org/paid/v1</a></td><td>Free — 550K tokens/day; 10 RPM — Mixed</td><td><a href="https://blazeapi.org/signup?ref=LJQHGRYA">→</a></td></tr><tr><td>CentAI</td><td><a href="https://api.cent-ai.dev/v1">https://api.cent-ai.dev/v1</a></td><td>Free — $0.10-$1 signup credit; 600 RPM — Mixed</td><td><a href="https://cent-ai.dev/r/2J35XQ">→</a></td></tr><tr><td>ChatFlowsAI</td><td><a href="https://ai.chatflowsai.com/v1">https://ai.chatflowsai.com/v1</a></td><td>Free — Daily check-in and invite credits — Daily</td><td><a href="https://ai.chatflowsai.com/register?aff=MDUP2DFEQPQ6">→</a></td></tr><tr><td>CodexFosta</td><td><a href="https://codex.fosta.app/v1">https://codex.fosta.app/v1</a></td><td>Free — 2M tokens; 40 RPM — Mixed</td><td><a href="https://t.me/mmo_api_codex_bot?start=ref5559704154">→</a></td></tr><tr><td>CrowLLM</td><td><a href="https://crowllm.com/v1">https://crowllm.com/v1</a></td><td>Free — free shelf, no card needed — Unknown</td><td><a href="https://crowllm.com/sign-up?aff=tZLR">→</a></td></tr><tr><td>EdgeOne</td><td><a href="https://ai-gateway.edgeone.link/v1">https://ai-gateway.edgeone.link/v1</a></td><td>Free — Unknown — Unknown</td><td><a href="https://www.tencentcloud.com/act/pro/promo?referral_code=YP5R208B&amp;lang=en">→</a></td></tr><tr><td>Experiential Labs</td><td><a href="https://api.experientiallabs.ai/v1">https://api.experientiallabs.ai/v1</a></td><td>Free — 250K input tokens/min; 1M tokens/day; 10 RPM — Mixed</td><td><a href="https://platform.experientiallabs.ai/r/sjnp73lg">→</a></td></tr><tr><td>FPTAIToken</td><td><a href="https://token-api.fpt.ai/v1">https://token-api.fpt.ai/v1</a></td><td>Free — $100 free credit for new users — Once</td><td><a href="https://neo.fpt.ai?ref-code=VCJZYRWR7D">→</a></td></tr><tr><td>Free AI</td><td><a href="https://api.free.ai">https://api.free.ai</a></td><td>Free — 30K tokens/day; 1,000 requests/month; 60 RPM — Mixed</td><td><a href="https://free.ai/?ref=mxyXf59AY6I">→</a></td></tr><tr><td>FreeModel</td><td><a href="https://freemodel.in/v1">https://freemodel.in/v1</a></td><td>Free — 1M tokens/month; 400K tokens/min; 30 RPM — Mixed</td><td><a href="https://freemodel.in/register?ref=FM-4CC7A0">→</a></td></tr><tr><td>FreePiAI</td><td><a href="https://inference.freepi.ai/v1">https://inference.freepi.ai/v1</a></td><td>Free — Unknown tokens/day; 5,000 invite tokens/day — Daily</td><td><a href="https://freepi.ai/?ref=9f8xz8ae">→</a></td></tr><tr><td>FreeTTS</td><td><a href="https://freetts.org/api">https://freetts.org/api</a></td><td>Free — 5,000 characters/day; 15,000 characters/month; 10 RPM — Mixed</td><td><a href="https://freetts.org/?via=tpc-pascal">→</a></td></tr><tr><td>GonkaBroker</td><td><a href="https://proxy.gonkabroker.com/v1">https://proxy.gonkabroker.com/v1</a></td><td>Free — Unknown — Unknown</td><td><a href="https://gonkabroker.com/?ref=95VCQSUJ">→</a></td></tr><tr><td>JoinGonkaAI</td><td><a href="https://gate.joingonka.ai/v1">https://gate.joingonka.ai/v1</a></td><td>Free — 1.8M tokens; 120 RPM — Mixed</td><td><a href="https://gate.joingonka.ai/register?ref=c1f2d34a-cd17-45cc-b759-638e856c6c90">→</a></td></tr><tr><td>Kenari</td><td><a href="https://kenari.id/v1">https://kenari.id/v1</a></td><td>Paid — $2.72/month; $16.67 monthly quota; $4.17 weekly quota; 50 searches/day — Mixed</td><td><a href="https://kenari.id/code/KNR-3JNWYE">→</a></td></tr><tr><td>Kilo</td><td><a href="https://api.kilo.ai/api/gateway/v1">https://api.kilo.ai/api/gateway/v1</a></td><td>Free — Free models; 200 requests/hour — Hourly</td><td><a href="https://share.kilo.ai/mzbaTbfJ">→</a></td></tr><tr><td>KiwiLLM</td><td><a href="https://api.llm.kiwi/v1">https://api.llm.kiwi/v1</a></td><td>Free — Unknown — Unknown</td><td><a href="https://www.kiwillm.in/?ref=2fa1a4be-d67f-4295-a0c4-e403cdfbddfa">→</a></td></tr><tr><td>LLM7</td><td><a href="https://api.llm7.io/v1">https://api.llm7.io/v1</a></td><td>Free — Unknown — Unknown</td><td><a href="https://llm7.io/?r=4Ea">→</a></td></tr><tr><td>MalibuTech</td><td><a href="https://api.malibu.tech/v1">https://api.malibu.tech/v1</a></td><td>Free — 1M tokens/day — Daily</td><td><a href="https://malibu.tech/?ref=mb0d436a9a">→</a></td></tr><tr><td>MegaNova AI</td><td><a href="https://api.meganova.ai/v1">https://api.meganova.ai/v1</a></td><td>Free — 550 messages/day; 50 requests/model/day; 60 RPM; 200K TPM — Mixed</td><td><a href="https://console.meganova.ai/register?referral=03a298b0">→</a></td></tr><tr><td>MotoAPI</td><td><a href="https://api.motoapi.com/v1">https://api.motoapi.com/v1</a></td><td>Free — signup rewards; referral rewards — Unknown</td><td><a href="https://motoapi.com/sign-up?aff=qmmR">→</a></td></tr><tr><td>Novita AI</td><td><a href="https://api.novita.ai/openai/v1">https://api.novita.ai/openai/v1</a></td><td>Free — Unknown credits; 60 RPM — Minute</td><td><a href="https://novita.ai/?ref=zgvjodl&amp;utm_source=affiliate">→</a></td></tr><tr><td>OpenMindsOne</td><td><a href="https://openminds.one/v1">https://openminds.one/v1</a></td><td>Free — daily free quota; invite rewards — Daily</td><td><a href="https://openminds.one/register?aff=T5BAB4GBDH43">→</a></td></tr><tr><td>OrcaRouter</td><td><a href="https://api.orcarouter.ai/v1">https://api.orcarouter.ai/v1</a></td><td>Free — Unknown — Unknown</td><td><a href="https://www.orcarouter.ai/ref/ref_4b656ff61524cdafa12c">→</a></td></tr><tr><td>OutRun</td><td><a href="https://api.outrun.to/v1">https://api.outrun.to/v1</a></td><td>Paid — prepaid credits; $0.10 free API credit for eligible new accounts — Once</td><td><a href="https://outrun.to/?ref=4HK4J53R">→</a></td></tr><tr><td>PacketAI</td><td><a href="https://api.packet.ai/v1">https://api.packet.ai/v1</a></td><td>Paid — $0.10 input; $0.50 output per 1M tokens — Unknown</td><td><a href="https://dash.packet.ai/auth/signup?ref=astro-lion-7404">→</a></td></tr><tr><td>Plugsky</td><td><a href="https://plugsky.com/v1">https://plugsky.com/v1</a></td><td>Free — 50K tokens/day; 100 requests/day; 30 RPM — Mixed</td><td><a href="https://plugsky.com/?ref=PLEED6D75C">→</a></td></tr><tr><td>Pollinations</td><td><a href="https://gen.pollinations.ai/v1">https://gen.pollinations.ai/v1</a></td><td>Free — Quest Pollen — Unknown</td><td><a href="https://enter.pollinations.ai/?ref=157884527">→</a></td></tr><tr><td>SandBaseAI</td><td><a href="https://api.sandbase.ai/v1">https://api.sandbase.ai/v1</a></td><td>Free — 100 free credits to start, no card — Once</td><td><a href="https://www.sandbase.ai/i/Co9O1dEiQkS_orK4efGLJQ">→</a></td></tr><tr><td>Selora</td><td><a href="https://api.selora.lol/v1">https://api.selora.lol/v1</a></td><td>Paid — membership plans; free trial credit — Unknown</td><td><a href="https://selora.lol/?ref=29BYYAU8">→</a></td></tr><tr><td>TinyFish</td><td><a href="https://api.search.tinyfish.ai">https://api.search.tinyfish.ai</a></td><td>Free — 500 searches/hour; 1,000 URLs/day — Mixed</td><td><a href="https://agent.tinyfish.ai/sign-up?ref=v1.dXNlcl8zTWF4b2lZdHU2d1hReGxnZTJQeXJvOFh6THo.qi-YsLXxNs6BsK5bFMAoG8G5hFDY_wyE43dI-4t_-Cs">→</a></td></tr><tr><td>TokenHarborAI</td><td><a href="https://tokenharbor.ai/v1">https://tokenharbor.ai/v1</a></td><td>Free — 60 RPM; 1,800 requests/hour — Mixed</td><td><a href="https://tokenharbor.ai/login?invite=TH-3ZGZ-FN3C">→</a></td></tr><tr><td>TokenReply</td><td><a href="https://api.tokenreply.com/v1">https://api.tokenreply.com/v1</a></td><td>Free — 20 requests/day — Daily</td><td><a href="https://www.tokenreply.com/register?aff=T5MQ">→</a></td></tr><tr><td>UnoRouter</td><td><a href="https://api.unorouter.com/v1">https://api.unorouter.com/v1</a></td><td>Free — 1 request per model/minute — Minute</td><td><a href="https://unorouter.com/register?aff=yosU">→</a></td></tr><tr><td>WusRouter</td><td><a href="https://api.wusrouter.com/v1">https://api.wusrouter.com/v1</a></td><td>Free — Unknown — Unknown</td><td><a href="https://wusrouter.com/r/ncRyYnU8BZ">→</a></td></tr><tr><td>XingChiaPi</td><td><a href="https://api.xingchiapi.com">https://api.xingchiapi.com</a></td><td>Free — Unknown — Unknown</td><td><a href="https://t.me/xingchi66bot?start=inv_5559704154">→</a></td></tr><tr><td>xKiro</td><td><a href="https://api.xkiro.com/v1">https://api.xkiro.com/v1</a></td><td>Free — Unknown tokens/day; 20 web requests/day — Mixed</td><td><a href="https://xkiro.com/ref/YUXZZYP">→</a></td></tr><tr><td>Zhipu AI</td><td><a href="https://open.bigmodel.cn/api/paas/v4">https://open.bigmodel.cn/api/paas/v4</a></td><td>Free — 30M tokens/day — Daily</td><td><a href="https://z.ai/subscribe?ic=SEG5YXKPQ7">→</a></td></tr>
</tbody>
</table>
</details></td>
</tr>
<tr>
<td><a href="catalog/notebooks/"><code>notebooks/</code></a></td>
<td>AI notebook references and setup guides</td>
<td>Follow the linked upstream notebook instructions in a compatible runtime.</td>
<td>2</td>
<td><details>
<summary>#</summary>
<table>
<thead>
<tr><th>Name</th><th>Upstream</th><th>Functionality</th></tr>
</thead>
<tbody>
<tr><td><code>das-colab</code></td><td><a href="https://github.com/mrbit-dev/document-repo-AI/blob/main/DEVKIT_AI_Strata_Colab_Free_Pro_Cloudflare.ipynb">https://github.com/mrbit-dev/document-repo-AI/blob/main/DEVKIT_AI_Strata_Colab_Free_Pro_Cloudflare.ipynb</a></td><td>Google Colab notebook that installs and runs the Strata local AI engine with Qwen4, Inkling, Qwen3.8, or Hy4 model…</td></tr><tr><td><code>das-kaggle</code></td><td><a href="https://github.com/mrbit-dev/document-repo-AI/blob/main/DEVKIT_AI_Strata_Kaggle_T4x2_P100_Cloudflare.ipynb">https://github.com/mrbit-dev/document-repo-AI/blob/main/DEVKIT_AI_Strata_Kaggle_T4x2_P100_Cloudflare.ipynb</a></td><td>Kaggle notebook that installs and runs the Strata local AI engine with Qwen4 or Inkling models on GPU T4 x2 or P100…</td></tr>
</tbody>
</table>
</details></td>
</tr>
</tbody>
</table>
<!-- END GENERATED CONTENTS TABLE -->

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
