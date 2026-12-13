# Market Data Sources — Browser Extensions

Tiered registry of external intelligence sources. **Cross-reference multiple sources — never depend on one vendor.** When sources diverge, record origin, collection date and confidence.

## Tier S — core sources (primary priority)

| Source | What it provides |
|---|---|
| [Extmap](https://www.extmap.com/) | Cross-store (Chrome/Firefox/Edge) keywords used by extensions, growth, users, commercial estimates |
| [Extpose](https://extpose.com/) | Catalog + stats: installs, ratings, activity, competitor/category comparison |
| [Ext Ops](https://extops.dev/) | Installs/uninstalls, user feedback, portfolio monitoring, competitor research |
| Chrome Web Store developer dashboard | First-party: installs, impressions, users by country/language |
| Edge Add-ons analytics | First-party: country/language metrics |
| Firefox AMO statistics | First-party: downloads by locale |

## Tier A — complementary intelligence

| Source | What it provides |
|---|---|
| [ExtScope](https://www.extscope.org/) | Growth rankings, categories, competitors, monetization signals |
| [ExtSpot](https://www.extspot.com/) | Catalog, developer analysis, extension↔SaaS relationships |
| [ExtensionWatch](https://extensionwatch.org/) | Cross-store monitoring, popularity/growth, publisher analysis |
| [Chrome-Stats](https://chrome-stats.com/) | Per-extension stats: users, ratings, weekly-active estimates, growth — detail pages per extension ID (e.g. `chrome-stats.com/d/<extension-id>`) |

## Tier B — technical/ecosystem knowledge

| Source | What it provides |
|---|---|
| [MDN WebExtensions](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions) | APIs, cross-browser compatibility |
| [Chrome for Developers](https://developer.chrome.com/docs/webstore) | Official docs, listing rules, policies, localization |
| [Mozilla Add-ons Developer Hub](https://addons.mozilla.org/en-US/developers/) | AMO publishing, community, policies |
| [Microsoft Edge developer portal](https://developer.microsoft.com/en-us/microsoft-edge/extensions) | Partner Center, publishing docs |
| [WebExtension.org](https://webextension.org/) | Ecosystem projects/resources |
| GitHub topics: [browser-extension](https://github.com/topics/browser-extension), [chrome-extension](https://github.com/topics/chrome-extension), [firefox-addon](https://github.com/topics/firefox-addon) | Repos, trends, technologies |

## Integration opportunity — Extenshi

[Extenshi](https://extenshi.io/) ([GitHub](https://github.com/extenshi-io/extenshi-io)) offers a cross-store catalog, extension security analysis, CLI and **its own MCP server**. Investigate before building custom integrations — an existing MCP could feed `/market-research` and `/discoverability-review` directly.

## Usage rules

- Estimate-based sources (Tier A especially) provide **directional signals**, not facts — label `[estimate]`
- First-party store analytics always outrank third-party estimates in the data hierarchy
- Record source + access date for every data point that feeds a recommendation
- Watch for these sources' own biases (e.g., catalogs favor established/popular extensions)
