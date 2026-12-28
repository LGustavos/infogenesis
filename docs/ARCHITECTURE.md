# Architecture

InfoGenesis is a local-first agentic workflow, not a hosted SaaS. Claude Code and Codex provide the model runtime. Markdown defines Skills and agents; YAML/JSON and project files persist state; Python scripts provide deterministic project operations.

## Three stages, two deliverables
1. Discover and evaluate an original digital-product opportunity when the user needs an idea.
2. Create a complete digital product: educational or utility, with editable sources and suitable final exports.
3. Create a responsive sales page presenting that exact product.

The discovery stage uses two specialist agents: low-ticket researcher (market signals and competitor evidence) and opportunity analyst (independent assessment and scoring). It produces a ranked report and pauses at human opportunity approval. It is bypassed when the user already supplies a concrete product idea and does not need discovery.

Layers: Claude Code plugin Skills and Codex portable Skills; orchestrator and product-to-page workflow; research, product, creative, conversion and quality specialists; project state and deliverables; HTML/CSS, Playwright, Python and optional document libraries; deterministic validation plus independent review.

The project directory is authoritative. Internal drafts and local file generation are reversible. Publishing, deployment, external communication, payment configuration, purchases and live account changes require explicit action-specific approval.

Marketing strategy, social media, email marketing, paid traffic, funnels, campaign calendars and launch management are explicitly out of scope.
