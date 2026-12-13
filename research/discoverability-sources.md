# Discoverability Research Sources

Official sources and technical references behind the `/discoverability-review` skill.

## GitHub

- [Searching for repositories](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) — `in:name`, `in:description`, `in:topics`, `in:readme`, `topic:`, `language:` qualifiers; README is the only file content searchable via repo search
- [Classifying repositories with topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) — 20 max, 50 chars, auto-suggested topics for public repos
- [Repo-Topix (GitHub engineering blog)](https://github.blog/) — GitHub's ML/NLP system that extracts topic candidates from repo name, description and README to build a concept network; basis for automatic topic suggestions
- [About README files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)

## Extension marketplaces

- [Chrome Web Store discovery](https://developer.chrome.com/docs/webstore/discovery) — rankings use ratings, usage stats, metadata; anti-keyword-stuffing policy
- [Publish a Microsoft Edge extension](https://learn.microsoft.com/en-us/microsoft-edge/extensions/publish/publish-extension) — dedicated search-terms field, up to 7 unique terms
- [Firefox Add-ons](https://extensionworkshop.com/) — tags/categories discovery model

## Extension directories & aggregators

- Extension analytics/listing directories (e.g. Extpose/ExtOps-style sites) — reveal which keywords aggregators associate with a product, category sizes (e.g. ~28k extensions in "Developer Tools"), competitor positioning and install/rating comparisons. Treat as discovery channels AND competitive data sources.
- Category labels ≠ search queries — a store category is a browsing shelf, not a user query.

## Agent skills discovery

- [Agent Skills specification](https://agentskills.io/specification) — `name`/`description` frontmatter drives agent activation decisions
- SKILL.md/AGENTS.md files are discovery surfaces for agents and external indexers — NOT GitHub Repository Search content

## Recorded insights

- Four keyword layers: declared / extracted (Repo-Topix) / suggested (platform) / third-party indexers
- Edge Add-ons is the only major store with an explicit keyword field (7 terms)
- Store keywords ≠ GitHub keywords — different mechanisms, analyze separately
