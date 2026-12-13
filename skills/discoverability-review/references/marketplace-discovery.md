# Marketplace Discovery — Reference

Load when the reviewed project is a browser extension, app, or store-distributed product. Each store is a **different discovery mechanism** — analyze separately, never assume keyword transfer.

## Chrome Web Store

- Ranking signals include ratings, usage statistics and listing metadata (developer.chrome.com/docs/webstore/discovery).
- Explicitly warns against irrelevant or artificially repeated keywords.
- No dedicated keyword field — discovery relies on name, description, category and engagement.
- Best practice: clear descriptive title, main functionality in the summary, keywords that represent real features.

## Microsoft Edge Add-ons

- Has a dedicated **search terms field**: up to **7 unique search terms**, separate from the public description (learn.microsoft.com/microsoft-edge/extensions/publish).
- This is the only major store with an explicit keyword input — a concrete lever most devs miss.
- Check store policies for current limits before recommending.

## Firefox Add-ons (AMO)

- Discovery via name, summary, description, categories and tags.
- Tags function similarly to GitHub Topics — few, accurate, no stuffing.

## Cross-platform comparison checklist

For each store listing vs the GitHub repo, compare:

| Surface | Store | GitHub |
|---|---|---|
| Name/title | | repo name |
| Short description | | About description |
| Full description | | README opening |
| Keywords/tags | store search terms/tags | Topics |
| Category | store category | repo topics/language |

Look for: terminology consistency (same words users actually search), gaps (terms in store missing on GitHub or vice versa), and positioning differences that are *intentional* vs accidental.

## What to record

- Store listing URL, version shown, user counts if public, rating
- Exact phrases used in name/summary/description
- Available keyword fields and their limits
- Competitor terms appearing repeatedly across top listings
