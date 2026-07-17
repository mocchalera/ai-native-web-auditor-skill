# Contributing

Contributions are welcome if they improve practical, ethical, verifiable website readiness.

## Ground rules

- Do not add black-hat SEO, spam, cloaking, hidden text, fake reviews, fake citations, or deceptive structured data tactics.
- Do not claim guaranteed rankings, indexing, AI citations, traffic, or conversions.
- Prefer official documentation for volatile platform behavior.
- Keep skill instructions concise and move details to references.
- Keep canonical and adapter skill copies synchronized.

## Development

```bash
python3 scripts/validate_package.py
python3 -m unittest discover -s tests -v
```

If you change the canonical skill, run:

```bash
python3 scripts/sync_skill_copies.py
python3 scripts/validate_package.py
```

## Pull request checklist

- [ ] The change improves audit quality, implementation safety, compatibility, or documentation.
- [ ] No guarantee language was introduced.
- [ ] No spam or deceptive tactics were introduced.
- [ ] Validation passes.
- [ ] Docs were updated if behavior changed.
