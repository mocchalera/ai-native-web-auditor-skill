#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_SRC="$ROOT/skills/ai-native-web-auditor"
TARGET="${1:-all}"

copy_skill() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  rm -rf "$dest"
  cp -R "$SKILL_SRC" "$dest"
  echo "Installed: $dest"
}

case "$TARGET" in
  codex)
    copy_skill "$HOME/.agents/skills/ai-native-web-auditor"
    ;;
  claude)
    copy_skill "$HOME/.claude/skills/ai-native-web-auditor"
    ;;
  antigravity)
    copy_skill "$HOME/.gemini/antigravity/skills/ai-native-web-auditor"
    ;;
  all)
    copy_skill "$HOME/.agents/skills/ai-native-web-auditor"
    copy_skill "$HOME/.claude/skills/ai-native-web-auditor"
    copy_skill "$HOME/.gemini/antigravity/skills/ai-native-web-auditor"
    ;;
  *)
    echo "Usage: $0 [codex|claude|antigravity|all]" >&2
    exit 2
    ;;
esac
