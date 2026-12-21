# Experimentation — Hypothesis-Driven Product Decisions

> An experiment without a hypothesis and a pre-registered decision criterion is not an experiment — it's a vibe.

**Status:** Core Standard (Layer 1)
**Depends on:** `measurement-principles.md`, `product-metrics.md`, `analytics-quality.md`

---

## 1. The contract

Every experiment MUST declare, **before exposure**:

| Field | Requirement |
|---|---|
| `hypothesis` | "If we do X, metric Y will change by Z because..." — falsifiable |
| `problem_observed` | The evidence that motivated it (metric, review text, funnel leak) |
| `primary_metric` | ONE metric that decides success — from the metric dictionary |
| `guardrail_metrics` | Metrics that must NOT regress (e.g., rating average, crash rate) |
| `audience` | Who is exposed (all users? new installs? specific store?) |
| `period` | Start/end dates or exposure count |
| `success_criterion` | Numeric threshold + direction |
| `stop_criterion` | When to kill early (guardrail breach, harm signal) |
| `decision_rule` | What each outcome triggers (ship / iterate / revert) |

Template: `templates/growth-experiment.md`.

## 2. Binding rules

1. **Pre-registration**: the contract is written and dated BEFORE the change ships. Post-hoc "we meant to do that" is not allowed.
2. **One primary metric.** Multiple primary metrics = no primary metric.
3. **Guardrails are mandatory.** Every experiment lists what would make it a failure even if the primary metric wins.
4. **Sample honesty**: state expected exposure volume. An experiment on 40 installs cannot detect a 5% effect — say so or don't run it.
5. **Identity reality check**: with anonymous aggregate telemetry, experiments measure **aggregate deltas** (event volumes, store ratings, install rates), not per-user conversion. A/B per-user testing is impossible without persistent identity — design experiments accordingly (before/after with controls, store-level splits, or aggregated cohorts).
6. **Decision is recorded**: ship / iterate / revert + the evidence, in a dated report. Experiments that end without a recorded decision are waste.

## 3. Experiment types by feasibility

| Type | Requires | Feasible for DevTools Enabler? |
|---|---|---|
| Per-user A/B | Persistent ID + assignment | No (privacy architecture) |
| Before/after release comparison | Versioned events (`v` param) | Yes — version cohorts |
| Store-level comparison | Multiple stores/listings | Yes — CWS vs AMO vs Edge as quasi-markets |
| Listing/copy experiment | Store listing variants over time | Yes — measure install/rating deltas per period |
| Prompt/UX change | Aggregate event deltas | Partially — measure `value_delivered`/rating shifts, not per-user CTR |

## 4. Statistical honesty (Layer 2)

- Small numbers lie: require minimum exposure before reading results.
- Multiple comparisons inflate false positives — if you check 10 metrics, one will "win" by chance. Primary metric only.
- Regression to the mean: a metric that spiked will likely fall — don't ship based on one spike.
- Seasonality: store metrics have weekday/holiday patterns — compare same-weekday windows when possible.

## 5. Interaction with release safety

- Experiments that change product behavior follow Release-Safety-Standard `/feature-management` (flags where applicable).
- Kill criteria trigger `/release-management` rollback path — pre-link them.
- Experiment results feed `/store-reviews` (rating deltas) and `/discoverability-review` (keyword/listing experiments).
