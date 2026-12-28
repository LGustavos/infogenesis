# Installation

Requirements: Claude Code with plugin support, Git and Python 3.10+. Node.js 20+ and Playwright are optional for sales-page QA.

## Claude Code local plugin
```bash
git clone https://github.com/LGustavos/infogenesis.git
cd infogenesis
claude --plugin-dir .
```
Start with `/infogenesis:new-product`. Other commands include `/infogenesis:research`, `/infogenesis:create-product`, `/infogenesis:create-pdf`, `/infogenesis:create-landing`, `/infogenesis:status` and `/infogenesis:audit`.

For marketplace installation, add this repository through Claude Code's plugin marketplace UI/CLI and install the plugin named infogenesis. Use `/plugin` and current CLI help because command syntax can vary by version.
