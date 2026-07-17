# AGENTS.md

## Project purpose

This repository distributes the `ai-native-web-auditor` skill for agents that audit and implement modern website readiness across SEO, AIO/AI Search, LLMO, structured data, crawler governance, accessibility, Core Web Vitals, and agent-ready action flows.

## Repository expectations

- Preserve compatibility files for Codex, Claude Code, Antigravity, Cursor, and generic AGENTS.md-compatible agents.
- Keep the canonical skill in `skills/ai-native-web-auditor/` and synchronize copies under `.agents/skills/`, `.claude/skills/`, and `.agent/skills/`.
- Do not remove safety guardrails against spam, cloaking, fake reviews, fake citations, fake structured data, or hidden AI-only instructions.
- Do not claim guaranteed rankings, indexing, AI citations, traffic, or conversions.
- Prefer official search engine, AI platform, browser, and schema documentation for volatile claims.
- When changing scripts, run package validation before finishing.

## Validation commands

```bash
python3 scripts/validate_package.py
python3 -m unittest discover -s tests -v
python3 .agents/skills/ai-native-web-auditor/scripts/audit_site.py https://example.com --max-pages 1 --format json
```

The second command requires network access and may fail in offline sandboxes. If it fails due to network restrictions, report that honestly.

## Code style

- Python scripts must use the standard library unless a dependency is clearly justified.
- Keep scripts deterministic, readable, and safe by default.
- Avoid destructive operations.
- Avoid automatically modifying live websites unless the user explicitly authorizes implementation.

## Documentation style

- Be precise about what is verified, inferred, or unknown.
- Use "readiness", "eligibility", and "verification" language rather than guarantees.
- Separate human-facing experience, AI-readable truth, and agent-action readiness.
- Keep examples truthful and avoid manipulative SEO/AIO tactics.

## Pull request checklist

- [ ] Canonical skill and adapter copies are synchronized.
- [ ] `scripts/validate_package.py` passes.
- [ ] README and docs still match the actual file layout.
- [ ] New guidance does not conflict with safety guardrails.
- [ ] Any volatile platform claim is backed by current official documentation.
