# Output Contract

## Executive summary

```md
# AI Native Web Audit Summary

Target: https://example.com
Date: YYYY-MM-DD
Mode: audit_only | implementation_plan | code_patch | cms_patch | verify
Readiness: Strong | Needs implementation | Critical fail
Score: 742 / 1000

## Critical findings
1. ...

## Biggest opportunities
1. ...
```

## Issue schema

```yaml
- id: SEO-001
  severity: critical | high | medium | low
  module: crawl-index | seo | aio-llmo | structured-data | crawler-governance | agent-ready | performance | measurement
  page: https://example.com/path
  finding: "What is wrong"
  evidence:
    - "Observed artifact or test result"
  impact: "Why it matters"
  fix: "Specific implementation"
  verification: "How to confirm"
  status: open | fixed | needs-manual-review
```

## PR summary

```md
## Summary
- Fixed ...
- Added ...
- Verified ...

## Files changed
- `path/file`: reason

## Validation
- [ ] robots.txt checked
- [ ] sitemap checked
- [ ] rendered HTML checked
- [ ] JSON-LD parses
- [ ] forms still work
- [ ] no new critical issues

## Remaining risks
- ...
```

## Monitoring plan

```yaml
weekly:
  - index coverage
  - top landing pages
  - crawler access logs
  - AI/search referral traffic
monthly:
  - content freshness
  - structured data validation
  - competitor AI answer comparison
  - agent task completion test
quarterly:
  - crawler policy review
  - schema and guideline update review
```
