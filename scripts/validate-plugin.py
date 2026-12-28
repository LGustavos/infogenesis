#!/usr/bin/env python3
import json
from pathlib import Path
import sys
root = Path(__file__).resolve().parents[1]
errors = []
try:
    data = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    for key in ("name", "version", "description"):
        if not data.get(key):
            errors.append(f"manifest missing {key}")
except Exception as exc:
    errors.append(f"invalid manifest: {exc}")
skills = list((root / "skills").glob("*/SKILL.md"))
agents = list((root / "agents").rglob("*.md"))
if not skills:
    errors.append("no Skills found")
if not agents:
    errors.append("no agents found")
for file in skills + agents:
    text = file.read_text(encoding="utf-8")
    if not text.startswith("---") or "name:" not in text or "description:" not in text:
        errors.append(f"invalid frontmatter: {file.relative_to(root)}")
if errors:
    print("\n".join("ERROR: " + e for e in errors))
    sys.exit(1)
print(f"Valid package: {len(skills)} Skills, {len(agents)} agents.")
