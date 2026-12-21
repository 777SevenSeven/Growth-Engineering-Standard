---
name: funnel-optimization
description: Diagnose funnel leaks and prioritize fixes — onboarding drop-off, activation gaps, review-prompt CTR, listing→install conversion. Works with whatever identity strategy the product has; produces honest aggregate or per-user analysis. Use for "why do users drop at X", "improve conversion", "onboarding funnel".
---

# Funnel Optimization

## Mission

Find where users (or aggregate flows) leak, and prescribe the smallest fix at the biggest leak — with measurement to verify the fix worked.

## Required reading

1. `standards/funnel-and-cohort-analysis.md` — feasibility per identity strategy (read §1 first, always)
2. `standards/product-metrics.md` — metric contract
3. `standards/experimentation.md` — how to verify the fix
4. Product's `event-specification.yaml` — what events actually exist

## Procedure

### 1. Map the funnel
List the steps the product claims to support (install → onboarding → first value → repeat value → review). For each step, record: event(s), whether they're emitted, verification state.

### 2. Feasibility gate
- Persistent ID → build true step-to-step conversion.
- Per-batch/anonymous → build **parallel step volumes** and explicitly state conversion rates are NOT computable. Look for leaks via: volume ratios across versions, store-side deltas (installs vs ratings), and local counters where available.

### 3. Leak diagnosis
For each candidate leak, rule out artifacts first:
- Is the step optional by design? (drop-off ≠ failure)
- Is the "leak" a reporting lag or instrumentation gap? (`/telemetry-audit` first if unsure)
- Is it a segment effect? (one store/locale dragging the aggregate — segment before concluding, per `funnel-and-cohort-analysis.md` §4)

### 4. Prioritize
Score leaks: `impact (users affected) × fixability (effort) × measurability (can we verify?)`. Instrumentation gaps that block measurement outrank speculative UX fixes.

### 5. Prescribe
Each fix gets: hypothesis, primary metric, guardrails, and a pointer to `/experimentation` registration if it's non-trivial. Link copy/placement fixes to `/store-optimization`; prompt-timing fixes to `/store-reviews`.

## Rules

- Never fabricate per-user funnels on unlinkable telemetry.
- A funnel step with no event is a measurement gap — fixing measurement may be the highest-value "funnel" work.
- Every prescribed fix names how success will be measured; "we'll see" is not a plan.
