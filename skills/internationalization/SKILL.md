---
name: internationalization
description: Orchestrates the international growth pipeline — decides which markets and languages deserve investment, sequences localization work, and coordinates market-research, multilingual-seo, store-optimization, discoverability-review and distribution-automation. Use when asked "which languages should I support?", "should I localize?", or to plan international expansion. Presents recommendations; never auto-executes.
---

# Internationalization

## Mission

Answer the strategic question the other skills can't: **which markets and languages deserve investment, in what order, and why?**

## Pipeline position

```
market-research ──► internationalization ◄── discoverability-review
      │                    │
      ▼                    ▼
multilingual-seo ──► store-optimization ──► distribution-automation
                                                   │
                                          feedback loop ──► market-research
```

## Workflow

### 1. Gather inputs

- `/market-research` output (or raw analytics CSVs)
- `/discoverability-review` output (keyword/competition intelligence)
- Product constraints: which locales the code/UI actually supports, maintenance capacity for translations

### 2. Market × language matrix

For each candidate market produce: demand evidence · keyword opportunity · competition · localization cost · product compatibility → Market Opportunity Score (see `/market-research`).

### 3. Prioritize — sequencing, not translation

Recommend an ordered list: which market first, which second, which to skip. Consider: existing audience concentration, ease of localization, strategic value. A smaller underserved market can outrank a large saturated one.

### 4. Localization scope decision

Per prioritized market decide what gets localized: store listing fields (cheap, high-leverage) vs. README/docs (medium) vs. product UI (expensive, only when justified). Store listings almost always come first.

### 5. Coordinate execution

Hand off: market+language list → `/multilingual-seo` (keywords) → `/store-optimization` (copy decks) → `/distribution-automation` (entry + approval) → measure → loop back to `/market-research`.

### 6. Report

Market opportunity ranking · recommended sequence · scope per market · expected effort · how results will be measured.

## Rules

- Data hierarchy from `/market-research` is binding — real usage data beats assumptions
- Localization is reversible and cheap at listing level; expensive at UI level — weight accordingly
- Never recommend translating into a language with no demand evidence
- Every recommendation states its evidence and confidence
