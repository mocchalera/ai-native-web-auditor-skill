# Recruiting Profile

Use this profile for career sites, employer-brand pages, job listings, hiring campaigns, and recruiting-related AIO audits.

## Contents

1. Outcomes and scope
2. Candidate decision map
3. Required page inventory
4. Recruiting facts and entities
5. JobPosting lifecycle
6. Firsthand content and interviews
7. Application flow
8. Measurement
9. Severity and automation boundaries

## 1. Outcomes and scope

Optimize for accurate candidate decisions, not maximum applications or maximum AI mentions. Confirm:

- the priority role, geography, employment type, and candidate group;
- the canonical careers domain and external job channels;
- the active application path and responsible recruiting team;
- the candidate questions whose accuracy matters most;
- the current source of truth for job and policy facts.

A strong result lets a candidate understand the company, compare the work, see the working reality, and decide whether to apply.

## 2. Candidate decision map

Build questions across three axes. Use `templates/candidate-question-map.md`.

### Candidate context

- new graduate, early-career, experienced, returning, career-changing;
- location, language, work authorization, remote constraints;
- relevant skills, life circumstances, and decision priorities.

Collect only personal or sensitive dimensions that are necessary, lawful, consented, and safely handled.

### Decision stage

- awareness: what the company and role are;
- interest: whether the candidate could plausibly do the work;
- comparison: how the role, conditions, and reality differ;
- application: requirements, process, timing, and accommodations;
- selection: unresolved risks and expectations;
- offer: start conditions and the first 90 days.

### Question category

- work and a typical day;
- goals, evaluation, difficulty, and support;
- compensation, benefits, hours, location, and remote conditions;
- training, onboarding, and first-90-day expectations;
- team, manager, consultation, and conflict handling;
- career paths and mobility;
- fit, non-fit, selection, and preparation.

Prioritize questions by frequency, decision impact, misinformation risk, official responsibility, and need for firsthand evidence. Do not set a required FAQ count.

## 3. Required page inventory

Inspect or recommend:

- careers home: company and hiring overview, active roles, work, people, policies;
- job detail: one canonical URL per active job;
- work or project pages: constraints, responsibilities, decisions, and outcomes;
- people or team pages: current role, scope, expertise, and relationship to the work;
- workplace and policy pages: eligible people, conditions, exceptions, and confirmation date;
- recruiting FAQ: questions candidates actually ask;
- application and selection pages: steps, timing, requirements, accommodations, privacy, success/error states.

Verify descriptive internal links between official facts, firsthand stories, active jobs, and the application path.

## 4. Recruiting facts and entities

Maintain a fact ledger for:

- legal organization name and employer brand;
- business, team, role, reporting line, and location;
- employment type, responsibilities, requirements, compensation, benefits, and hours;
- remote or hybrid eligibility, region, exceptions, and required attendance;
- evaluation, training, selection steps, application status, publication date, and closing date.

Compare the canonical site with ATS pages and external job channels. Mark unresolved differences as disputed; do not silently pick one.

Use consistent relationships among `Organization`, `Person`, job, team, and location. Link `hiringOrganization` to the same employer identity shown to candidates.

## 5. JobPosting lifecycle

For each active job:

- use one canonical public URL;
- return 200 and permit intended search crawling;
- show the current job title, description, employment type, organization, location or remote scope, date posted, deadline when used, and application method;
- keep visible content and `JobPosting` JSON-LD consistent;
- identify the owner and review cadence;
- verify the application link and form.

On a material change, update visible text, structured data, sitemap/feed, ATS, and external channels together. On closure, expire or remove the job markup and use the appropriate status, redirect, archive, or removal behavior. Do not leave an active-looking application path for a closed role.

Use `templates/schema/jobposting.jsonld` for an on-site role or `templates/schema/jobposting-remote.jsonld` for a remote role as a starting point only. Verify current official eligibility requirements before implementation because platform requirements can change.

## 6. Firsthand content and interviews

Prefer concrete events over promotional labels. Ask about:

- pre-join uncertainty and expectation gaps;
- a recent task or project;
- a difficult decision, mistake, or tradeoff;
- how a manager, colleague, or policy helped or failed to help;
- what remains difficult;
- who may not fit the role or environment.

Separate the official rule from the employee's experience of that rule. Include counterexamples and conditions that change the experience.

For interview programs:

- define the research purpose before choosing participants;
- sample for relevant differences rather than selecting only enthusiastic employees;
- standardize consent, recording, anonymity, reuse, and withdrawal rules;
- calibrate interviewers and check for leading questions;
- preserve source audio/transcript links, verification, edits, and approval scope;
- review gaps after small waves and stop or expand based on information needs, not a magic participant count.

Never claim that a fixed number of questions, interviews, or articles causes AI learning, citation, or ranking.

## 7. Application flow

Test the complete candidate flow:

1. discover an active role;
2. understand requirements and conditions;
3. start an application through an identifiable link or button;
4. complete labeled fields with appropriate names, types, and autocomplete;
5. understand validation errors, required documents, privacy use, and consent;
6. receive an unambiguous success state and next-step expectation.

Do not bypass CAPTCHA or anti-abuse controls. Report when protections unnecessarily block accessibility or legitimate assisted use.

## 8. Measurement

Track:

- availability: active job status, indexability, crawler access, expired-job residue;
- visibility: impressions/citations where officially available, cited URL, and answer accuracy for fixed candidate questions;
- engagement: referrals, job-detail use, FAQ/story navigation, application starts;
- outcome: completed applications, qualification, candidate understanding, interview quality, and misinformation incidents.

Record the tested platform, date, locale, account state, search mode, prompt, answer, and cited URLs. Do not call a one-time answer a ranking.

## 9. Severity and automation boundaries

Treat as critical when evidence supports:

- private interview or candidate data is publicly exposed;
- structured data materially contradicts visible job conditions;
- the application flow is broken for an active priority role;
- a security or access-control change exposes non-public material.

Treat active-looking closed roles, decision-critical cross-channel contradictions, and missing application requirements as high unless context justifies another severity.

Automate syntax, HTTP, canonical, date, schema-field, and form-semantic checks. Require manual review for cross-channel truth, policy interpretation, interview consent, representative claims, legal obligations, candidate usefulness, and visible/schema consistency beyond simple comparisons.
