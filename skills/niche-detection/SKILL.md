---
name: niche-detection
description: Identifies which product niche/vertical a project belongs to by inspecting repo signals (manifest.json, package.json, README, store presence, tech stack) and routes to the correct vertical specialization pack. Use before running any growth pipeline when the niche is unknown or ambiguous. Produces a classification with confidence — never guesses silently.
---

# Niche Detection

## Mission

Classify a project into a vertical so downstream skills load the right domain knowledge — ecosystem, platforms, audience, discovery mechanics.

## Signals to inspect

| Signal | What it reveals |
|---|---|
| `manifest.json` (browser ext) | Browser extension — check `manifest_version`, permissions |
| `package.json` / `pyproject.toml` / build files | Language, framework, app type |
| Store listing URLs / publisher dashboards | Distribution platform |
| README title/opening/categories | Product type, audience |
| Repo topics/description | Declared category |
| File structure | Monorepo? Mobile (`android/`, `ios/`)? Docs site? |

## Workflow

### 1. Collect signals

Scan the repo root and key manifests. For closed-source products, use store listings + analytics exports instead.

### 2. Classify

Map signals to a vertical:

| Signals | Vertical |
|---|---|
| `manifest.json` + store presence | `browser-extensions` |
| `pubspec.yaml`, `.ipa`/`.apk` artifacts, store listings | `mobile-apps` |
| npm/pip package, CLI, library structure | `developer-tools` |
| Web app framework, deployment config | `web-applications` |

**Important:** technical architecture ≠ market segment. `manifest.json` means browser-extension *ecosystem*, not the product's market niche — a devtools extension is still `browser-extensions` vertical with `developer-tools` as a sub-niche/audience segment.

### 3. Sub-niche tagging

Within the vertical, tag audience/problem segments (e.g., browser-extensions → developer-tools, productivity, privacy, shopping). Segments inform keyword and audience research but do not change the vertical.

### 4. Output

```
Vertical: browser-extensions [confidence: high]
Sub-niches: developer-tools, web-development-utilities
Ecosystem: Manifest V3, Chrome APIs, content scripts
Platforms: Chrome Web Store, Edge Add-ons, Firefox AMO
Next: load verticals/browser-extensions/ knowledge pack
```

Low confidence → present alternatives and ask the user rather than guessing.

## Vertical registry

Available packs live in `verticals/`. Each pack contains: `SKILL.md`, `platforms.md`, `technical-ecosystem.md`, `audience-segments.md`, `competitor-research.md`, `localization-strategy.md`, `discovery-sources.md`.

New verticals are added as folders — no core skill changes needed.
