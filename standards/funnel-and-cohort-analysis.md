# Funnel & Cohort Analysis

> How to reconstruct user journeys — and when you honestly can't.

**Status:** Recommended Practices (Layer 2) with Layer-1 dependency on identity strategy
**Depends on:** `product-metrics.md`, `telemetry-architecture.md` §5

---

## 1. The identity precondition

A funnel is a sequence of events **for the same entity**. Before building any funnel, answer:

> Can events be linked to a common entity across the funnel steps?

| Identity strategy | Funnels possible? |
|---|---|
| Persistent ID | Yes — true per-user funnels |
| Per-batch random ID | **No** — each batch is a different "user"; only aggregate step counts exist |
| No ID | No |

With unlinkable IDs, the honest alternative is **aggregate step volumes**: `installs: X`, `value_delivered events: Y` — you get counts per stage but NOT conversion rates between them (denominators don't share a population). Report them as parallel measures, never as a funnel with percentages.

## 2. Funnel types (when identity allows)

- **Acquisition funnel**: impression → listing view → install → first run
- **Onboarding funnel**: install → onboarding start → step completions → dismissal/finish
- **Activation funnel**: first run → first feature use → first VVE
- **Review funnel**: VVE → prompt shown → prompt clicked → store review (store-side delta)
- **Retention cohort**: install week × return week matrix

## 3. Cohort analysis

- **Definition**: group users by a shared trait (install version, install week, locale, store) and track a metric over time.
- **Minimum viable cohort**: version cohorts — `v8.9.x installs` vs `v8.8.x installs` on `value_delivered` volume per week. Works even with aggregate data if events carry `v`.
- **Retention cohorts require persistent identity** — without it, substitute **version-cohort event volume** and label it honestly.

## 4. Analysis rules

- **Drop-off ≠ failure**: a step with low continuation may be optional by design. Check the spec's `once_per` and product intent before calling it a leak.
- **Window discipline**: state the window for every step ("within 7 days of install"). Unbounded funnels lie.
- **Simpson's check**: aggregate funnels can hide segment inversions — if locales/stores behave differently, segment before concluding.
- **Never fabricate linkage**: joining store installs to GA4 events by time-window approximation is estimation, not measurement — label `[estimate]`.

## 5. DevTools Enabler honest funnel

```
Store installs (CWS+AMO+Edge dashboards)     ← real denominator, store-reported
        │  (no per-user link — parallel measure, not a ratio)
        ▼
extension_installed events (GA4)            ← anonymous count
        ▼
value_delivered events (GA4, aggregated)     ← anonymous count
        ▼
prev_version_rating events (GA4)            ← anonymous count
Store ratings (per-store dashboards)        ← real outcome
```

What IS computable: event volume trends, version mix, locale mix, rating distribution.
What is NOT: install→activation %, retention, per-user journeys.
