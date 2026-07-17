# AIO Diagnostic Model

Use this model to locate the earliest failure in the path from a published page to an AI-assisted decision. Do not infer hidden platform internals when direct evidence is unavailable.

## Answer pipeline

| Stage | Question | Typical evidence | Typical fixes |
|---|---|---|---|
| Discovery | Can the system find the URL and entity? | sitemap, internal links, index reports, external references | sitemap, navigation, internal links, entity connections |
| Access | Can it retrieve the intended public content? | HTTP response, robots.txt, rendered HTML, WAF/CDN logs | status, robots, WAF, rendering, authentication boundary |
| Understanding | Are entities, facts, conditions, dates, and relationships unambiguous? | visible text, JSON-LD, fact ledger, cross-page comparison | factual reconciliation, clearer wording, schema, canonical source |
| Selection | Does the content answer the decision question with useful evidence? | page sections, cited passages, first-party evidence, query data | answer blocks, comparisons, firsthand evidence, internal links |
| Generation and attribution | Is the observed answer accurate and properly sourced? | saved prompt run, answer, citations, date, locale, search mode | correct source facts, update stale pages, strengthen source routing, repeat observation |

Assign a finding to the earliest stage supported by evidence. A later symptom does not override an earlier defect. For example, an incorrect AI answer caused by contradictory official pages is an `understanding` defect, not primarily a generation defect.

## Five-layer triage

Use these layers to order work. Do not create a second numeric score; map them to the existing 1000-point modules.

| Layer | Pass condition | Existing score modules |
|---|---|---|
| Access | Important public information can be discovered and fetched | crawl and index, technical SEO, crawler governance, performance |
| Clarity | Page purpose, entity identity, conditions, dates, and canonical source are clear | information architecture, content quality, structured data |
| Evidence | Important claims have traceable support, scope, owner, and review date | content quality and trust, structured data |
| Distinctiveness | Content contains useful first-party experience, examples, data, or decisions | AIO/LLMO readiness, content quality and trust |
| Measurement | The team can observe accuracy, engagement, outcomes, and freshness | measurement and operations |

Fix the lowest incomplete layer first unless a critical safety, privacy, or conversion defect takes precedence.

## Finding fields

Include these fields when relevant:

```yaml
failure_stage: discovery | access | understanding | selection | generation-attribution | not-applicable
evidence_gap: "What could not be inspected"
source_of_truth: "Canonical URL, system, or owner"
information_owner: "Role or team responsible for approval"
verified_at: YYYY-MM-DD
expires_at: YYYY-MM-DD | null
```

Use `not-applicable` for issues such as keyboard focus or visual performance that do not belong to the answer pipeline.

## Measurement ladder

Keep the levels separate:

1. `availability`: public URL status, indexing, crawler success, WAF blocks, source freshness.
2. `visibility`: impressions, citations, cited pages, brand presence, factual accuracy.
3. `engagement`: referral sessions, landing pages, useful navigation, assisted-flow completion.
4. `outcome`: qualified inquiry, booking, purchase, application, retention, or another agreed business result.

Never describe availability as visibility, visibility as recommendation, citation as endorsement, or referral traffic as business outcome.

## Prompt observation record

Store enough context to reproduce an observation:

```yaml
platform: ""
surface_or_model: ""
observed_at: YYYY-MM-DDTHH:MM:SSZ
country: ""
language: ""
login_state: signed-out | signed-in | unknown
conversation_state: new | continued
search_mode: enabled | disabled | automatic | unknown
prompt: ""
answer_artifact: "Path, screenshot, or preserved text"
cited_urls: []
accuracy: accurate | partly-accurate | inaccurate | unverifiable
notes: ""
```

Repeat observations across dates when the conclusion depends on unstable generated output. Report the tested conditions and avoid calling the result a universal AI ranking.
