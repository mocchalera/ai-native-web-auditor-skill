# AI Native Web Audit Summary

Target: https://example.com
Mode: audit_only
Readiness: Needs implementation
Score: 720 / 1000

## Critical findings

None confirmed in this sample.

## High-priority findings

1. Service pages do not clearly state service area, exclusions, or deliverables.
2. Contact form inputs lack autocomplete attributes and accessible error text.
3. JSON-LD exists on the homepage but not on service pages.
4. AI crawler training/search policy is not documented.

## Recommended next steps

1. Add service summary blocks and decision tables.
2. Add Organization, Service, BreadcrumbList JSON-LD.
3. Improve contact form semantics.
4. Decide robots.txt policy for OAI-SearchBot, GPTBot, Google-Extended, and Bingbot.
5. Configure monitoring for AI referrals and crawler logs.
