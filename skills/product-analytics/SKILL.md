---
name: product-analytics
description: Turn a product's events into trustworthy metrics — metric dictionary entries, funnel/cohort feasibility under the identity strategy, store-vs-product metric separation, and decision-ready reports. Use when asked "what metrics should we track", "how is the product doing", "build a metrics dashboard", or when Growth/Release decisions need evidence. Run /telemetry-audit first if instrumentation state is unknown.
---

# Product Analytics

## Mission

Convert verified events into **decision-grade metrics**. Analytics without verified instrumentation is astrology — this skill refuses to compute on `implemented`-only events without labeling them provisional.

## Required reading

1. `standards/measurement-principles.md` — maturity model, evidence rules
2. `standards/product-metrics.md` — metric contract + identity constraint
3. `standards/growth-metrics.md` — stage ladder + stage-gate rule
4. `standards/funnel-and-cohort-analysis.md` — when funnels are honestly possible
5. `standards/analytics-quality.md` — verification states
6. Product's `event-specification.yaml` + `metric-dictionary.yaml`

## Procedure

### 1. Establish measurement state
- If no `/telemetry-audit` report exists or is stale → run it first (or flag BLOCKED).
- List every metric's verification state. Only `analytics_verified` metrics support firm conclusions.

### 2. Metric design
For each candidate metric, write a dictionary entry (`templates/metric-dictionary.yaml`):
- Formula, numerator/denominator, window, source, identity requirement, limitations, verification state.
- **Reject metrics that need persistent identity** unless a privacy-reviewed persistent ID exists — mark them `blocked` with the blocker, don't compute proxies silently.

### 3. Feasibility check
- Apply `funnel-and-cohort-analysis.md` §1: can events link to a common entity? If not, produce **aggregate parallel measures**, never fake conversion rates.
- Apply `product-metrics.md` §4: never blend store installs with product events into one ratio.

### 4. Dashboard/report
- Follow `templates/dashboard-specification.md`: tiles = questions, verification badges always visible, "not measurable" shown honestly instead of omitted or faked.
- Separate store-side metrics from product-event metrics.

### 5. Decision output
End with: what the data supports concluding, what it does NOT support, and the single highest-leverage measurement gap (usually: identity strategy decision or an `analytics_verified` promotion).

## Rules

- Every number carries source + window + verification state.
- Per-batch anonymous IDs → no per-user metrics. Period. If asked for retention, explain the privacy trade-off and offer the architecture-change path instead of fabricating.
- Store metrics are authoritative for installs/ratings; GA4 is authoritative only for instrumented behaviors.
- Confidence labels on every claim: `[verified]` / `[estimate]` / `[hypothesis]`.
