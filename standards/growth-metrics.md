# Growth Metrics — Acquisition → Revenue Ladder

> Growth is measured stage by stage; a leak in one stage is diagnosed before optimizing the next.

**Status:** Core Standard (Layer 1)
**Depends on:** `product-metrics.md`, `measurement-principles.md`

---

## 1. The ladder

| Stage | Question | Typical measures |
|---|---|---|
| **Acquisition** | How do they find us? | Installs per store/country/locale, referral source, listing impressions→installs |
| **Activation** | Do they reach first value? | Install→first-VVE rate, time-to-value |
| **Engagement** | Do they keep using it? | Feature adoption, repeat VVEs, session frequency |
| **Retention** | Do they come back? | D1/D7/D30 return rate |
| **Referral** | Do they tell others? | Review count growth, Discord/community joins, word-of-mouth proxies |
| **Revenue** | Do they pay? | N/A for free extensions — skip unless monetized |

For a free browser extension, **Revenue is out of scope** — don't instrument ghost funnels.

## 2. Stage-gate rule

Before optimizing stage N, verify stage N−1 isn't the bottleneck:

- Low installs → fix acquisition (ASO, keywords, locales) — not onboarding.
- Good installs, low activation → fix onboarding/first-run experience.
- Good activation, low retention → fix product value, not marketing.

Misdiagnosis example: pushing review prompts (referral stage) while activation is broken wastes effort and can hurt ratings.

## 3. Growth metrics contract

Every growth metric inherits the `product-metrics.md` contract — formula, denominator, window, source, identity requirement, limitations, verification state.

Special requirements:

- **Comparisons need baselines**: every growth claim cites the prior period or a documented baseline.
- **Store deltas are the cleanest signal**: rating count/average per store per period is store-reported, hard to fake, and already feeds `/store-reviews`.
- **Experiment attribution**: any metric claimed as "growth" during an experiment window must name the experiment (`experimentation.md`).

## 4. DevTools Enabler application

| Stage | Current measure | State |
|---|---|---|
| Acquisition | Installs per store (CWS/AMO/Edge dashboards), country/locale splits | available |
| Activation | first protection enabled | **blocked by identity strategy** — aggregate proxy: `extension_installed` vs `value_delivered` volumes |
| Engagement | `value_delivered` volume trend | transport-verified |
| Retention | — | not measurable (per-batch IDs) |
| Referral | store rating count/avg, review prompt funnel | partial — prompt events not yet instrumented |
| Revenue | — | n/a |

**Honest growth read**: with unlinkable telemetry, the growth loop runs on **store-side metrics + aggregate event volumes**. That's sufficient for ASO and release decisions; it is not sufficient for cohort retention claims — don't make them.
