#!/usr/bin/env bash
# Crea uno zip per skill da caricare in Claude.ai (Impostazioni > Capabilities > Skills).
# Uso: bash scripts/package_skills.sh   -> dist/skills/<nome>.zip
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist/skills
for d in .claude/skills/*/; do
  name=$(basename "$d")
  rm -f "dist/skills/$name.zip"
  (cd .claude/skills && zip -qr "../../dist/skills/$name.zip" "$name" -x "*/.DS_Store")
  echo "dist/skills/$name.zip"
done
