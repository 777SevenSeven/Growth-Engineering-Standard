# Checklist — Growth Engineering Standard

Agent checklist for market discovery, international growth and store distribution.

**Entry point:** start here for "where should this product grow / how do we reach users" work.
**Prerequisites:** none (first in chain).
**Next repo:** Browser-Extension-Engineering-Standard (build quality for the prioritized work).

## 1. Niche & context

- [ ] `/niche-detection` run → vertical pack selected
- [ ] Product constraints documented (locales supported, maintenance capacity)

## 2. Market research

- [ ] `/market-research` on available data (analytics CSVs > store stats > estimates)
- [ ] Market Opportunity Score per candidate country/language with evidence labels

## 3. Internationalization (market-level)

- [ ] `/internationalization` matrix: market × language, sequencing, scope decision
- [ ] Every recommendation carries evidence + confidence label

## 4. Localization execution

- [ ] `/multilingual-seo`: per-market keyword portfolios (native-language intent, not translated EN keywords)
- [ ] `/store-optimization`: field-by-field listing copy per store (Chrome Web Store, AMO, Edge Add-ons — **all three**)
- [ ] `/store-creative-optimization`: localized visual assets spec'd per store requirements

## 5. Distribution

- [ ] `/distribution-automation`: forms filled via Playwright MCP → **human approval gate** → publish
- [ ] Distribution log updated with what was submitted where

## 6. Measurement layer (feeds the loop)

- [ ] `/telemetry-audit` run on the product → event spec current, privacy gate PASS, verification states honest
- [ ] Metrics consumed by decisions are `analytics_verified` (not just transport-verified)
- [ ] Store-side metrics (installs/ratings per store) kept separate from product-event metrics — different units

## 7. Intelligence loop

- [ ] `/discoverability-review`: keyword/competition/topics intelligence refreshed
- [ ] Results measured post-publish; failures recorded as data for next cycle

## Handoff

✅ This repo's checklist complete.

**Continue to:** [Browser-Extension-Engineering-Standard/CHECKLIST.md](https://github.com/777SevenSeven/Browser-Extension-Engineering-Standard/blob/main/CHECKLIST.md)
— implement/verify the prioritized work at engineering quality.
