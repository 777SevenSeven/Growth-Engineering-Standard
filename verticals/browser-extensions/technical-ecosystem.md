# Browser Extension Technical Ecosystem

## Manifest versions

| | V2 | V3 |
|---|---|---|
| Status | Deprecated (Chrome phased out) | Current standard |
| Background | Persistent page | Service worker (ephemeral) |
| Remote code | Allowed | **Prohibited** |
| Host permissions | Broad | Granular, per-site |

Implication for growth: V3 compliance is table stakes for Chrome/Edge; Firefox still accepts some V2 patterns — a cross-store product may need per-store builds.

## Capability surface that affects positioning

- `debugger` permission — enables DevTools-class tools; **scary permission** → listings must justify it
- `activeTab` — least-privilege pattern for on-demand access
- Content scripts / MAIN world injection — what the extension actually modifies
- `scripting`, `storage`, `alarms` — standard plumbing
- Off-screen documents — MV3 workaround for DOM-heavy features

## Audience-relevant technical facts

- Developers evaluate `manifest.json` and permissions on GitHub — technical transparency is a trust signal for this audience
- Privacy-conscious segments respond to "local-first, no data collection" — it's a keyword AND a conversion argument
- Performance claims ("~12 KB", "zero background overhead") are differentiators for MV3 where service workers still consume resources
