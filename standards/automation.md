# Standard — Telemetry Automation (spec ↔ code validation)

**Phase:** P3 · **Enforcement:** `/telemetry-audit`, CI, release gates
**Depends on:** `event-specification.yaml` contract (`templates/event-specification.yaml`)

## Purpose

The event spec is the source of truth — but truth decays. Events get
renamed, call sites get deleted, new events ship undocumented. This
standard defines the automated check that keeps spec and code in sync.

## The drift directions

| Direction | Failure mode | Consequence |
|---|---|---|
| spec → code | Documented as implemented, no firing call site | Dashboards show zeros; nobody notices until a decision needs the data |
| code → spec | Event fired but absent from spec | Undocumented data collection — privacy gate can't evaluate it; params unknown |

Both are silent. Neither throws. The validator exists because humans
cannot be expected to grep for this on every release.

## Tool: `tools/spec_code_check.py`

```bash
python tools/spec_code_check.py \
    --spec <project>/docs/event-specification.yaml \
    --source <project-repo>
```

- **spec → code**: every `events[]` entry whose `status` is not
  `planned`/`deprecated` must appear in code — either as an
  instrumentation call (`trackEvent('x')`, `telemetryTrack('x')`, …)
  or as a string literal (covers ternary/dispatch indirection).
- **code → spec**: every event name extracted from call shapes must
  exist in `events[]` or `planned_events[]`.
- `planned_events[]` are reported but never fail the check.
- Exit `0` clean · `1` drift · `2` usage error. `--json` for CI,
  `--warn-only` for advisory runs, `--pattern` for product-specific
  call shapes.

### What it does NOT check

Name coverage only. Payload shape, property types, transport correctness,
dedup/once-per semantics and privacy flags remain manual/`/telemetry-audit`
scope — a green run is necessary, not sufficient.

## Rules

1. **Spec first.** A new event is added to `event-specification.yaml`
   (with privacy block + status `planned`) *before* the call site ships.
2. **CI gate.** Products with a spec run the validator on every PR that
   touches instrumentation; drift fails the build unless `--warn-only`.
3. **Status honesty.** `implemented` requires a call site;
   `transport_verified` additionally requires observed delivery;
   `analytics_verified` requires the metric consumed by a decision.
   The validator checks the first hop only.
4. **Planned is not implemented.** `planned_events[]` documents intent
   and blockers; it must never appear in `events[]` prematurely.
5. **Removals are spec changes.** Deleting a call site without updating
   the spec (status → `deprecated` + date) is drift in the spec→code
   direction and fails the check.

## Maturity link

Reaching M3 (decision-grade measurement) requires this check in CI —
otherwise "the spec says we measure X" is an assumption, not a fact.
