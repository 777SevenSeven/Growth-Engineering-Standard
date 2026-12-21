# Agent rules — Growth Engineering Standard

## Checklist chain (mandatory handoff)

Work in this repo follows `CHECKLIST.md` at the repo root — run it top to bottom. **This repo is the entry point** of the chain:

`Growth → Browser-Extension-Engineering → Browser-Extension-QA → Release-Safety → README-Engineering → (loop to Growth)`

When this checklist completes, continue to the next repo's checklist — do not stop at this repo's boundary if the user's goal spans the product lifecycle. Each repo's checklist prescribes its own verification standards.

## Skill routing

1. Niche unknown → `/niche-detection` first; it selects the `verticals/<niche>/` pack that supplies domain context to all other skills.
2. Then route by task:

- Analytics CSVs / "which markets?" → `/market-research`
- "Which languages should I support?" / expansion planning → `/internationalization`
- Localized keywords / "how do users in X search?" → `/multilingual-seo`
- Store listing copy/fields → `/store-optimization`
- Store listing images/screenshots/mosaics → `/store-creative-optimization`
- Filling dashboards via Playwright MCP → `/distribution-automation`
- Keyword/competition/topics/marketplace intelligence → `/discoverability-review`
- "Get more stars/ratings/reviews" → `/store-reviews`
- "Is our analytics/telemetry working?" / audit instrumentation / verify events → `/telemetry-audit`
- "What metrics should we track?" / "how is the product doing?" / dashboards → `/product-analytics` (requires `/telemetry-audit` evidence first)
- "Where is growth leaking?" / growth review → `/growth-analysis`
- "Why do users drop at X?" / conversion problems → `/funnel-optimization`
- "Should we test X?" / "did the change work?" → `/experimentation` (pre-registered contract required)

## Measurement standards

`standards/` holds the vendor-neutral Telemetry & Growth Engineering rules (measurement-principles, telemetry-architecture, event-taxonomy, event-naming, privacy-and-data-minimization, analytics-quality). `/telemetry-audit` enforces them; every product's events live in an `event-specification.yaml` (template in `templates/`).

## Binding rules

- Data hierarchy: real usage data > locale data > keyword demand > store stats > estimates
- Every recommendation carries evidence + confidence label
- Nothing publishes without explicit human approval
- Store dashboards may be filled with **drafts** at any time, but submitting/uploading/publishing a version is gated by Release-Safety-Standard `/release-governance` — no skill publishes on its own initiative
- No prompt injection, no fake engagement, no policy-violating terms
- Keep dated reports — the feedback loop depends on history
