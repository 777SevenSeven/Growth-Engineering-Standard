---
name: experimentation
description: Design, register, and evaluate product/growth experiments — hypothesis contract, primary + guardrail metrics, feasibility under the product's identity strategy, and recorded ship/iterate/revert decisions. Use when asked "should we test X", "run an experiment", "did the change work", or before exposing any metric-affecting change. Requires verified metrics — run /telemetry-audit and /product-analytics first if measurement state is unknown.
---

# Experimentation

## Mission

Turn "let's try X and see" into **pre-registered, decidable experiments**. No exposure without a complete contract (`templates/growth-experiment.md`).

## Required reading

1. `standards/experimentation.md` — the contract and rules
2. `standards/product-metrics.md` + `templates/metric-dictionary.yaml` — metric sources and verification states
3. `standards/analytics-quality.md` — what "verified" requires
4. `standards/funnel-and-cohort-analysis.md` — feasibility under identity constraints
5. Sibling: Release-Safety-Standard `/experimentation` + `/feature-management` for exposure mechanics

## Procedure

### 1. Frame
- State the problem with evidence (metric movement, review themes, funnel leak). No evidence → it's a guess; label it `[hypothesis]` and decide if measurement justifies testing.
- Pick the experiment type by feasibility (`experimentation.md` §3). With anonymous aggregate telemetry, per-user A/B is OFF the table — choose before/after, store-level, or listing-variant designs.

### 2. Register (before exposure)
Fill `templates/growth-experiment.md` completely: hypothesis, ONE primary metric, guardrails, audience, period, success + stop criteria, decision rule. Date it. This document is the contract — changes after exposure require a new registration noting the amendment.

### 3. Exposure safety
- Product-behavior changes follow Release-Safety `/feature-management` (flags, rollback path pre-linked to stop criteria).
- Store listing changes follow `/release-governance` — human approval gate unchanged.
- Ensure metrics needed are at least `transport_verified`; `analytics_verified` preferred for primary metrics.

### 4. Monitor
- Check guardrails on schedule — a guardrail breach triggers the pre-defined stop, not a debate.
- Watch for confounders: concurrent releases, store reporting lag, seasonality.

### 5. Conclude
- Compute primary metric delta with window and baseline stated.
- Apply the pre-registered decision rule — do not move goalposts.
- Record decision + learnings in a dated report; feed results to `/product-analytics` dictionary (verification states may change) and `/store-reviews` if rating-related.

## Rules

- Never present an unregistered change as an experiment.
- Never compute per-user stats on unlinkable telemetry — use aggregate deltas and say so.
- Small samples: state minimum exposure; "inconclusive" is a valid, honest result.
- Every conclusion cites verification states of the metrics used.
