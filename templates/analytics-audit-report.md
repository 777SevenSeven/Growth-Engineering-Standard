# Telemetry Audit Report — <Product> — <YYYY-MM-DD>

**Auditor:** <agent/human> · **Standard:** Growth-Engineering-Standard `standards/` (measurement layer)
**Maturity:** M<n> — <one-line justification>

## Scorecard

| Dimension | Verdict | Evidence |
|---|---|---|
| Completeness | PASS/FAIL/NEEDS REVIEW | <expected vs observed events> |
| Accuracy | | <spot-check results> |
| Consistency | | <spec-vs-code drift> |
| Timeliness | | <ingest delay observed> |
| Integrity | | <dup/spoof checks> |
| **Privacy gate (P0)** | **PASS/FAIL** | <payload audit + disclosure parity> |

## Per-event verification

| Event | Category | Implemented | Transport verified | Analytics verified | Evidence |
|---|---|---|---|---|---|
| `extension_installed` | lifecycle | ✅ | ✅ 204 @ <date> | ⬜ pending GA4 report | <link/note> |

## Identity strategy

<e.g. per_batch_random — unlinkable; consequence: no funnel/retention analysis possible>

## Findings (prioritized)

1. **[P0/P1/P2]** <finding> — <evidence> — <recommended action>

## Not verified

- <explicit list — e.g. "GA4 standard reports (24–48h delay)", "platform X">

## Sign-off

<verification states claimed here must each have linked evidence>
