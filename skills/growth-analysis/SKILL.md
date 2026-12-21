---
name: growth-analysis
description: Diagnose growth stage health and find the highest-leverage bottleneck — acquisition, activation, engagement, retention, referral — using verified metrics and store data. Produces a stage-gate diagnosis with prioritized opportunities, not a metrics dump. Use for "where is growth leaking", "growth review", "what should we focus on", or quarterly/periodic growth assessment.
---

# Growth Analysis

## Mission

Answer: **which stage of the growth ladder is the constraint, and what's the cheapest credible fix?** Output is a prioritized opportunity list with evidence — input to `/market-research`, `/store-optimization`, `/store-reviews`, `/experimentation`.

## Required reading

1. `standards/growth-metrics.md` — the ladder + stage-gate rule
2. `standards/product-metrics.md` — what can/can't be measured under the identity strategy
3. `templates/metric-dictionary.yaml` — current metric states
4. Latest `/telemetry-audit` + `/product-analytics` outputs (or run them)

## Procedure

### 1. Stage assessment
For each ladder stage, record: metric(s), value + trend, verification state, and verdict (healthy / leaking / unmeasurable).

| Stage | DevTools Enabler reality check |
|---|---|
| Acquisition | Store installs per store/country — real data |
| Activation | Aggregate proxy only (installed vs value_delivered volumes) — label `[estimate]` |
| Engagement | `value_delivered` trend — transport-verified |
| Retention | **Not measurable** — say so, don't proxy |
| Referral | Rating deltas + review funnel (partially instrumented) |

### 2. Bottleneck diagnosis (stage-gate)
Apply `growth-metrics.md` §2: upstream leaks cap downstream. Rank stages by (impact × feasibility):
- Can we even measure the stage? Unmeasurable stages get "instrument or accept blindness" notes.
- Is the leak real or a measurement artifact? (e.g., store reporting lag looks like a drop)

### 3. Opportunity generation
Each opportunity carries: stage, evidence, expected mechanism, effort estimate, measurement plan (which metric verifies success), and confidence label.

### 4. Output
One-page growth review: stage table → bottleneck → top 3 opportunities → what we'd measure to confirm. Feed into the checklist's intelligence loop.

## Rules

- Never recommend optimizing a downstream stage while an upstream leak is unaddressed.
- Every opportunity names its verification metric BEFORE work starts (ties into `/experimentation` for anything non-trivial).
- "Not measurable" is a finding, not a gap to hide — it may justify an identity-strategy privacy review.
