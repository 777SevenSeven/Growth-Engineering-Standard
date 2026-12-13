# Search Intent Mining

Users rarely search by the technical name of a feature — they describe their pain. Mine the language people actually use before evaluating keywords.

## 1. Intent taxonomy

Classify every discovered phrase:

| Type | Question it answers | Example (DevToolsEnabler) |
|---|---|---|
| **Problem** | "What is going wrong?" | `can't inspect element on this website`, `F12 does nothing` |
| **Solution** | "How do I fix it?" | `how to unblock Chrome developer tools`, `enable inspect element` |
| **Feature** | "Which capability do they want?" | `restore context menu`, `disable anti-debugger` |
| **Category** | "Where do they browse?" | `developer tools extension`, `browser extension` |
| **Alternative** | "What else do they know?" | `disable-devtool alternative`, competitor names |

Problem and solution phrases are usually the highest-intent, lowest-competition layer — never skip them.

## 2. Sources to mine

| Source | What to extract |
|---|---|
| Google (related searches, autocomplete, PAA) | Real query phrasing, question formats, regional variants |
| Bing | Language variations, different result composition |
| GitHub issues/READMEs/repos | How developers describe the same problem technically |
| Chrome Web Store / Edge / Firefox | Competitor feature language, category terms |
| Reddit, forums, Q&A sites | Raw user phrasing — closest to real intent |
| Extension directories/aggregators | Category labels and associated terms |

## 3. Method

1. Start from the problem the product solves — write 5–10 phrases a frustrated user would type (in multiple languages if the audience is multilingual).
2. Expand each via autocomplete/related searches on each source.
3. Check which phrases return relevant products/repos vs. noise.
4. Feed surviving phrases into the four-dimension assessment (demand · competition · relevance · intent) and the primary/golden/supporting portfolio.

## 4. Evidence rules

- Result counts ≠ search volume. SERP presence, autocomplete existence and forum frequency are **demand signals**, not volumes — label `[estimate]` unless real volume data exists.
- A phrase with zero competition but also zero evidence of anyone searching it is not golden — it is noise.
- Preserve the user's own words — do not normalize away the phrasing that makes the query distinctive.
