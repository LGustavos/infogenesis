# Codex compatibility

Codex uses portable Skills in .agents/skills, repository instructions in AGENTS.md and specialist profiles in .codex/agents.

Install globally from the repository root:
```bash
bash scripts/install-codex.sh
```
The installer copies skills to $HOME/.agents/skills/infogenesis-*. Start a new Codex session if they do not appear immediately.

For one repository, copy .agents/skills/infogenesis-* into its .agents/skills directory and copy AGENTS.md to its root.

Ask Codex to use infogenesis-new-product, infogenesis-research, infogenesis-create-product, infogenesis-create-pdf, infogenesis-create-landing, infogenesis-marketing-plan, infogenesis-status or infogenesis-audit.

Codex does not install Claude Code plugin manifests. This repository provides a native Claude plugin and a separate Codex-compatible Skills package.