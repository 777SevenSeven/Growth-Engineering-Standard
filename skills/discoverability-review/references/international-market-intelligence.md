# International Market Intelligence

Keyword research restricted to English misses entire markets. Users search in their own language and phrasing — a literal translation rarely matches real local queries.

## 1. Geographic market discovery

Identify candidate markets by crossing three factors — never by population or browser share alone:

- Browser extension adoption in the country
- Size/relevance of the product's niche in that market
- Store ecosystem health in the local language/region

Candidate markets are hypotheses to investigate, not a definitive ranking.

## 2. Existing audience analysis

When publisher analytics exist (Chrome Web Store / Edge Add-ons dashboards), use them before guessing:

- Installs/uninstalls, impressions, users **by country and language**
- Conversion differences between regions
- Where the current audience already concentrates

This closes the loop: localize where users already are OR where demand evidence is strongest — not where the internet is biggest.

## 3. Distinguish four separate variables

| Variable | Example |
|---|---|
| User's country | Brazil |
| Browser locale | pt-BR |
| Search language | Portuguese |
| Store listing language | en-US (if not localized) |

They are not interchangeable — a Brazilian user may search in English; a US user may browse a German-localized listing.

## 4. Multilingual search intent mining

For each promising market, run `search-intent-mining.md` **in the local language**:

- Mine autocomplete, related searches, trends, local forums, local store listings
- Find local technical terminology, synonyms, alternative expressions
- Distinguish literal translations from expressions locals actually use
- Also research English-language queries where relevant (dev communities often search in English regardless of country)

## 5. Local competitive intelligence

Per market: local competitors, localized names/descriptions/tags, public install figures and ratings, underserved local intents.

## 6. Opportunity scoring (experimental weights)

| Criterion | Weight |
|---|---|
| Extension demand in niche | 20% |
| Keyword demand | 25% |
| Local competition (inverse) | 15% |
| Product compatibility | 20% |
| Existing geographic audience | 10% |
| Localization cost (inverse) | 10% |

The largest market is not automatically the best first market — a smaller market with no equivalent extension can outrank it.

## 7. Output

- Primary international markets + recommended languages
- Localized primary / golden / supporting keywords
- Local competitor benchmarks
- Localization recommendations per marketplace and GitHub

## 8. Evidence rules

- Browser usage ≠ extension demand; population ≠ addressable market
- Never fabricate local search volumes — label translations, estimates, hypotheses
- Recommend native-speaker review for important marketplace listings
- Core principle: find where the product has the greatest opportunity to be **found**, not where the most internet users live
