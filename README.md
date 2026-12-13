# Growth Engineering Standard

A modular system of Agent Skills that turns product analytics + market intelligence into **international distribution** — deciding where to grow, what to say, and executing listing changes with human approval.

Not a translation tool. A growth operating system for software products (extensions, repos, libraries, apps).

## The pipeline

```
                 ┌─────────────────────┐
   CSVs, store   │   market-research   │  Where is demand proven?
   analytics ───►│  (first-party data) │
                 └─────────┬───────────┘
                           ▼
                 ┌─────────────────────┐
                 │ internationalization│  Which markets/languages,
                 │   (orchestrator)    │  in what order, at what scope?
                 └─────────┬───────────┘
              ┌────────────┼────────────────┐
              ▼            ▼                ▼
   ┌──────────────────┐ ┌──────────────┐ ┌────────────────────────┐
   │ multilingual-seo │ │ store-optim. │ │ store-creative-optim.  │
   │ local keywords   │ │ field copy   │ │ localized visual assets│
   └────────┬─────────┘ └──────┬───────┘ └───────────┬────────────┘
            └──────────────────┼─────────────────────┘
                               ▼
                 ┌──────────────────────────┐
                 │ discoverability-review   │  market/keyword intel
                 └───────────┬──────────────┘
                 ┌──────────────────────────┐
                 │ distribution-automation  │  Playwright MCP fills
                 │ draft → validate → HUMAN │  fields; never auto-publishes
                 │ APPROVAL → publish       │
                 └───────────┬──────────────┘
                             ▼
                 measure results ──► back to market-research
                 (the feedback loop is the product)
```

## Architecture — core engine + vertical packs

```
core skills (skills/)          vertical packs (verticals/)        execution
─────────────────────          ─────────────────────────          ──────────
niche-detection ──routes──► browser-extensions (first pack)
market-research                mobile-apps      (future)
internationalization           developer-tools  (future)
multilingual-seo               web-applications (future)
store-optimization                   │
                                     ▼ supplies niche context
                          discoverability-review · distribution-automation
templates/ — report formats (market, localization, seo)
```

**Vertical packs are plug-and-play**: each `verticals/<niche>/` folder contains a `SKILL.md` plus domain knowledge (platforms, technical ecosystem, audience segments, competitor patterns, localization strategy, discovery sources). Adding a niche = adding a folder — no core changes.

**Niche detection**: `skills/niche-detection` inspects `manifest.json`, `package.json`, store presence, README and topics to classify the project and select the right pack. Technical architecture ≠ market segment — a Manifest V3 devtools extension is vertical `browser-extensions`, sub-niche `developer-tools`.

## Skills

| Skill | Role |
|---|---|
| `/niche-detection` | Classify project → select vertical pack |
| `/market-research` | First-party analytics → Market Opportunity Score per country/language |
| `/internationalization` | Orchestrator: market×language matrix, sequencing, localization scope |
| `/multilingual-seo` | Local-language intent mining → per-market keyword portfolios |
| `/store-optimization` | Field-by-field listing copy for Chrome/Edge/Firefox, localized |
| `/store-creative-optimization` | Conversion-oriented visual assets: copy-first specs, localized mosaics, dimension/format validation |
| `/distribution-automation` | Playwright MCP form-filling with mandatory human approval gate |
| `/discoverability-review` | Evidence-based market intelligence: keywords, competition, topics, marketplaces, AI discoverability |

## Non-negotiable rules

1. **Data hierarchy**: real usage data > language/locale data > keyword demand > store stats > estimates. Install country ≠ preferred language.
2. **Evidence before positioning**: no keyword/market recommendation without observable evidence; label everything `[verified]`/`[estimate]`/`[hypothesis]`.
3. **Humans publish**: automation prepares and validates; explicit approval required before anything ships.
4. **No manipulation**: no prompt injection, no fake installs/ratings, no keyword stuffing — platform policies and trust are respected.
5. **Feedback loop**: every published change is measured; failures are recorded as data.

## Relationship to sibling standards

- This repo decides **where to grow** (markets, keywords, listings, creatives).
- [Browser-Extension-Engineering-Standard](https://github.com/777SevenSeven/Browser-Extension-Engineering-Standard) decides **how well the product is built** (versioning, code-level i18n, accessibility, security, compatibility, testing, product analytics) — its `/i18n` skill implements the languages this repo's `/internationalization` selects.
- [Browser-Extension-QA](https://github.com/777SevenSeven/Browser-Extension-QA) proves **the product actually works** (functional, UI, storage, analytics, accessibility, cross-browser, regression) with reproducible evidence — its reports feed release and portfolio claims.
- [Release-Safety-Standard](https://github.com/777SevenSeven/Release-Safety-Standard) governs **how changes ship safely** (git workflow, feature flags, release management, rollback, recovery) and consumes this repo's market data for release/experiment decisions.
- [README-Engineering-Standard](https://github.com/777SevenSeven/README-Engineering-Standard) decides how the product is **presented** (READMEs, docs). This repo reuses its discoverability intelligence layer (`/discoverability-review` + references, `research/discoverability-sources.md`) and extends it downstream into execution.

## Status

v0.1 — architecture + skills scaffolded. First real run: DevToolsEnabler (Chrome/Edge/Firefox analytics CSVs already available).
