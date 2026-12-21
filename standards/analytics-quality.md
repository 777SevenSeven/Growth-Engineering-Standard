# Analytics Quality — Verification & Trust Standards

> Unverified data is worse than no data: it produces confident wrong conclusions.

**Status:** Core Standard (Layer 1)
**Depends on:** `measurement-principles.md`, `telemetry-architecture.md`

---

## 1. Three verification states

Every event moves through three gates. Claiming a higher state without evidence is a reportable error.

| State | Meaning | Evidence required |
|---|---|---|
| **Implemented** | Instrumentation exists in code and matches the spec | Code review / spec-vs-code diff |
| **Transport verified** | Payload reaches the endpoint and is accepted (HTTP 2xx/204) | Captured request + response, or platform "debug" confirmation |
| **Analytics verified** | Event is processed and visible/correct in reports | Screenshot/API pull from the analytics UI showing the event with expected params |

> HTTP 204 ≠ data in reports. GA4 Measurement Protocol returns 204 for syntactically valid requests even when events are later dropped (wrong stream, validation rules, thresholds). Always complete the third gate before citing numbers.

## 2. Quality dimensions

| Dimension | Question | How to check |
|---|---|---|
| Completeness | Are expected events actually emitted? | Spec coverage audit; expected-vs-observed counts per period |
| Accuracy | Do events represent what happened? | Spot-check triggers against product behavior; verify aggregation math |
| Consistency | Names/params uniform over time and across surfaces? | Spec diff across versions; naming lint |
| Timeliness | Do events arrive within expected delay? | Compare event timestamp vs. ingest date in reports |
| Integrity | Duplicates, spoofing, tampering? | Volume anomaly checks; impossible-value detection (e.g., rating=7) |

## 3. Verification procedures

### Transport verification
- Send a marked test event (`debug` param or dedicated test name) through the real code path — not a hand-crafted curl that bypasses the queue/validation layers.
- Confirm 2xx; then confirm in platform "Realtime"/debug view if available.

### Analytics verification
- Within the platform's reporting delay (GA4: ~24–48h for standard reports, Realtime is immediate), confirm the event appears with correct params.
- For aggregated events (`value_delivered` with `n`), verify the sum reconstructs expected totals.

### Regression verification
- Any change to event names, params, transport, or identity strategy requires re-running all three gates before release.

## 4. Reporting rules

- Every metrics report states each metric's verification state.
- Numbers from transport-verified-but-not-analytics-verified events are labeled **provisional**.
- Known instrumentation gaps are listed, not hidden — a documented gap is data; a hidden one is a future wrong decision.

## 5. Anti-patterns

- Dashboard built on events never verified past transport
- "Users" metric computed from per-batch random IDs (each batch = fake user) — see `telemetry-architecture.md` §5
- Comparing store install counts to GA4 event counts as if same unit
- Silent param drift: code sends `n` but spec says `milestone_count` — adapter must be explicit about wire names
