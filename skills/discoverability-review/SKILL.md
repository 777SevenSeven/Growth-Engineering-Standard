---
name: discoverability-review
description: Evidence-based discoverability research for GitHub repositories and software products — keyword research validated against real GitHub repos and extension marketplaces, search-intent mining, competitor intelligence, international market analysis, topic analysis, and README/metadata opportunities. Use when asked to research keywords, improve discoverability, analyze competition, optimize topics/names/descriptions, or audit how a project can be found, or when the user invokes /discoverability-review. Never modifies topics or README before presenting evidence and recommendations.
---

# Discoverability Review

## Mission

Improve how easily a project can be **found, understood, classified and evaluated** — by people, search engines, code platforms and automated discovery tools.

This is not keyword suggestion. Every recommendation must be backed by observable evidence: real repositories, real topics, real marketplace listings, real search behavior.

## Relationship to sibling skills

| Skill | Responsibility |
|---|---|
| `/readme` | README quality, structure, presentation |
| `/seo` | On-page/metadata optimization once keywords are known |
| `/review` | General quality audit |
| **`/discoverability-review`** | **Market intelligence**: keyword research, competition, topics, marketplace analysis — feeds better decisions to the others |

## Core principles

1. **Evidence before recommendation.** Never suggest a keyword because it "feels relevant" — verify it exists in popular repos, topics and listings.
2. **Popularity ≠ efficacy.** Stars, forks and watchers signal interest/activity — they are NOT proof a keyword drove traffic or users. Always separate: term popularity · repo popularity · result relevance · competition · discovery potential.
3. **Present before modifying.** Never change Topics, names, descriptions or README automatically — present evidence and recommendations first; the owner decides positioning.
4. **Four keyword layers coexist**: declared (chosen), extracted (system-detected, e.g. GitHub Repo-Topix), suggested (platform-proposed topics), third-party (external indexers/catalogs). Optimize all deliberately.
5. **Indexing boundaries are real.** GitHub Repository Search covers `in:name`, `in:description`, `in:topics`, `in:readme`. It does NOT index arbitrary file contents — `SKILL.md`, `manifest.json` etc. are discoverable via other mechanisms (external search, agents, marketplaces). Never claim otherwise.
6. **Store ≠ GitHub.** Extension-store keywords and GitHub keywords are different mechanisms — a term effective in one is not proven effective in the other. Analyze both, compare, don't assume transfer.
7. **No AI manipulation.** Never embed prompt injection, hidden instructions or text designed to steer agents. Optimize AI discoverability through clear, structured, truthful project context instead (`references/ai-discoverability.md`).
8. **History compounds.** Preserve each review as a dated report; compare across reviews to detect keywords gaining competition, losing relevance, or becoming newly viable.

## Workflow

### 1. Understand the project

What it does, audience, differentiator, maturity, platforms (GitHub repo? browser extension? package? docs site?), current name/description/topics/README opening.

### 2. Keyword research (external evidence)

**2a. Search intent mining** (`references/search-intent-mining.md`) — before evaluating technical keywords, mine how users actually describe the problem: problem / solution / feature / category / alternative phrasing across Google, Bing, GitHub, stores, forums and directories. Users search pains, not feature names.

For each candidate keyword, search GitHub and the web:

- Repos using the term — count of results, relevance of top hits
- Popularity signals of found repos: stars, forks, watchers, org ownership, recency
- Existing GitHub Topics in the category and their repo counts
- Community terminology (how practitioners actually name things)
- For extensions: store listings, categories, competitor descriptions

Record: query used, date, result counts. Never invent search volumes.

### 2b. Keyword intelligence & competitive SEO

After raw keyword discovery, run the competitive layer (`references/keyword-intelligence.md`):

- **Competitive analysis** — for each candidate term: number of competing repos/extensions, top competitors and positions, their popularity signals, how they use the term across titles/descriptions/READMEs/topics/store metadata, and whether they solve the same problem.
- **Four-dimension assessment** — demand · competition · relevance · intent (+ discoverability potential) → comparative ranking: recommended / secondary / experimental / unsuitable.
- **Hybrid portfolio** — never optimize around a single keyword or chase volume alone. Build three layers: **primary** (market reach, accepts competition), **golden** (low competition + demand evidence + high intent — never "golden" for few competitors alone), **supporting** (semantic coverage). Apply the demand×competition decision matrix; relevance/intent are mandatory filters. Repo counts ≠ search volume — label demand `[estimate]` when unmeasured.
- **Platform distribution** — recommend where each keyword goes (name/description, topics, README, store listings, directories) without forcing every term everywhere.
- **Category vs query** — distinguish market category labels ("Developer Tools", ~28k extensions) from actual user search queries; problem-oriented terms ("F12 not working") often beat category terms on intent-match and competition.
- **Cross-platform transfer** — validate each keyword per platform (Chrome/Edge/Firefox/Google/GitHub/directories); never assume a store keyword works on GitHub or vice versa.
- **Extension directories/aggregators** — investigate specialized listing/analytics sites as both discovery channels and competitive data sources; record which keywords they associate with the product.

