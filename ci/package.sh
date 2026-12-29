#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
git archive --format=zip --prefix=fintech-equity-research/ -o dist/research.zip HEAD -- \
  .mcp.json CONTRIBUTING.md LICENSE LICENSES.md NOTICE.md SECURITY.md FORMAT.md README*.md SKILL.md requirements.txt \
  anthropic-equity-research-skills assets commands config docs mcp-server prompts scripts skills
cd dist
unzip -tq research.zip
sha256sum research.zip > research.zip.sha256
python3 ../ci/package_skill.py
for item in SKILL.md copilot-skill.zip octagon.html; do
  sha256sum "$item" > "$item.sha256"
done
