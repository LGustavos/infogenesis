# Architecture

InfoGenesis is a local-first agentic workflow, not a hosted SaaS. Claude Code and Codex provide the model runtime. Markdown defines skills and agents; YAML/JSON and project files persist state; Python scripts provide deterministic project operations.

Layers: (1) Claude Code plugin Skills and Codex portable Skills; (2) orchestrator and workflows; (3) research, product, creative, conversion, growth and quality specialists; (4) project.yaml, decisions.yaml, approval-log.md and deliverables; (5) HTML/CSS, Playwright, Python standard library and optional document libraries; (6) deterministic validation plus independent review.

The project directory is authoritative. Every task receives scoped inputs, output paths, constraints and acceptance criteria. Internal drafts and local file generation are reversible. Publishing, deployment, external communication, payments, purchases, paid traffic and live account changes require explicit action-specific approval.

Claude Code uses plugin metadata, Skills and agent Markdown. Codex uses AGENTS.md, .agents/skills and .codex/agents TOML profiles. Both share the same project artifacts.