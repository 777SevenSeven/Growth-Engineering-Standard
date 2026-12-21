# Value Delivery — Measuring What the Product Actually Delivers

> Product value must be measured across multiple dimensions. Total frequency alone cannot represent the diversity, recurrence or breadth of value delivered.

**Status:** Core Standard (Layer 1)
**Depends on:** `measurement-principles.md`, `event-taxonomy.md`, `privacy-and-data-minimization.md`

---

## 1. The problem with a single "value" metric

"Value delivered" is not one number. Two users can each trigger five value events and have completely different product experiences:

- User A: value in **5 different contexts** (5 sites)
- User B: value **5 times in the same context** (1 site)

Both are successful usage. They tell different stories about the product.

## 2. The three dimensions

| Dimension | Question | Definition |
|---|---|---|
| **Breadth** | How many distinct contexts received value? | Count of distinct value-bearing contexts (e.g., sites, workflows, pages) |
| **Depth** | How recurrent is value within a context? | Value deliveries per context — the same context yielding value repeatedly |
| **Frequency** | How much value was delivered overall? | Total successful value deliveries |

```
                Frequency (total)
               /        |        \
        Breadth       Depth     (context-free total)
   (distinct ctx)  (per-context recurrence)
```

**Depth and Frequency are not independent** — depth is a contextual decomposition of frequency. Breadth × average-depth ≈ frequency (exact relation depends on context distribution).

## 3. Value event contract

A `value`-category event MUST satisfy:

1. **Confirmed outcome, not attempt.** The event fires when the product's value promise is *verified delivered* — not when a feature was invoked, activated, or attempted. See §5.
2. **Context-aware where possible.** The event pipeline should preserve enough structure to compute breadth/depth **without sending context identifiers** — count locally, emit aggregates.
3. **Aggregatable.** High-frequency value must support local aggregation with milestone emission (DevTools Enabler: every 5 unblocks → one event with `n`).

## 4. Taxonomy

```yaml
value_delivery:
  dimensions:
    breadth:
      description: "Value delivered across distinct contexts"
      metric: "distinct_contexts_with_value"
    depth:
      description: "Repeated value delivery within a context"
      metric: "value_deliveries_per_context"
    frequency:
      description: "Total successful value deliveries"
      metric: "total_value_deliveries"

  principles:
    - "Value must represent a successful product outcome."
    - "Breadth and depth must not be conflated."
    - "Frequency must not be interpreted as user count."
    - "Context identifiers must follow data minimization."
```

## 5. Outcome vs. attempt — the critical distinction

Never conflate these states:

| State | Meaning | Value? |
|---|---|---|
| Feature activated | Protection injected/enabled on a page | No — mechanism, not outcome |
| Operation attempted | Script ran, injection issued | No — attempt |
| Operation succeeded | Injection completed without error | Partial — delivery mechanism worked |
| **Value confirmed** | User's blocked action was actually restored (context menu worked, F12 opened, copy succeeded) | **Yes — this is the VVE** |

DevTools Enabler example: `observer.js` detecting a restrictive page and auto-activating = activation. `inject.js` + `isolated.js` successfully restoring context menu/keyboard = delivery. The value event must fire on the **restoration confirmed**, not on detection.

## 6. Privacy-preserving dimension computation

Breadth and depth require knowing context identity — but context identifiers (hostnames) must NOT leave the device.

**Pattern:** compute dimensions **locally**, emit only aggregates:

- Local: `enabledSites` map already exists → breadth = `Object.keys(enabledSites).length` at flush time.
- Local: `blockStats[hostname].total` → depth = per-site counts; emit distribution buckets (e.g., `sites_with_1`, `sites_with_2_5`, `sites_with_5plus`) not the sites themselves.
- Wire: `value_delivered` carries `n` (frequency) + optional `b` (breadth count) + `d` (depth histogram bucket counts) — numbers only.

This yields M3-capable value analytics with zero hostname leakage — consistent with `privacy-and-data-minimization.md`.

## 7. Analytical segments (hypothesis, not labels)

Aggregate dimensions suggest behavioral segments — **analytical constructs, not permanent user labels**:

| Segment | Profile |
|---|---|
| Explorer | High breadth, low depth — value across many contexts, shallowly |
| Repeat user | Low breadth, high depth — value recurring in few contexts |
| Power user | High breadth + high frequency |
| Occasional | Low everything — punctual value |

Hypothesis worth testing (via `/experimentation`): breadth-heavy and depth-heavy users may value different product aspects — informing onboarding emphasis and feature prioritization. Segments are computed per flush window, never persisted as identity.

## 8. DevTools Enabler application

| Dimension | Current state | Path |
|---|---|---|
| Frequency | `value_delivered` events with `n` — transport-verified | done |
| Breadth | `enabledSites` count exists locally | emit `b` param at flush — spec update needed |
| Depth | `blockStats` per-host totals exist locally | emit bucketed `d` params — spec update needed |
| Outcome-vs-attempt | LOG_ACTIVITY fires on confirmed unblock message | verify trigger point matches §5 before claiming VVE |

Spec update: `examples/devtools-enabler/event-specification.yaml` — add `b`/`d` optional params to `value_delivered` with privacy flags.
