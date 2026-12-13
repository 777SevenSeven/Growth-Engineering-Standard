---
name: store-reviews
description: Legitimate rating/review acquisition strategy for browser-extension store listings — in-product prompt timing tied to confirmed value, per-store review mechanics (Chrome Web Store, Edge Add-ons, Firefox AMO), policy constraints (no incentives, no gating), and measurement loop. Use when asked how to get more stars/ratings/reviews, why ratings are low, or to design a review-prompt strategy. Never manipulates or fabricates reviews.
---

# Store Reviews & Rating Acquisition

## Mission

Grow store rating count and average **legitimately** — ratings are the biggest ranking lever on Chrome/Edge (see `verticals/browser-extensions/SKILL.md` rule 3) and the strongest social proof at install time.

## Core principle — ask after value, never before

A review prompt converts only when the user has *just experienced the product working*. Timing is the whole game:

| Moment | Conversion | Policy risk |
|---|---|---|
| On install / first run | ~0% — user hasn't seen value | High — feels like gating |
| After confirmed value event (VVE) | Highest — reciprocity peak | Low |
| After N successful uses / day 3+ | Good — proven habit | Low |
| After an error/crash | **Never** — guaranteed 1★ | — |
| Random periodic nag | Burns trust, review fatigue | Medium |

For DevTools Enabler the natural trigger is: **first successful unblock on a site** (the `value_delivered` event in `docs/product-analytics.md`) or after the 3rd distinct site protected.

## Policy constraints (verify current docs — they change)

- **No incentives** for reviews (Chrome, AMO, Edge all prohibit)
- **No gating** — never block or degrade functionality until the user reviews
- **No review solicitation inside the store listing** itself
- **No fake engagement** — no asking friends/family to rate, no review exchanges (repo binding rule)
- AMO is strictest: incentivized or manipulated reviews get add-ons banned
- Deep-linking to the store review page is allowed; intercepting/redirecting is not

## Per-store mechanics

| Store | Review surface | Notes |
|---|---|---|
| Chrome Web Store | `https://chromewebstore.google.com/detail/<id>/reviews` | No official prompt API — link out or use the lifecycle page (`/onboarding` skill in Engineering Standard) |
| Edge Add-ons | Partner Center → Ratings & reviews | Similar; check current review URL format |
| Firefox AMO | `addons.mozilla.org/firefox/addon/<slug>/reviews/` | AMO review guidelines are the strictest — read before implementing |

The install/update lifecycle page (new-tab onboarding + what's-new + social proof + review CTA) is specified in **Browser-Extension-Engineering-Standard `/onboarding`** — implement there; this skill owns the timing/policy/funnel side.

## Implementation pattern (extension-side)

1. Instrument the VVE locally (already done — `blockStats`/activity log in DevTools Enabler)
2. Count qualifying moments in `storage.local` (e.g., `sitesProtected`, `valueEvents`)
3. When threshold hit AND not yet asked (`reviewPromptShown` flag):
   - Show a **dismissible, honest** prompt inside the popup: "Está ajudando? Avalie na Chrome Web Store" — never pre-select a rating, never imply the rating choice
   - "Agora não" must be as easy as "Avaliar"; record dismissal, don't re-ask for 90+ days
4. Link directly to the store's review section for the *correct* browser/store (detect via `navigator.userAgent` / `browser` API)

## Telemetry is required — ratings are a funnel, not a wish

Star acquisition without measurement is guessing. Before designing prompts, verify the product actually emits the events the funnel needs:

| Funnel stage | Event needed | Typical source |
|---|---|---|
| Install | `extension_installed` | `runtime.onInstalled` |
| Activation | `extension_activated` (first meaningful use per install) | toggle/first VVE |
| Value delivered | `value_delivered` (the VVE — e.g. successful unblock) | product analytics layer |
| Prompt shown | `review_prompt_shown` | prompt component |
| Prompt clicked | `review_prompt_clicked` | link-out handler |
| Store-side | rating count + average per store | store dashboards / CSV exports |

**Rules:**

- If the extension is zero-telemetry/local-only, say so explicitly and scope the strategy to store-side metrics + local counters — do NOT pretend cross-user funnel data exists.
- If telemetry exists, it must be privacy-first: anonymous ID, no URLs/hostnames/content, aggregated high-frequency events, documented in the product's analytics doc.
- The funnel metrics that matter: activation rate (installed→activated), VVE rate (activated→value), prompt→click rate, and review delta per store per period.
- Low click-through on prompts with high VVE rate = copy/placement problem; low VVE rate = product problem — fix the product before pushing prompts.

## Measurement

- Baseline: current rating count + average per store (record in the dated report)
- Track: prompt shown → clicked → (store-side) review count delta at +30/+90 days
- If telemetry endpoint exists: join `review_prompt_*` events with store review deltas; if not, use store dashboards only and label confidence accordingly
- Feed results back to `/discoverability-review` — rating count is a ranking input
- Low ratings with high installs = product problem, not a marketing problem — investigate 1★ review text before pushing prompts harder

## What this skill does NOT do

- Write fake reviews or astroturf
- Gate features behind reviews
- Offer incentives (gift cards, premium unlocks)
- Prompt on error states or before value is delivered

## Output

Review-prompt spec per store (trigger event, threshold, copy draft, dismissal policy, measurement plan) → implement in product code or hand to engineering checklist.
