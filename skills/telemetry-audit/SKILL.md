---
name: telemetry-audit
description: Audit a product's telemetry instrumentation against the Measurement standards — spec-vs-code coverage, privacy minimization, transport verification, and analytics-level verification. Produces a scored audit report with per-event verification states. Use when asked "is our analytics working", "audit telemetry", "check event instrumentation", or before any release that touches tracking code.
---

# Telemetry Audit

## Mission

Determine whether a product's measurement is **implemented, transported, and analytics-verified** — and whether it collects only what privacy rules allow. Output drives M-level maturity assessment (see `standards/measurement-principles.md` §4).

## Required reading (in order)

1. `standards/measurement-principles.md` — philosophy + maturity model
2. `standards/telemetry-architecture.md` — pipeline, queue, identity
3. `standards/event-taxonomy.md` + `standards/event-naming.md` — vocabulary
4. `standards/privacy-and-data-minimization.md` — the P0 gate
5. `standards/analytics-quality.md` — the three verification states

## Inputs

- Product repo path (locate telemetry code: search `collect`, `mp/collect`, `track`, `analytics`, `telemetry`)
- Event spec (`event-specification.yaml`) — if absent, the audit starts by **creating it** from observed code (status `implemented`, evidence pending)
- Analytics platform access (for the third gate — if unavailable, report stops at transport-verified and says so)

## Procedure

### 1. Discover
- Locate all telemetry code paths: queue, validation/whitelist, transport, identity.
- Extract every event name + property actually emitted (grep for track/send calls, message actions, fetch endpoints).
- Locate store privacy disclosures (listing copy, privacy policy) for parity check.

### 2. Spec reconciliation
- Build/refresh `event-specification.yaml`: every emitted event documented with category, trigger, properties, privacy flags, status.
- Flag: emitted-but-undocumented events, documented-but-never-emitted events, name/param drift vs. spec.

### 3. Privacy gate (P0 — any FAIL blocks the rest)
Check against `privacy-and-data-minimization.md` §5 checklist:
- Payload construction audited for URLs/hostnames/content/free-text — trace data flow, don't trust comments.
- Identity strategy evaluated per §2 of that standard (persistent ID? fingerprintable combos?).
- Secrets: embedded credentials must be spam-only.
- Disclosure parity: store listings must match actual payloads.

### 4. Architecture review
Against `telemetry-architecture.md`: bounded queue? silent failures? flush triggers? offline behavior? frequency guards on high-volume events?

### 5. Verification states
For each event, assign exactly one state with evidence:
- `implemented` — code path confirmed
- `transport_verified` — real payload sent through the real code path, 2xx confirmed (show the request/response)
- `analytics_verified` — event visible with correct params in platform reports (screenshot/API evidence + date)

Transport test must exercise the product's own queue/validation path — hand-crafted curl bypassing product code only verifies the endpoint, not the product.

### 6. Maturity verdict
Assign M0–M4 per `measurement-principles.md` §4 with justification. State which level the product *needs* vs. where it is.

## Output

Report using `templates/analytics-audit-report.md` (create on first use): scorecard per dimension (completeness/accuracy/consistency/timeliness/integrity), per-event verification table, privacy gate result, prioritized findings (P0 privacy > P1 correctness > P2 coverage), and explicit list of what was NOT verified.

## Rules

- Honest statuses only: PASS / FAIL / BLOCKED / NEEDS REVIEW. Never claim analytics-verified without platform-side evidence.
- A 204 response is transport evidence only — never report it as "analytics working."
- If no spec exists, creating it is part of the audit — don't skip documentation because code exists.
- Anti-pattern findings (e.g., persistent IDs in an "anonymous" product, hostname leakage) are P0 regardless of everything else passing.
