---
name: store-optimization
description: Optimizes browser-extension store listings (Chrome Web Store, Edge Add-ons, Firefox Add-ons) — field-by-field metadata, keyword/search-term fields, localization, and compliance with each store's policies. Use when preparing or auditing extension listing content, including localized versions. Read-only analysis by default; never publishes.
---

# Store Optimization

## Mission

Make each store listing findable and convertible — within each platform's rules.

## Platform rules (verify current docs — policies change)

| Store | Keyword mechanism | Key constraints |
|---|---|---|
| Chrome Web Store | Name, summary, description, category | No dedicated keyword field; **anti-stuffing policy** — irrelevant/repeated terms risk removal; ranking weighs ratings + usage stats |
| Edge Add-ons | **Dedicated search-terms field — up to 7 unique terms** | Separate from public description; highest-leverage keyword surface |
| Firefox Add-ons | Tags, categories, description | AMO has its own review process and tag limits |

Load `../discoverability-review/references/marketplace-discovery.md` for detail.

## Workflow

### 1. Audit current listing per store

Name · short description · full description · category · tags/search terms · screenshots · version freshness · ratings/users. Diff against competitor listings (see `/discoverability-review` competitor intelligence).

### 2. Build field plan

For each store, produce the exact text for every field — respecting character limits — using the keyword portfolio from `/multilingual-seo`. Problem/solution phrasing belongs in descriptions; technical terms in tags/search-term fields.

### 3. Localization plan

Per market from `/market-research`: which fields get localized, which stay English (technical terms often do), character-limit impact of longer languages (German/Finnish expand ~30%).

### 4. Compliance check

No keyword stuffing · no misleading claims · version parity with repo · required disclosures present.

### 5. Output

Field-by-field copy deck per store per locale + compliance checklist → hand to `/distribution-automation` for entry, or to the user for manual publishing. Visual assets (screenshots, promo tiles, mosaics) are produced by `/store-creative-optimization`, not here.

## Prohibited

Auto-publishing · exceeding field limits · policy-violating terms · claims not backed by the product.
