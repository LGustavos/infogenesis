#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${CODEX_HOME:-$HOME/.agents}/skills"
mkdir -p "$DEST"
count=0
while IFS= read -r -d '' skill; do
  name="$(basename "$(dirname "$skill")")"
  target="$DEST/$name"
  rm -rf "$target"
  mkdir -p "$target"
  cp "$skill" "$target/SKILL.md"
  count=$((count + 1))
done < <(find "$ROOT/.agents/skills" -mindepth 2 -maxdepth 2 -name SKILL.md -print0)
echo "Installed $count InfoGenesis skills into $DEST"
echo "Start a new Codex session and ask it to use infogenesis-new-product."
