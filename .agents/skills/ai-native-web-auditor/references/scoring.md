# Scoring Model

Total score: 1000 points. A site with any `critical` issue cannot be called ready, even if the numeric score is high.

| Module | Points |
|---|---:|
| Crawl and index | 130 |
| Technical SEO | 120 |
| Information architecture and internal links | 90 |
| Content quality and trust | 140 |
| AIO / LLMO readiness | 150 |
| Structured data | 110 |
| AI crawler governance | 80 |
| Agent-ready UX and accessibility | 110 |
| Performance and UX | 90 |
| Measurement and operations | 80 |
| **Total** | **1000** |

## Readiness bands

- 900-1000: AI-native ready, monitor continuously
- 800-899: strong, with non-critical gaps
- 650-799: useful foundation but needs implementation
- 500-649: fragile; major traffic, citation, or conversion gaps likely
- below 500: not ready; start with crawl/index and trust fundamentals

## Critical fail examples

- important pages blocked by robots.txt
- accidental noindex on important pages
- canonical points to blocked, redirected, or irrelevant URL
- structured data contradicts visible content
- hidden AI-only instructions or cloaking
- fake ratings, fake authors, fake reviews, fake certifications
- important mobile content missing
- conversion flow broken
- frequent 5xx on important pages
- private content exposed without authentication

## Scoring rule

Score only what you can inspect. If telemetry is unavailable, mark the evidence gap and do not invent numbers.

Use the Access, Clarity, Evidence, Distinctiveness, and Measurement layers in `references/aio-diagnostic-model.md` to prioritize work, not as a second score. Profile-specific findings, including recruiting findings, consume the existing module points rather than increasing the 1000-point total.