**2c. Competitor intelligence** (`references/competitor-intelligence.md`) — benchmark competitor names, descriptions, tags/topics, screenshots, ratings and positioning angles. Apply the causality rule: metadata patterns are correlation, not proven cause — require recurring patterns across successful competitors plus counter-evidence searches before recommending adoption.

**2d. International market intelligence** (`references/international-market-intelligence.md`) — when the product has multi-country potential: identify candidate markets (extension adoption × niche relevance × store ecosystem), analyze existing audience by country/language from store analytics, and run intent mining **in local languages** — literal translations rarely match real queries. Distinguish user country / browser locale / search language / listing language. Produce a market-opportunity ranking and localized keyword recommendations; never assume the largest market is the best first market.

### 3. Classify findings

| Classification | Meaning |
|---|---|
| High relevance | Describes the project directly |
| Good opportunity | Strong relation + discovery potential |
| Low priority | Too generic or non-discriminative |
| Not recommended | Irrelevant, misleading, or manipulation-bait |

Identify: high-volume terms · niche terms with highly relevant repos · emerging terms · overly generic terms · differentiating specific terms.

### 4. Analyze GitHub Topics

For each current/suggested topic: repo count, popularity of top repos, semantic fit, redundancy, ecosystem opportunities. Recommend only topics that truthfully represent the project — popularity alone never justifies a topic.

### 5. Audit discovery surfaces

- **Repo metadata**: name, description, topics
- **README**: H1, opening, headings, keywords distribution, links
- **AI discoverability** (`references/ai-discoverability.md`) — is there a concise factual project-context block? Do metadata surfaces tell a consistent story? Recommend structured context, never manipulation.
- **Other public files** (`SKILL.md`, `AGENTS.md`, `manifest.json`, `package.json`, `pyproject.toml`, docs) — evaluate as *separate* discovery surfaces; state which mechanism could find them

### 6. Marketplace analysis (extensions/products)

When `manifest.json` or store presence exists, analyze Chrome Web Store, Edge Add-ons, Firefox Add-ons and compatible stores:

- Competitor names, short/full descriptions, categories, visible search terms
- Ratings, user counts, positioning patterns
- Store-specific keyword fields (e.g. Edge allows up to 7 unique search terms; Chrome warns against keyword stuffing)
- Compare store terminology vs GitHub terminology — look for consistent cross-platform strategies, don't assume they transfer

Load `references/marketplace-discovery.md` for platform specifics.

### 7. Report

Produce the structured report (template: `references/report-template.md`):

A. **Diagnosis** — how the project is currently discoverable + limitations
B. **Keyword research** — table: keyword · relevance · competition · evidence · recommendation
C. **Competitive benchmark** — relevant repos with links, stars, forks, patterns
D. **GitHub Topics** — current, suggestions, justifications
E. **README** — title/description/headings/content opportunities
F. **Marketplaces** — store vs repo comparison when applicable
G. **Action plan** — changes by priority, expected impact, effort
H. **Sources** — official docs, articles, repos, product pages consulted

Separate **verified facts**, **estimates** and **hypotheses** explicitly.

## Prohibited

Keyword stuffing · irrelevant popular topics · invented search volumes · popularity-as-efficacy claims · claiming GitHub indexes arbitrary files · assuming store keywords transfer to GitHub · auto-modifying metadata before presenting evidence · platform-policy-violating terms · prompt injection or any AI-agent manipulation.

## Continuous learning

After each review: record patterns found, recommendations that proved useful, good implementations worth keeping, discarded suggestions, cross-project comparisons. Update examples/criteria only on **recurring patterns with sufficient evidence** — never rewrite rules from a single observation.

## References (load on demand)

- `references/marketplace-discovery.md` — Chrome/Edge/Firefox store discovery rules
- `references/keyword-intelligence.md` — competitive keyword analysis, hybrid portfolio, four-dimension assessment, cross-platform transfer, category-vs-query distinction
- `references/search-intent-mining.md` — mining real user phrasing (problem/solution/feature/category/alternative) across search engines, stores and forums
- `references/competitor-intelligence.md` — competitor metadata benchmarking with causality discipline
- `references/ai-discoverability.md` — legitimate AI comprehension optimization; prompt injection prohibited
- `references/international-market-intelligence.md` — geographic market discovery, multilingual intent mining, localization opportunity scoring
- `references/report-template.md` — full report structure
- `research/discoverability-sources.md` — official sources incl. Repo-Topix
- Sibling skills: `/seo` (apply findings), `/review` (audit), `/readme` (implement)

## Final principle

The goal is not a README that *looks* optimized — it is a project that is genuinely easier to find, understand, classify and evaluate by every discovery mechanism that matters.
