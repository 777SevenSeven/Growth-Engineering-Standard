---
name: market-research
description: Ingests and analyzes first-party product data (store analytics CSVs, install/uninstall by country, ratings) to identify where real demand exists. Use when the user provides analytics exports, asks which markets/countries show demand, or wants a Market Opportunity Score ranking. Data-first — real user data always outranks assumptions.
---

# Market Research

## Mission

Turn first-party analytics into market prioritization. Answer: *where is demand already proven, and where is the best opportunity?*

## Core principle — data hierarchy

When sources conflict, trust in this order:

1. **Real product usage data** (installs, WAU, retention by country)
2. **Real language/locale data** when available
3. **Keyword/search demand data** per country
4. **Store-level usage statistics**
5. **Market estimates** (lowest trust)

Install country ≠ preferred language. Never assume.

## Workflow

### 1. Ingest

Accept CSV/exports from Chrome Web Store, Edge Add-ons, Firefox AMO, GitHub. Normalize into a common shape: `country, language, metric, period, value`. Preserve raw files; document source + date.

### 2. Analyze

- Demand concentration: which countries/languages drive installs, WAU, retention
- Anomalies: countries with high installs but low ratings (unmet expectations?), or high impressions but low conversion
- Trend: is a market growing or decaying across periods?

### 3. Score — Market Opportunity Score

Per candidate market, score 0–100 (weights are experimental, calibrate over time):

| Criterion | Weight |
|---|---|
| Observed demand in own data | 30% |
| Relevant search volume | 20% |
| Growth potential | 20% |
| Competition (inverse) | 15% |
| Localization feasibility | 10% |
| Product compatibility | 5% |

Label every input `[verified]`/`[estimate]`/`[hypothesis]`.

### 4. Output

Ranked market table → feed `/internationalization` (which languages) and `/multilingual-seo` (which queries to mine). Save as a dated report for the feedback loop.

## Prohibited

Recommending markets without data · treating install country as language preference · fabricating volumes · auto-localizing without approval.
