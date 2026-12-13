---
name: store-creative-optimization
description: Produces conversion-oriented visual assets for store listings (screenshots, promo tiles, mosaics) — structured copy-first design, localized variants, authentic product demos, marketplace dimension/format validation. Use when generating or auditing store listing imagery for extensions or apps. Read-only analysis by default; generated assets require human approval before upload.
---

# Store Creative Optimization

## Mission

Treat the store listing as an acquisition landing page, not a form. Screenshots are the highest-leverage creative surface after the title — for extensions with tiny UI, purpose-built promo imagery usually outperforms raw captures.

## Core principles

- **Benefit first, UI second.** Large readable typography; the product serves the message, not the reverse.
- **Never fabricate.** No invented UI elements, capabilities, or metrics. Mockups must be faithful simplifications of the real product.
- **At least one authentic demo** per mosaic — users must know what they actually install.
- **Consistency.** One visual identity across the whole mosaic (palette, type scale, layout grammar).
- **Localization is re-layout, not re-translation.** Adapt text length, line breaks, terminology, hierarchy, and CTA — never machine-translate text baked into images.

## Workflow

### 1. Copy-first asset plan (structured, locale-keyed)

Before generating any pixels, produce a JSON asset spec — one entry per mosaic position, keyed by locale:

```json
{
  "locale": "pt-BR",
  "assets": [
    {
      "position": 1,
      "purpose": "problem",
      "headline": "Seu navegador bloqueia o Inspect Element?",
      "subheadline": "Recupere o acesso às ferramentas de desenvolvedor.",
      "visual": "browser chrome with blocked DevTools panel"
    }
  ]
}
```

Purposes (each image has a distinct job in the conversion journey):

1. **Problem** — name the pain in the user's own words (use `/multilingual-seo` keywords)
2. **Solution** — the core value proposition
3. **Demonstration** — authentic product demo (real UI or faithful mockup)
4. **Differentiators** — what sets it apart (per-tab toggle, privacy, etc.)
5. **Trust / use cases** — audience, compatibility, credibility signals

This spec is the source of truth: generate N locales from one composition without redesigning.

### 2. Visual strategy

- Typography dominates — legible at actual store thumbnail size
- Prefer mockups, simplified demonstrations, vector illustration over raw screenshots
- Real screenshots allowed, but only where they add credibility (the demo slot)
- No tiny interface captures as the sole visual — they waste the surface

### 3. Localized variants

- Same composition per locale; swap text elements only
- Research local terminology before writing headlines (`/multilingual-seo` portfolio feeds this)
- Languages expand differently — pt-BR ~+15%, de/fi ~+30%: plan line breaks and text box sizing per locale, don't shrink uniformly
- Verify rendering (accents, CJK, RTL if applicable) and spelling with a native speaker or review pass

### 4. Asset validation

- Correct dimensions and **format per store** (e.g., Chrome Web Store accepts JPEG/PNG; some formats silently rejected — verify current docs)
- Legibility at real display size, not just full-res
- Mosaic coherence — positions read as one narrative
- Compare localized variants side-by-side for overflow/clipping
- Human approval gate before any upload (`/distribution-automation`)

### 5. Official URLs

- Official URL → public product repository or official site when it adds credibility (transparency, docs, issue tracker)
- Keep destinations distinct: **support ≠ privacy policy ≠ documentation ≠ community** — don't point everything at the same URL
- Never use the README as a substitute for a dedicated privacy policy

## Output

- Asset spec JSON per locale (committed to the product repo for reproducibility)
- Generated image files in correct format/dimensions
- Validation checklist + approval request

## Prohibited

- Uploading without approval · fabricated UI/claims · untranslated text in localized assets · ignoring format/dimension rules · mixing the copy deck's SEO text rules into imagery (visuals follow conversion logic, not keyword stuffing)
