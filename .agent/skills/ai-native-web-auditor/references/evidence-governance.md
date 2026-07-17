# Evidence and Fact Governance

Use this reference for claims that affect comparison, eligibility, price, availability, safety, trust, or conversion.

## Evidence types

Classify source material before rewriting it:

| Type | Meaning | Publication rule |
|---|---|---|
| `official_fact` | Approved policy, specification, price, condition, date, or organization fact | Publish with scope, owner, and review date |
| `firsthand_experience` | A named or consented person's direct experience | Preserve context; do not generalize to everyone |
| `inference` | A conclusion drawn from facts or experiences | Label as analysis and state its basis |
| `unknown` | Not verified, contradictory, or unavailable | Keep as an evidence gap; do not fill with plausible prose |

Do not convert experience into policy, inference into fact, or unknown information into a marketing claim.

## Fact ledger

Create a ledger when important facts appear across multiple pages, systems, or external channels. Use `templates/fact-ledger.md`.

Minimum fields:

- stable claim ID;
- entity and topic;
- approved value and scope;
- evidence type;
- source of truth and supporting evidence;
- public/private publication boundary;
- information owner and approver;
- verified date, expiration or next review date;
- affected URLs and external channels;
- status: current, disputed, expired, draft, or withdrawn.

The public page does not need to display internal owner names, but the operational ledger must identify responsibility.

## Conflict handling

When values disagree:

1. Preserve the observed values and URLs as evidence.
2. Mark the claim `disputed`; do not choose the most convenient value.
3. Ask the information owner to approve the current value, scope, and effective date.
4. Choose a canonical public source.
5. Update visible text, structured data, internal links, feeds, and external channels together.
6. Record the change and verify that stale versions are removed, redirected, expired, or clearly historical.

Treat a structured-data value that contradicts visible content as a critical issue. Treat unresolved decision-critical contradictions as at least high severity.

## Decision-answer block

Use `templates/content-blocks/decision-answer-block.md` for questions that affect a user's choice. Include:

1. a direct answer in the first one or two sentences;
2. the audience, geography, time, product, role, or plan to which it applies;
3. exceptions and cases requiring individual confirmation;
4. the official fact, source, and verification date;
5. a relevant firsthand example when it adds decision value;
6. the next authoritative page or safe action.

Keep official facts and examples visually distinct. A firsthand example may illustrate how a policy worked once; it does not prove universal availability.

## Content-production workflow

1. Start from a real user decision question.
2. Identify the official fact owner and canonical source.
3. Gather firsthand material only with a defined use and consent boundary.
4. Separate facts, experiences, inference, and unknowns.
5. Draft the answer block and supporting narrative.
6. Verify numbers, names, roles, dates, and quotations against source records.
7. Obtain the required human, legal, privacy, or domain approval.
8. Publish visible content and structured data consistently.
9. Record affected URLs and the next review date.

AI may organize transcripts, group questions, propose headings, map claims to evidence, and create drafts. Humans must approve publication scope, meaning, factual promises, sensitive information, and final wording.

## Quality gates

- A reader can tell what is fact, experience, inference, or unknown.
- Important numbers include period, population or denominator, and source where relevant.
- Dates distinguish original publication from latest factual review.
- Claims can be traced back to an approved source or consented record.
- Counterexamples and limiting conditions are not removed merely because they weaken promotion.
- Withdrawn consent, expired facts, and closed offers have a removal or redaction path.
- The answer helps a user make an informed positive or negative decision.
