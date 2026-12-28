# Installation

Requirements: Claude Code with plugin support, Git and Python 3.10+. Node.js 20+ and Playwright are optional for landing-page QA.

## Claude Code local plugin
```bash
git clone https://github.com/LGustavos/infogenesis.git
cd infogenesis
claude --plugin-dir .
```
Commands include /infogenesis:new-product, /infogenesis:status and /infogenesis:audit.

For marketplace installation, add this repository through Claude Code's plugin marketplace UI/CLI and install the plugin named infogenesis. Use /plugin and current CLI help because command syntax can vary by version.

Verify by running /infogenesis:new-product, confirming project files are created, and confirming the workflow pauses at opportunity approval. Do not overwrite generated project folders when updating the plugin.