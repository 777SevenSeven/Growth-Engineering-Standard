# Agent rules — Growth Engineering Standard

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

## Binding rules

- Data hierarchy: real usage data > locale data > keyword demand > store stats > estimates
- Every recommendation carries evidence + confidence label
- Nothing publishes without explicit human approval
- No prompt injection, no fake engagement, no policy-violating terms
- Keep dated reports — the feedback loop depends on history
