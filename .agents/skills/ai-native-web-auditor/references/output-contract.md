# Output Contract

## Executive summary

```md
# AI Native Web Audit Summary

Target: https://example.com
Date: YYYY-MM-DD
Mode: audit_only | implementation_plan | code_patch | cms_patch | verify
Profile: generic | recruiting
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
  profile: generic | recruiting
  failure_stage: discovery | access | understanding | selection | generation-attribution | not-applicable
  page: https://example.com/path
  finding: "What is wrong"
  evidence:
    - "Observed artifact or test result"
  impact: "Why it matters"
  fix: "Specific implementation"
  verification: "How to confirm"
  evidence_gap: "What could not be inspected"
  source_of_truth: "Canonical URL, system, or owner"
  information_owner: "Responsible role or team"
  verified_at: YYYY-MM-DD
  expires_at: YYYY-MM-DD | null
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
availability:
  - index coverage and important URL status
  - crawler access and WAF/CDN blocks
  - source freshness and expired content
visibility:
  - official impressions or citation reports when available
  - fixed-prompt answer accuracy and cited URLs
engagement:
  - AI/search referral sessions
  - landing-page and decision-content use
outcome:
  - agreed conversion and quality signals
operations:
  - information-owner review
  - structured-data and policy validation
```

## Evidence gaps and ownership

```yaml
evidence_gaps:
  - artifact: "Server logs"
    impact: "Crawler access could not be verified"
information_actions:
  - claim_id: "FACT-001"
    owner: "Responsible team"
    action: "Reconcile the current value across channels"
    due: YYYY-MM-DD
```
