# Keyword Intelligence & Competitive SEO — Reference

Load for the competitive-analysis phase of `/discoverability-review`. This module turns keyword research into market intelligence — not just a list of terms.

## 1. Keyword discovery

Identify: primary, secondary, long-tail, technical, **problem-oriented** ("F12 not working", "inspect element blocked") and alternative keywords.

Research via: search engines, GitHub, marketplaces, extension directories/aggregators, autocomplete suggestions, trends, available volume estimates.

> **Distinguish category labels from actual user queries.** "Developer Tools" is a store *category* with ~28k extensions — it is not necessarily the query users type. Category ≠ keyword.

Never fabricate search volume or claim frequency without evidence.

## 2. Competitive keyword analysis

For each candidate keyword investigate:

- Number of competing repos/extensions/products ranking for it
- Top competitors and their positions
- Their stars/forks/subscribers/installations/ratings where public
- How competitors use the term in titles, descriptions, READMEs, Topics, store metadata
- Whether competitors actually solve the **same problem**
- Whether the market is saturated or has underserved intents

## 3. Hybrid keyword portfolio — three layers

Do NOT optimize around a single keyword or exclusively chase high-volume terms. Build a portfolio capturing both broad-market and qualified-niche discovery:

| Layer | Goal | Criteria |
|---|---|---|
| **1. Primary keyword** | Market reach — establish category/positioning | High demand + high relevance; accept high competition when reach justifies it |
| **2. Golden keywords** | Qualified acquisition — underserved, high-intent queries | Low competition + strong demand + problem/feature-specific; NEVER "golden" just for few competitors — demand evidence required |
| **3. Supporting keywords** | Semantic coverage — tech, features, synonyms, use cases | Contextual relevance; no stuffing |

### Decision matrix

| Demand | Competition | Verdict |
|---|---|---|
| High | Low | **Gold** |
| High | High | Primary (if relevant) |
| Low | Low | Experimental |
| Low | High | Discard |

Relevance and intent are **mandatory filters** — an irrelevant keyword never becomes an opportunity just for having low competition.

### Evidence caveat

GitHub repo counts are **not search volume**. Calling a keyword "golden" requires demand evidence: SEO tool data, trend data, autocomplete, store-side signals. When unavailable, label demand as `[estimate]`.

### Platform distribution

Recommend where each keyword appears — repo name/description, Topics, README title/opening/sections, Chrome listing, Edge search terms, Firefox metadata, directories. **Do not force every keyword into every platform** — each surface has its own search behavior.

### Portfolio output

The report must identify: one primary keyword (when evidence supports it) · a small group of golden keywords · supporting keywords · keywords to avoid with reasons · which keyword deserves highest priority and why.

## 4. Opportunity assessment — four dimensions

| Dimension | Question |
|---|---|
| **Demand** | How many people appear to search this? Volume, trends, indirect signals |
| **Competition** | How many extensions/repos compete? How strong are they? |
| **Relevance** | How closely does the keyword describe the actual solution? |
| **Intent** | Would someone searching it benefit from this project? |
| **Discoverability potential** | Realistic chances to appear in relevant searches |

Produce a comparative ranking: recommended / secondary / experimental / unsuitable — with justification for each.

## 5. Marketplace intelligence

For extensions (`manifest.json` present): official stores (Chrome, Edge, Firefox) **plus specialized directories/aggregators** (e.g. extension analytics/listing sites). Aggregators reveal which keywords they associate with your product and whether those terms surface in external search — treat them as both discovery channel and competitive data source.

## 6. Cross-platform keyword transfer

Evaluate each keyword independently per platform — do NOT assume transfer:

| Platform | What to check |
|---|---|
| Chrome Web Store | Ranking, competition, installs, listing terms |
| Edge Add-ons | Search terms field (7), competitors, position |
| Firefox Add-ons | Categories, tags, similar extensions |
| Google Search | External pages mentioning the product, related queries |
| GitHub | `in:name`, `in:description`, `in:topics`, `in:readme` results |
| Extension directories | Categories, tags, descriptions, backlinks |

## 7. Evidence and limitations

- Cite sources; record collection dates.
- Separate observed data / estimates / hypotheses.
- GitHub stars ≠ actual users; store installs ≠ GitHub stars.
- Not every extension in a broad category is a direct competitor — filter by actual problem solved.
- No keyword stuffing, no irrelevant popular terms, respect each platform's policies.
- Recommendations based on evidence, not popularity alone.

## 8. Example pattern — problem-oriented keywords

Broad category terms attract category browsers; **problem queries** attract users with the exact pain:

| Keyword type | Example | Intent |
|---|---|---|
| Category | `developer tools` | Browsing a huge category |
| Capability | `enable developer tools` | Wants the feature restored |
| Task | `inspect element` | Doing a specific job |
| Problem | `f12 not working`, `inspect element blocked` | Has the exact pain the product solves |

Problem-oriented keywords typically have less competition and higher intent-match — evaluate them explicitly.
