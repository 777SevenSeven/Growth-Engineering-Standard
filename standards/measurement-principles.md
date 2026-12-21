# Measurement Principles — Telemetry & Growth Engineering

> *Measure what matters. Collect only what is necessary. Turn reliable evidence into product decisions.*

**Status:** Core Standard (Layer 1 — binding)
**Scope:** Every product in the ecosystem — browser extensions, SaaS, APIs, web apps, products with onboarding.
**Platform note:** Principles here are vendor-neutral. Platform-specific mechanics (GA4 Measurement Protocol, PostHog, Amplitude) live in platform adapters, never in this file.

---

## 1. Philosophy

Measurement exists to **change decisions**, not to accumulate data. Before instrumenting anything, answer:

1. **What decision will this data enable?** If no decision changes based on the answer, don't collect it.
2. **What is the minimum data that answers it?** Collect the smallest sufficient set.
3. **How will we know the data is trustworthy?** See `analytics-quality.md` — unverified data is worse than no data (it produces confident wrong conclusions).

Anti-goal: instrumenting "just in case." Every event is a maintenance liability, a privacy surface, and a potential source of misleading metrics.

## 2. The five pillars

| Pillar | Standard | Question it answers |
|---|---|---|
| Telemetry Engineering | `telemetry-architecture.md`, `event-taxonomy.md`, `event-naming.md` | How do interactions become trustworthy events? |
| Product Analytics | `product-metrics.md`, `funnel-and-cohort-analysis.md`, `value-delivery.md` | What do the events mean — and what value did the product actually deliver? |
| Growth Engineering | `growth-metrics.md`, `experimentation.md` | What do we do with what we learn? |
| Privacy & Trust | `privacy-and-data-minimization.md` | What are we allowed to collect? |
| Measurement Quality | `analytics-quality.md`, `measurement-governance.md` | Can we believe the numbers? |

## 3. Binding principles

### P1 — Event-driven, not clickstream
Track **product-meaningful occurrences** (a protection was delivered, an install completed, a rating was submitted), not UI mechanics (button clicked, page viewed). If the same action can happen through three UI paths, it is **one event**, not three.

### P2 — Minimum necessary collection
Every collected field must map to a documented purpose. "Might be useful later" is not a purpose. See `privacy-and-data-minimization.md`.

### P3 — Privacy is a design constraint, not a compliance checkbox
Anonymous does not automatically mean non-identifiable. Evaluate identifiers, property combinations, and data provenance — see `privacy-and-data-minimization.md` §Identity.

### P4 — Measurement must never break the product
Telemetry failures are silent and non-blocking. Queue, cap, flush, drop — never throw into the product path. See `telemetry-architecture.md` §Reliability.

### P5 — Verification is three states, not one
`Implemented` ≠ `Transport verified` ≠ `Analytics verified`. An HTTP 204 from an endpoint proves transport only — the event may still be rejected, mis-parameterized, or invisible in reports. See `analytics-quality.md`.

### P6 — Store metrics ≠ product metrics
Installs reported by Chrome Web Store, Firefox Add-ons stats, and GA4 events are **different measures of different things**. Never merge them into one "users" number without documenting the seam.

### P7 — Decisions need evidence labels
Every metric-driven recommendation carries: source, window, denominator, known limitations, and confidence. See `product-metrics.md`.

## 4. Maturity model

| Level | Name | Criterion |
|---|---|---|
| M0 | Uninstrumented | No structured measurement |
| M1 | Instrumented | Events documented in `event-specification.yaml` and implemented |
| M2 | Verified | Transport + analytics processing validated (see `analytics-quality.md`) |
| M3 | Analytical | Metrics, funnels and cohorts reliable enough to drive decisions |
| M4 | Optimized | Experiments run and decisions made on evidence |

A product does not need M4. The required level is set by product complexity and decision stakes — a utility extension may legitimately sit at M2.

## 5. Reference implementation

DevTools Enabler is the ecosystem's first reference case:

- Event spec: `examples/devtools-enabler/event-specification.yaml`
- Current state: M1→M2 (4 anonymous lifecycle/value events, transport verified 2026-12; analytics-level verification pending GA4 report review)
- Known limitation (documented, accepted): per-batch random `client_id` makes events unlinkable — no user/session/retention analysis possible. This is a deliberate privacy trade-off, recorded so future analysts don't misread the data.

## 6. What this standard is NOT

- Not a GA4/PostHog/Amplitude tutorial — platform mechanics go in adapters under `research/analytics-platforms.md`.
- Not a dashboarding spec — `dashboard-specification.md` (P1) covers presentation once M3 is reached.
- Not retroactive justification — instrument what the next decision needs, then grow deliberately.
