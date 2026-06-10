# Implementation Patterns

## Service page structure

```md
# Clear service name

## Summary
One short paragraph explaining who this is for, what it solves, and the outcome.

## Who it is for
- Specific audience
- Specific use case

## What is included
| Area | Included work | Deliverable |
|---|---|---|
| Strategy | Discovery and requirements | Audit memo |
| Implementation | Technical fixes | PR or CMS patch |

## Pricing and conditions
Explain ranges, what changes price, and what is not included.

## Evidence
Case studies, firsthand examples, photos, screenshots, test results, or client outcomes.

## FAQ
Answer real decision questions, not keyword-stuffed filler.
```

## Safe answer block

```html
<section aria-labelledby="summary-heading">
  <h2 id="summary-heading">Summary</h2>
  <p>This page explains ...</p>
  <ul>
    <li>Best for: ...</li>
    <li>Not ideal for: ...</li>
    <li>Typical next step: ...</li>
  </ul>
</section>
```

## Semantic form

```html
<form action="/contact" method="post">
  <label for="name">Name</label>
  <input id="name" name="name" type="text" autocomplete="name" required>

  <label for="email">Email</label>
  <input id="email" name="email" type="email" autocomplete="email" required>

  <label for="message">Message</label>
  <textarea id="message" name="message" required></textarea>

  <button type="submit">Send inquiry</button>
</form>
```

## Avoid

```html
<div onclick="submitForm()">Send</div>
```

Use real controls. Agents and assistive technologies should not need to infer basic interaction semantics.
