# AI Native Web Audit Checklists

Use these checklists as evidence-based prompts. Do not mark an item as passed unless you inspected the relevant artifact.

## Crawl and index

- [ ] robots.txt returns 200 or intentional equivalent
- [ ] sitemap.xml exists or sitemap index exists
- [ ] canonical URLs are self-consistent and indexable
- [ ] important URLs are not blocked by robots.txt
- [ ] important URLs do not have accidental `noindex`
- [ ] sitemap URLs return 200 and are canonical
- [ ] primary navigation uses crawlable links
- [ ] important pages are reachable from internal links
- [ ] redirect chains are limited and intentional
- [ ] 404/5xx patterns are identified
- [ ] faceted/filter URLs have a clear index policy
- [ ] hreflang, if present, is reciprocal and valid
- [ ] mobile content includes the same primary content as desktop
- [ ] important text is not image-only or interaction-only

## SEO foundation

- [ ] each page has a unique descriptive title
- [ ] each page has a clear H1
- [ ] headings form a logical outline
- [ ] meta description accurately summarizes the page
- [ ] page purpose is obvious within the first viewport or first content block
- [ ] internal links use descriptive anchors
- [ ] images have useful alt text or empty alt when decorative
- [ ] breadcrumbs are present on deep pages
- [ ] Open Graph metadata exists for shareable pages
- [ ] organization/contact/trust signals are visible

## AIO / LLMO readiness

- [ ] each material issue is assigned to the earliest supported answer-pipeline failure stage
- [ ] page contains a concise answer/summary block
- [ ] entity names are consistent
- [ ] target audience and exclusions are explicit
- [ ] service area, pricing, availability, conditions, and policies are visible where relevant
- [ ] claims are backed by evidence, examples, or direct experience
- [ ] content includes non-generic firsthand material
- [ ] comparisons are structured and fair
- [ ] tables are HTML, not image-only
- [ ] dates and freshness signals are present where needed
- [ ] decision-critical claims have a source of truth, owner, verification date, and review/expiry rule
- [ ] official facts, firsthand experience, inference, and unknowns are distinguishable
- [ ] no hidden prompts or AI-only manipulative instructions exist

## Structured data

- [ ] JSON-LD is valid JSON
- [ ] schema type matches visible page purpose
- [ ] required properties are complete
- [ ] recommended properties are added when truthful
- [ ] visible content and structured data do not conflict
- [ ] image URLs are crawlable
- [ ] ratings/reviews/prices are not fabricated
- [ ] page-specific schema appears on the correct page

## AI crawler governance

- [ ] policy distinguishes search crawling from training crawling
- [ ] Googlebot policy is intentional
- [ ] Google-Extended policy is intentional
- [ ] OAI-SearchBot policy is intentional
- [ ] GPTBot policy is intentional
- [ ] Bingbot policy is intentional
- [ ] CDN/WAF does not unintentionally block verified desired bots
- [ ] private content is protected by authentication, not robots.txt alone
- [ ] server logs are reviewed when available

## Agent-ready UX and accessibility

- [ ] links use `<a href>`
- [ ] actions use `<button>` or semantic controls
- [ ] forms have labels, names, types, autocomplete, and validation
- [ ] errors and success states are visible and machine-readable
- [ ] keyboard navigation works
- [ ] focus states are visible
- [ ] modals and overlays are accessible
- [ ] filters and variants have readable state or stable URLs
- [ ] conversion flows are deterministic
- [ ] pricing, terms, shipping, returns, cancellation, and privacy are readable text

## Performance and UX

- [ ] LCP target <= 2.5s
- [ ] INP target < 200ms
- [ ] CLS target <= 0.1
- [ ] hero image is optimized and dimensioned
- [ ] lazy loading does not delay primary content
- [ ] fonts avoid excessive layout shift
- [ ] JavaScript bundle size is reasonable
- [ ] render-blocking resources are minimized
- [ ] mobile viewport and tap targets are usable

## Measurement

- [ ] availability, visibility, engagement, and outcome are reported separately
- [ ] Google Search Console is configured
- [ ] Bing Webmaster Tools is configured where relevant
- [ ] GA4 or equivalent analytics records AI referrals
- [ ] ChatGPT/Bing/Perplexity referrals are segmented where possible
- [ ] server/CDN logs retain bot user-agent and IP evidence
- [ ] conversion tracking is configured
- [ ] monthly freshness review exists
- [ ] AI citation and answer-quality reviews are scheduled
- [ ] prompt observations preserve platform, date, locale, login/search state, prompt, answer, and cited URLs

## Recruiting profile

When the target includes career pages, employer branding, hiring, or job listings, load and apply `references/domain-profiles/recruiting.md`. Do not mark recruiting checks as passed from generic page metadata alone.
