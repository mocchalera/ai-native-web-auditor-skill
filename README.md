# AI Native Web Auditor / Implementer Skill

A portable agent skill for auditing, implementing, and verifying modern website readiness across:

- SEO: crawlability, indexability, metadata, information architecture, structured data;
- AIO / AI Search: AI answer visibility, extractable facts, citation-ready content, entity clarity;
- LLMO: LLM-readable official truth layers, summaries, comparisons, evidence, freshness;
- Agent-ready UX: semantic HTML, accessible forms, deterministic inquiry/reservation/checkout flows;
- AI crawler governance: robots.txt and CDN/WAF policy for search vs training crawlers;
- Performance and accessibility: Core Web Vitals, semantic controls, mobile usability.

This repository is designed to be copied into public GitHub repositories and used by major coding agents.

## Supported agents

| Agent/tool | Included support |
|---|---|
| OpenAI Codex | `AGENTS.md` and `.agents/skills/ai-native-web-auditor/SKILL.md` |
| Claude Code | `CLAUDE.md`, `.claude/skills/ai-native-web-auditor/SKILL.md`, `.claude/rules/` |
| Google Antigravity | `.agent/skills/ai-native-web-auditor/SKILL.md` |
| Cursor | `.cursor/rules/ai-native-web-auditor.mdc` |
| Other AGENTS.md-compatible agents | root `AGENTS.md` |

## Important promise boundary

This skill does **not** guarantee rankings, indexing, AI Overview inclusion, ChatGPT citation, traffic, or conversions.

It does aim to create the strongest verifiable implementation state:

- no known critical crawl/index defects;
- visible content and machine-readable data are consistent;
- AI search and LLM systems can read accurate official facts;
- structured data is valid and truthful;
- action flows are usable by humans, assistive tech, and agents;
- monitoring is defined so improvements can be measured.

## Quick start

### Use inside this repository

Open the repository in Codex, Claude Code, Antigravity, or Cursor and ask:

```text
Use the AI Native Web Auditor skill to audit https://example.com for SEO, AIO, LLMO, structured data, AI crawler policy, and agent-ready UX. Produce prioritized fixes.
```

### Run the deterministic first-pass audit

```bash
python3 .agents/skills/ai-native-web-auditor/scripts/audit_site.py https://example.com --max-pages 20 --format markdown --out audit-report.md
```

This script uses static HTML only. It is a starting point, not a replacement for rendered-page testing, Search Console, Bing Webmaster Tools, server logs, or manual review.

### Install locally for all supported agents

```bash
chmod +x scripts/install-local.sh
./scripts/install-local.sh all
```

## Repository layout

```text
.
├── AGENTS.md                              # Cross-agent project instructions
├── CLAUDE.md                              # Claude Code entrypoint; imports AGENTS.md
├── .agents/skills/ai-native-web-auditor/  # Codex skill copy
├── .claude/skills/ai-native-web-auditor/  # Claude Code skill copy
├── .agent/skills/ai-native-web-auditor/   # Antigravity skill copy
├── .cursor/rules/                         # Cursor Project Rules
├── skills/ai-native-web-auditor/          # Canonical skill source
├── docs/                                  # Methodology and install docs
├── templates/                             # Reports, robots.txt, JSON-LD, content blocks
├── examples/                              # Example inputs and reports
└── scripts/                               # Package validation and installation helpers
```

## Core concept

> Human Experience. AI Truth. Agent Action.

The skill treats a modern website as a three-layer system:

1. **Human Experience Layer**: emotion, clarity, trust, interaction, conversion.
2. **AI Truth Layer**: crawlable official facts, structured entities, evidence, dates, policy.
3. **Agent Action Layer**: semantic forms, stable flows, accessible controls, deterministic outcomes.

## License

MIT. See [LICENSE](LICENSE).
