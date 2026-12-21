# Event Taxonomy — Classification of Product Events

> A shared vocabulary so every product in the ecosystem names and groups events the same way.

**Status:** Core Standard (Layer 1)
**Depends on:** `measurement-principles.md`

---

## 1. Categories

| Category | Meaning | Examples |
|---|---|---|
| `lifecycle` | Install, update, uninstall, startup | `extension_installed`, `extension_updated` |
| `acquisition` | How the user arrived (campaign, referral, source) | `referral_detected`, `campaign_landed` |
| `activation` | First meaningful use / onboarding completion | `onboarding_completed`, `extension_activated` |
| `engagement` | Feature usage | `feature_used`, `popup_opened` |
| `value` | The core value promise was delivered | `value_delivered`, `unblock_successful` |
| `retention` | Return visits / habit signals | `returning_session` |
| `conversion` | Monetization or goal completion | `subscription_started` |
| `feedback` | Explicit user evaluation | `prev_version_rating`, `rating_submitted` |
| `reliability` | Failures, errors, degraded paths | `operation_failed` |

**Not every product needs every category.** A free utility extension has no `conversion` events. Instrument only categories that feed a real decision (P1).

## 2. Classification rules

- Every event in an `event-specification.yaml` declares exactly one `category`.
- Lifecycle events are mandatory for any distributable product (install/update at minimum — they anchor cohort analysis).
- `value` events are the most important category: they define the VVE (Verified Value Event) that `/store-reviews`, `/experimentation` and product decisions hang on. At least one must exist before M1 is claimed.
- `feedback` events are the only category allowed to carry user-generated content-adjacent data (e.g., a 1–5 rating) — and only as bounded numeric values.

## 3. DevTools Enabler mapping (reference)

| Event | Category | Trigger |
|---|---|---|
| `extension_installed` | lifecycle | `runtime.onInstalled` reason=install |
| `extension_updated` | lifecycle | `runtime.onInstalled` reason=update |
| `value_delivered` | value | every 5th successful restoration (aggregated, `n` param) |
| `prev_version_rating` | feedback | star rating committed on what's-new page |

Gaps vs. taxonomy (documented, not yet instrumented): `activation` (first protection on first site), `engagement` (managed-sites actions), `onboarding_completed`. Each requires a decision-use justification before implementation — see `examples/devtools-enabler/event-specification.yaml` `status` fields.
