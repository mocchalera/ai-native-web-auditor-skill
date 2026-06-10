# Agent Compatibility Notes

## Shared standard

The package uses `SKILL.md` directories for reusable workflows and `AGENTS.md` for repository-level agent guidance.

## Codex

- Root guidance: `AGENTS.md`
- Skill: `.agents/skills/ai-native-web-auditor/SKILL.md`
- Optional metadata: `.agents/skills/ai-native-web-auditor/agents/openai.yaml`

## Claude Code

- Root guidance: `CLAUDE.md`
- Skill: `.claude/skills/ai-native-web-auditor/SKILL.md`
- Scoped rules: `.claude/rules/*.md`

`CLAUDE.md` imports `AGENTS.md` to avoid duplicated shared guidance.

## Antigravity

- Workspace skill: `.agent/skills/ai-native-web-auditor/SKILL.md`
- Global skill install target: `~/.gemini/antigravity/skills/ai-native-web-auditor/`

## Cursor

- Project rules: `.cursor/rules/ai-native-web-auditor.mdc`
- The Cursor rule does not replace the skill; it guides Cursor while editing or using this repository.

## Maintenance

The canonical skill source is:

```text
skills/ai-native-web-auditor/
```

Run this after editing the canonical skill:

```bash
python3 scripts/sync_skill_copies.py
```
