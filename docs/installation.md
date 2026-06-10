# Installation

## Repository-scoped usage

Clone or copy this repository into a project. The included adapter files let supported agents discover the skill from the repository.

## Codex

Codex repository skills live under:

```text
.agents/skills/<skill-name>/SKILL.md
```

This package includes:

```text
.agents/skills/ai-native-web-auditor/SKILL.md
```

Codex also reads root `AGENTS.md` as project guidance.

## Claude Code

Claude Code project skills live under:

```text
.claude/skills/<skill-name>/SKILL.md
```

This package includes:

```text
.claude/skills/ai-native-web-auditor/SKILL.md
```

The root `CLAUDE.md` imports `AGENTS.md` so Claude receives the shared project guidance without duplicating instructions.

## Google Antigravity

Antigravity workspace skills live under:

```text
.agent/skills/<skill-name>/SKILL.md
```

This package includes:

```text
.agent/skills/ai-native-web-auditor/SKILL.md
```

## Cursor

Cursor Project Rules are under:

```text
.cursor/rules/*.mdc
```

This package includes:

```text
.cursor/rules/ai-native-web-auditor.mdc
```

## Local install helper

```bash
./scripts/install-local.sh all
```

This copies the skill into common user-level skill directories where supported:

- `~/.agents/skills/ai-native-web-auditor`
- `~/.claude/skills/ai-native-web-auditor`
- `~/.gemini/antigravity/skills/ai-native-web-auditor`

Review files before installing globally.
