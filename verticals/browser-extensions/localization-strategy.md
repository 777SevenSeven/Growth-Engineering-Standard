# Browser Extension Localization Strategy

## What localizes cheaply vs. expensively

| Surface | Cost | Priority |
|---|---|---|
| Store listing fields (name/summary/description/tags) | Low | **First** — direct search-match impact |
| Extension UI strings (manifest `_locales`) | Medium | Second — affects conversion after click |
| GitHub README/docs | Low-Medium | Per-market developer audience value |
| Marketing/site | Medium | When a market proves out |

## Language expansion factors

- German, Finnish, French expand text ~30% — verify character limits still hold
- Technical terms often stay English even in localized listings (`developer tools`, `F12`, `inspect element`) — research per market whether the local audience uses the English term, a loanword, or a native phrase
- Some stores auto-translate listings — check before investing in manual localization; official localization usually outperforms auto-translate for search matching

## Store-specific localization notes

- **Chrome Web Store**: per-locale listings supported; country targeting available
- **Edge Add-ons**: localized listings + the 7-term search field can carry local-language terms
- **Firefox AMO**: localized descriptions; tags are largely language-agnostic

## Decision input

Localization order comes from `/market-research` scores + `/multilingual-seo` evidence of real local query phrasing. Never translate a listing into a language with no demand evidence.
