# Privacy & Data Minimization — Telemetry Edition

> The strictest standard in the set. Violating it invalidates store listings, breaks user trust, and can create legal exposure.

**Status:** Core Standard (Layer 1 — P0)
**Applies to:** all telemetry, analytics, crash reporting, and any data leaving the device.
**Legal frame:** LGPD (Brazil), GDPR (EU), plus each store's data-safety disclosures — the code must match what the listing declares.

---

## 1. Binding rules

1. **Collect only what is necessary for a documented purpose.** Every event/property maps to a decision it enables. "Might be useful" is not a purpose.
2. **Never collect by default:** URLs, hostnames/domains of visited sites, page content, form data, free-text input, browsing history, precise timestamps of user actions beyond event time, IP-derived geography.
   - *Exception path:* if a feature genuinely requires a domain-level signal (e.g., per-site stats shown to the user), it stays **local** — local counters are not telemetry.
3. **No personal data in event properties.** Ratings are bounded numerics (1–5), never verbatim comments.
4. **Document retention and disposal** for every store of analytics data (platform-side retention settings count).
5. **Document consent basis** where required; for truly anonymous aggregates, document *why* consent is not the applicable basis — and prove the anonymity claim.
6. **Separate operational data from analytics data.** Local feature state (settings, per-site lists) is product data, not telemetry — never send it "for convenience."
7. **Protect credentials.** Embedded API secrets are spam-only credentials — never grant read access to analytics data. Rotation path documented.
8. **Threat-model the analytics channel:** event spoofing, replay, spam inflation, and endpoint override (`telemetryEndpoint`-style settings let users redirect their own data — acceptable, but document it).

## 2. Identity — the critical evaluation

> **Anonymous does not automatically mean non-identifiable.**

A random `client_id` per batch is *unlinkable* — but evaluate the whole payload:

| Vector | Question |
|---|---|
| Persistent identifier | Is any ID stable across sessions/versions? If yes → personal data under LGPD/GDPR. |
| Property fingerprinting | Can `version + browser + locale + event-time pattern` single out a user? Rare for aggregates, possible for rare event combos — keep rare events aggregated. |
| Timing correlation | Do flush times leak activity patterns? Batching mitigates. |
| Endpoint override | Can a user exfiltrate? It's *their* data — acceptable, documented. |
| Platform-side enrichment | Does the provider add IP/geolocation? Check provider settings; document. |

**DevTools Enabler evaluation (reference):** per-batch random `client_id` (`Date.now().random`), fresh per flush → events unlinkable across batches. Payload = version/browser/locale + bounded counts. No URLs, hosts, content, or persistent IDs anywhere in the pipeline. Verdict: anonymous aggregate statistics — outside personal-data scope. Trade-off accepted and documented: no funnel/retention analysis possible.

## 3. Disclosure parity

- Store privacy disclosures (CWS data-safety, AMO privacy policy, Edge privacy tab) must **exactly match** what the code sends. Discrepancy = policy violation.
- The privacy policy URL and data-safety form answers are maintained in the store listings — when telemetry changes, listings must be re-verified (checklist item in `/release-governance`).

## 4. Per-platform notes

- **Browser extensions (MV3):** `gtag.js` is often blocked by extension CSP → Measurement Protocol or `fetch` to a first-party endpoint is typical. MP secrets are public — see `telemetry-architecture.md` §8.
- **SPA/web apps:** prefer provider SDKs; still apply minimum-necessary and identity rules.
- **APIs/backend:** server-side events can carry real user IDs — then consent, retention, and access control become mandatory, not optional.

## 5. Audit checklist (used by `/telemetry-audit`)

- [ ] Every event in the spec has `privacy.contains_personal_data / contains_url / contains_page_content` declared
- [ ] Code whitelist matches spec (no undeclared params sent)
- [ ] No hostname/URL/content strings reachable in payload construction
- [ ] Identity strategy documented and evaluated per §2
- [ ] Retention settings documented per provider
- [ ] Store disclosures match actual payloads
