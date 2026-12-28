# InfoGenesis

**A human-approved digital product studio for Claude Code and Codex.**

InfoGenesis coordinates the workflow from idea and market research to original educational or utility products, polished deliverables, a sales landing page and a practical go-to-market plan.

## Product types
- **Educational:** ebooks, guides, workbooks, manuals and learning materials.
- **Utility:** spreadsheets, calculators, checklists, planners, editable templates and digital kits.

## What is included
- Research and validation with source tracking.
- Product architecture, positioning and original content.
- Editable Markdown, PDF production instructions and utility-product workflows.
- Brand direction and design workflow.
- Next.js landing-page starter.
- Offer, funnel, content calendar, email drafts and launch strategy.
- Approval records, project CLI, quality standards and delivery audit.

## Claude Code
```bash
git clone https://github.com/LGustavos/infogenesis.git
cd infogenesis
claude --plugin-dir .
```
Then invoke `/infogenesis:new-product`.

## Codex
```bash
bash scripts/install-codex.sh
```
Start a new Codex session and ask it to use `infogenesis-new-product`. See [Codex setup](docs/CODEX.md).

## Create and manage projects
```bash
python3 scripts/infogenesis.py init --name "Meu produto" --type hybrid
python3 scripts/infogenesis.py status --project projects/meu-produto
python3 scripts/infogenesis.py approve --project projects/meu-produto --gate opportunity --decision approved --note "Público e problema aprovados"
python3 scripts/infogenesis.py validate --project projects/meu-produto
```

## Human approval
Agents may research, draft and create local files autonomously. Explicit approval is required before strategic gates and before publishing, deploying, sending messages, spending money or changing live systems. Silence is never approval.

## Project structure
- `.claude-plugin/`: Claude Code plugin metadata.
- `agents/`: specialist agent definitions.
- `skills/`: Claude Code invocable Skills/commands.
- `.agents/skills/`: Codex-compatible Skills.
- `.codex/agents/`: Codex specialist profiles.
- `scripts/`: local project, approval and validation tooling.
- `templates/`: reusable project and landing-page templates.
- `docs/`: architecture, installation, workflows, safety and quality.

## Requirements
Python 3.10+ for local project tooling. Node.js 20+ and Playwright are optional for landing-page development and browser QA. No hosted backend or API key is required for the core plugin; web research and image generation depend on tools available in the host environment.

## Status
Version 0.1.0 — initial usable foundation. Integrations such as Canva, email platforms, ad accounts, checkout providers and image-generation services are optional and are not represented as connected unless configured by the user.

## License
MIT.
