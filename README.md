# InfoGenesis

**A human-approved digital product creation studio for Claude Code and Codex.**

InfoGenesis helps discover a validated product opportunity when needed, then turns the approved idea into two concrete deliverables: a finished digital product and its sales page.

## Supported products
- Educational: ebooks, guides, workbooks, manuals and learning materials.
- Utility: spreadsheets, calculators, checklists, planners, editable templates and digital kits.
- Formats: PDF, XLSX, DOCX, Markdown, HTML and other suitable editable/export formats.

## Included
- Low-ticket product opportunity discovery using public market signals.
- Independent opportunity assessment, evidence quality review and scoring.
- Focused audience/problem and competitor research.
- Product architecture, outline and original content.
- Utility-product creation and validation.
- Brand direction, cover design and visual system.
- Editable source files and final exports.
- Product packaging, offer definition and conversion-focused sales copy.
- Responsive Next.js sales page.
- Approval gates, project CLI and quality checks.

## Out of scope
Marketing strategy, social media, email marketing, paid traffic, funnels, launch management, campaign calendars, ad creation and ongoing sales operations.

## Claude Code
```bash
git clone https://github.com/LGustavos/infogenesis.git
cd infogenesis
claude --plugin-dir .
```
Run `/infogenesis:new-product` to create a product, or `/infogenesis:discover-products` to research low-ticket opportunities. Other research commands: `/infogenesis:analyze-product` and `/infogenesis:product-opportunities`.

## Codex
```bash
bash scripts/install-codex.sh
```
Start a new Codex session and ask it to use `infogenesis-new-product` or `infogenesis-discover-products`. See [Codex setup](docs/CODEX.md).

## CLI
```bash
python3 scripts/infogenesis.py init --name "Meu produto" --type hybrid
python3 scripts/infogenesis.py status --project projects/meu-produto
python3 scripts/infogenesis.py approve --project projects/meu-produto --gate opportunity --decision approved --note "Oportunidade aprovada"
python3 scripts/infogenesis.py validate --project projects/meu-produto
```

Agents can create local drafts autonomously but must stop at approval gates. Marketplaces, reviews, rankings, ads and search trends provide signals, not automatic proof of sales or revenue. Competitors are references for market understanding, never content to copy. Publishing/deploying the sales page or configuring live checkout/payment services requires separate explicit approval.

## Requirements
Python 3.10+. Node.js 20+ and Playwright are optional for sales-page development and browser QA.

## Status
Version 0.2.0 — product discovery, product creation and sales-page workflow. Validate real export and end-to-end quality with a pilot before commercial use.

## License
MIT.
