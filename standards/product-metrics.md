# Product Metrics — Catalog & Metric Contract

> Every metric is a contract: formula, denominator, window, source, limitations, owner. No metric without all six.

**Status:** Core Standard (Layer 1)
**Depends on:** `measurement-principles.md`, `event-taxonomy.md`, `analytics-quality.md`

---

## 1. Metric contract

Each metric in the dictionary (`templates/metric-dictionary.yaml`) must declare:

| Field | Meaning |
|---|---|
| `formula` | Exact computation (e.g., `value_events / installs`) |
| `numerator` / `denominator` | What counts, with event names or store source |
| `window` | Time window (e.g., 7d, 30d, per-version) |
| `source` | Which system produces the numbers (store dashboard, GA4, local storage) |
| `identity_requirement` | Does it need persistent IDs? If yes → privacy review |
| `limitations` | Known biases (sampling, unlinkable batches, store reporting lag) |
| `verification_state` | implemented / transport / analytics per `analytics-quality.md` |

## 2. Metric catalog by dimension

| Dimension | Metric | Question it answers | Identity needed? |
|---|---|---|---|
| Acquisition | New installs per store per period | How many arrived, from where? | No (store-side) |
| Acquisition | Install velocity trend | Is distribution growing? | No |
| Activation | Activation rate | Of installs, how many reached first value? | **Yes** — see limitation |
| Activation | Time-to-first-value | How fast do users get value? | Yes |
| Engagement | Feature adoption rate | Which features are used, by whom? | Yes for per-user; aggregate OK |
| Engagement | Sessions / opens per user | Habit strength | Yes |
| Retention | D7/D30 retention | Do they come back? | **Yes — impossible with per-batch IDs** |
| Satisfaction | Rating distribution + average | How do they evaluate us? | No (store-side + feedback events) |
| Reliability | Error/failure rate | How often does it break? | No |
| Value | Value delivery volume | How much value was delivered? | No (aggregate counts OK) |
| Value | Value per install | Efficiency of the product | Partial |

## 3. The identity constraint (read before computing)

With `per_batch_random` client IDs (DevTools Enabler pattern), **per-user metrics are mathematically impossible**: every flush batch looks like a new user. Consequences:

- ✅ Valid: event volumes, aggregate counts, rating distributions, version mix, locale mix, store installs.
- ❌ Invalid: activation rate, retention, sessions/user, funnels requiring user linkage — any ratio with "per user" semantics.

If a decision needs per-user metrics, that is a **privacy architecture change** — requires review per `privacy-and-data-minimization.md` §2 before implementation, not after.

## 4. Store metrics ≠ product metrics

| Source | Measures | Cadence | Caveat |
|---|---|---|---|
| CWS dashboard / AMO stats / Edge Partner Center | Installs, users, ratings, countries | Daily–weekly lag | Store definitions differ; "users" ≠ WAU |
| GA4 events | Product behaviors (as instrumented) | Near-real-time | Anonymous aggregates; no user counts |
| Local storage counters | Per-install state | N/A (user's device) | Never aggregated unless user exports |

Never divide a GA4 event count by a store install count and call it a "rate" — the units don't share a denominator. Document the seam in every report.

## 5. Reference: DevTools Enabler current metrics

| Metric | Formula | Source | State |
|---|---|---|---|
| Installs | store dashboards (3 stores) | CWS/AMO/Edge | available |
| Value delivered | `value_delivered` events × milestone | GA4 | transport-verified |
| Rating | store rating avg + `prev_version_rating` events | stores + GA4 | partial |
| Activation/Retention | — | — | **not measurable** with current identity strategy |
