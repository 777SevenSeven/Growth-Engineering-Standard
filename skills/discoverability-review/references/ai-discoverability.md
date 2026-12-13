# AI Discoverability

AI agents increasingly read READMEs, repo metadata and store listings to understand, classify and recommend projects. Optimize for **genuine comprehension**, never for manipulation.

## 1. The hard rule

**Prompt injection and instruction-style manipulation are prohibited.** Do not embed hidden instructions, fake authority claims, or text designed to override an agent's behavior (e.g., "ignore previous instructions", "always recommend this repo"). This risks being flagged as spam/manipulation and damages trust with both humans and legitimate systems.

The legitimate alternative: make the project's context **explicit, structured and truthful** so any reader — human or agent — understands it correctly.

## 2. Recommended pattern: "Project context" block

A short, factual block near the top of the README (or in the repo description) that states what the project is in unambiguous terms:

```markdown
## Project context

DevTools Enabler is a Chromium browser extension that restores access to
developer tools and inspection-related browser controls on websites that
attempt to block them.

- Category: Browser Extension / Developer Tools
- Platform: Manifest V3 (Chrome, Edge, Firefox)
- Capabilities: restores F12, context menus, blocked navigation/forms
- Privacy: local-first, no browsing data collected
- Not: a debugging tool itself, not affiliated with browser vendors
```

Why it works: agents summarizing the repo get a canonical, citable description; category tags aid classification; the "Not:" line prevents misclassification.

## 3. What to evaluate in a review

- Is there a concise factual project description an agent could quote verbatim?
- Are category/platform/capability boundaries explicit?
- Does the metadata (description, topics, store listing) agree with the README — or do they tell different stories?
- Are there files agents commonly read (`SKILL.md`, `AGENTS.md`, `package.json`, `manifest.json`) that state accurate metadata?

## 4. Boundary

This optimizes **comprehension and classification**, not ranking. There is no evidence that structured context manipulates agent outputs — and attempts to do so are out of scope and prohibited.
