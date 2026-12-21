# Dashboard Specification — <Product> — <YYYY-MM-DD>

**Principle:** a dashboard is an argument, not a data dump. Every tile must answer a question a decision-maker actually asks, with its verification state visible.

## 1. Structure

Group tiles by the growth ladder (`growth-metrics.md`), not by data source:

```
ACQUISITION          ACTIVATION/VALUE         SATISFACTION          QUALITY
─────────────────    ─────────────────────    ──────────────────    ─────────────
Installs/store       value_delivered vol      Rating avg/store      Event coverage
Install trend        Version mix              Rating distribution  Verification state
Country/locale mix   Locale mix               prev_version_rating   Privacy gate status
```

## 2. Tile contract

Every tile/metric card declares:

| Field | Content |
|---|---|
| Question | The decision it informs ("should we push locale X?") |
| Metric | Name matching `metric-dictionary.yaml` |
| Value + window | Number, period, comparison baseline |
| Source badge | `store` / `ga4` / `local` |
| Verification badge | `analytics_verified` / `transport_verified` / `implemented` — **always visible** |
| Limitation note | One-line caveat on hover/footnote |

Tiles without a decision question get deleted. Tiles at `implemented` state may be shown but must be visually marked provisional.

## 3. DevTools Enabler minimal dashboard (reference)

| Tile | Source | State |
|---|---|---|
| Installs per store (3 numbers + trend) | store dashboards | ✅ |
| `value_delivered` weekly volume + `n` sum | GA4 | transport-verified |
| Rating avg + count per store | store dashboards | ✅ |
| `prev_version_rating` distribution | GA4 | implemented |
| Version/locale mix of events | GA4 | transport-verified |
| ~~Activation rate / Retention~~ | — | **not shown — impossible with current identity; show "not measurable" note instead of fake numbers** |

## 4. Rules

- No "users" tile when identity is per-batch — it would be fabricated.
- Store metrics and product metrics in separate sections — never one blended "users" number.
- Every report carries a "known gaps" footer listing unverified/unmeasurable items.
- Refresh cadence: store metrics weekly (reporting lag), GA4 metrics daily, verification states re-checked each release.
