# Growth Experiment — <title>

**Status:** draft | pre-registered | running | concluded
**Registered:** <YYYY-MM-DD> (must predate exposure)
**Owner:** <name/agent>

## Contract (required before exposure)

- **Hypothesis:** If <change>, then <metric> will <direction> by <magnitude> because <mechanism>.
- **Problem observed:** <metric/review/funnel evidence + link>
- **Primary metric:** <name from metric-dictionary.yaml> — <formula>
- **Guardrail metrics:** <list — what must not regress>
- **Audience:** <all installs | new installs | store X | locale Y>
- **Period:** <start> → <end> or <N exposures>
- **Success criterion:** <numeric threshold>
- **Stop criterion:** <guardrail breach / harm signal / date>
- **Decision rule:** success → <ship/iterate>; failure → <revert/iterate>; inconclusive → <extend/abandon>

## Design

- **Type:** per-user A/B | before/after | store-level | listing variant | aggregate delta
- **Identity feasibility:** <can events link per-user? if no, how are deltas measured honestly?>
- **Control/baseline:** <prior period / other store / unchanged surface>
- **Minimum exposure for signal:** <estimate + reasoning>

## Results (fill at conclusion)

- Primary metric: baseline <x> → treatment <y> (Δ <z>, window <w>)
- Guardrails: <each metric: pass/fail>
- Confounders observed: <seasonality, concurrent releases, store reporting lag>
- **Decision:** <ship | iterate | revert | inconclusive> — <evidence link>
- **Learnings:** <what this teaches for next cycle>
