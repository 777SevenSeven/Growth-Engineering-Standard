# Event Naming & Property Conventions

> Consistent names are what make cross-product comparison and long-term analysis possible.

**Status:** Core Standard (Layer 1)
**Depends on:** `event-taxonomy.md`

---

## 1. Event names

- **`snake_case`**, English, ≤40 chars after platform sanitization.
- **Past tense for completed occurrences:** `extension_installed`, `value_delivered`, `rating_submitted`. Present tense only for state-like events if the platform demands it.
- **Noun-phrase, product-level meaning** — name what happened to the product/user, not what the UI did.

### Forbidden patterns

| Anti-pattern | Why | Fix |
|---|---|---|
| `click`, `action`, `event_1` | Meaningless, unjoinable | Name the outcome: `review_prompt_clicked` |
| `button_save_clicked_v2` | UI mechanics + version in name | `settings_saved` |
| Same action, different names per surface | Fragments funnels | One event; surface goes in a property if needed |
| `install` vs `installed` mixed | Breaks aggregation | Pick past tense, enforce in review |
| Dynamic names (`feature_${x}_used`) | Explodes cardinality, breaks reporting | Fixed enum or property |

## 2. Property names

- `snake_case`, short, consistent across events where meaning overlaps.
- **Standard envelope** (every event should carry what applies):
  - `v` — product version
  - `b` — browser/platform (`chrome`, `firefox`, `edge`)
  - `l` — UI locale
- **Domain params use readable names in the spec** (`milestone_count`), which adapters may shorten for transport (`n`) — the YAML spec is canonical, wire format is adapter detail.
- Type discipline: numbers stay numbers (never stringified counts), bounded enums over free text, strings capped (≤24–50 chars).

## 3. Cardinality budget

- Property values must be enumerable or bounded. **Never** send URLs, hostnames, page content, free-text user input, or high-cardinality identifiers as event params — see `privacy-and-data-minimization.md`.
- If a dimension has >~50 plausible values, it belongs in a property with a capped enum or nowhere.

## 4. Versioning

- Add `schema_version` to the event spec; bump when event names/params change incompatibly.
- Renaming an event = new event name + deprecation note in the spec; never silently rename (breaks historical comparison).
- Keep a `deprecated` status in the spec for events no longer emitted but still in historical data.
