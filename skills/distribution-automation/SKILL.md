---
name: distribution-automation
description: Fills store/portal listing fields via Playwright MCP — prepares localized metadata, validates character limits, generates a change report, and always waits for human approval before publishing. Use when the user wants to apply listing changes across Chrome Web Store, Edge Add-ons, Firefox AMO or similar dashboards. Never publishes or submits without explicit approval.
---

# Distribution Automation

## Mission

Automate the mechanical part of distribution — form filling, validation, reporting — while keeping **humans in control of everything that ships**.

## Architecture

- **Skills decide WHAT** (intelligence: keywords, markets, copy) — see sibling skills
- **Playwright MCP does HOW** (browser interaction with dashboards)
- **Human approves** before any publish/submit action

## Workflow

### 1. Prepare

Input: approved copy deck from `/store-optimization` + target locales. Confirm target platform(s) and that the user is logged in / provides session. **Cross-check target locales against the package's `_locales/` folders** — a listing locale the package doesn't ship will fall back to `default_locale` or fail store validation; record every mismatch in the change report.

### 2. Per-platform adapter

Each store has different dashboard flows. Before automating a platform for the first time, map its fields: where name/summary/description/tags/search-terms/locales live, character limits, save vs. submit semantics. Record the map in the project docs for reuse.

### 3. Fill — draft mode only

Use Playwright MCP to navigate and fill fields. **Never click Publish/Submit/Send for review.** Stop at the review/preview state.

### 4. Validate

- Character limits per field
- Required fields complete per locale
- Listing locales ⊆ package `_locales/` (or documented exception — store falls back to default locale)
- No placeholder text, no encoding issues
- Version/metadata consistency with repo

### 5. Report + approval gate

Produce a change report: platform · locale · field · old value → new value. Present to user. **Explicit approval required per platform or per batch** — record the approval.

### 6. Publish (only after approval)

Execute the publish action, capture confirmation/screenshot, record what went live and when.

## Feedback loop (critical)

After publishing, schedule/perform before-after measurement: installs by country, listing impressions, conversion, ratings — over a defined window. Feed results back into `/market-research` so the next cycle learns which languages and keywords actually worked. **Experiments that fail are data, not waste** — record them.

## Prohibited

Publishing without explicit per-batch approval · storing credentials in the repo · bypassing store review processes · automating actions beyond form filling (no review manipulation, no fake installs/ratings — platform-policy violation and fraud).
