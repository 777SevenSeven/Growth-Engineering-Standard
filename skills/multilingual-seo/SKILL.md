---
name: multilingual-seo
description: Localized keyword and search-intent research for international markets — mines how users in each target language actually describe problems and solutions, produces per-market keyword portfolios. Use after /market-research identifies priority markets, or when asked to localize SEO/discoverability. Never translates keywords literally without evidence.
---

# Multilingual SEO

## Mission

For each priority market, discover the keywords and phrasings locals actually use — not translations of English terms.

## Workflow

### 1. Define markets

Input from `/market-research` (or user-provided): country + language + why prioritized. If absent, run `/market-research` first or ask.

### 2. Intent mining per market

For each market, run the intent taxonomy (problem / solution / feature / category / alternative) **in the local language**:

- Google/Bing autocomplete with `hl`/`gl` parameters for the target locale
- Local forums, Reddit equivalents, Q&A sites in that language
- Local store listings and categories
- GitHub: do developers in that market discuss the problem in English or locally?

Record the locale parameters used — autocomplete differs by `hl`/`gl`.

### 3. Validate against competition

For surviving phrases, check local competition: store listings in that locale, local GitHub repos, local directories. A phrase with demand but no reachable product is an opportunity; with saturated local competition, deprioritize.

### 4. Output — localized keyword portfolio

Per market: primary / golden / supporting keywords **in the local language**, each with evidence label and recommended placement (store listing fields, GitHub topics are language-agnostic, README localization scope).

## Rules

- Literal translation is a hypothesis, not a keyword — verify real usage
- English may still dominate developer searches even in non-English markets — measure, don't assume
- Never fabricate local search volumes
- Flag phrases needing native-speaker review before publishing

## References

- `../discoverability-review/references/search-intent-mining.md` — intent taxonomy and mining method
- `../discoverability-review/references/international-market-intelligence.md` — market selection and evidence rules
- `../discoverability-review/references/keyword-intelligence.md` — portfolio layers and decision matrix
