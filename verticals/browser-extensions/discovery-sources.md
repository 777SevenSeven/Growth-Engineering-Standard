# Browser Extension Discovery Sources

## First-party (your own data)

- Chrome Web Store developer dashboard — installs, impressions, users **by country/language**, search queries that led to your listing (when available)
- Edge Add-ons analytics — same dimensions
- Firefox AMO statistics — downloads by locale
- GitHub repo analytics — traffic sources, clone/downloads

## Store-internal discovery

- Store search (each engine ranks differently)
- Category browsing
- "Related"/"Similar extensions" rails — algorithmic association
- New & noteworthy / editorial placements (out of direct control, influenced by quality signals)

## External discovery

- **Extension directories/aggregators** — listing sites with category pages; submit where free, monitor where paid
- **GitHub** — `in:name`, `in:description`, `in:topics`, `in:readme`; Repo-Topix extracts topics from name+description+README
- **Google/Bing** — searches for problem phrases; your store listing and any content rank here
- **Communities** — Reddit (r/chrome, r/firefox, r/browsers), dev.to, Hacker News "Show HN", niche forums
- **Video/tutorial ecosystem** — YouTube/TikTok tutorials for the problem you solve are a major install driver; check what queries surface them

## Research sources for intent mining

- Google/Bing autocomplete with `hl`/`gl` locale params
- Store autocomplete in each marketplace's search box
- Local forums in target languages
