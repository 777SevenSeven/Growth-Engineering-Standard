# Telemetry Architecture — Transport, Reliability, Identity

> How a product turns interactions into events that arrive intact, exactly once-ish, without harming the product.

**Status:** Core Standard (Layer 1)
**Depends on:** `measurement-principles.md`, `event-naming.md`, `privacy-and-data-minimization.md`

---

## 1. Pipeline model

```
product code → event validation → local queue → flush → transport → platform ingest → reports
```

Every stage has failure modes. Design each explicitly.

## 2. Event validation (client-side gate)

Before an event enters the queue:

- **Name** must match `event-naming.md` (snake_case, past-tense for completed occurrences).
- **Properties** must be whitelisted — a small map of allowed keys with type + max length. Anything not whitelisted is dropped, not sent. (DevTools Enabler pattern: `TRACK_EVENT` accepts only `n` numeric 1–5 and `s` string ≤24 chars.)
- **Frequency guard** for high-volume events: aggregate locally and emit milestones (e.g., every Nth occurrence carries `n: count`) instead of one event per occurrence.

## 3. Local queue

- **Bounded:** hard cap on queue length (DevTools Enabler: 100 events). On overflow, drop oldest.
- **Persistent across restarts** when the platform permits (extension `storage.local`); ephemeral in-memory queues are acceptable for low-value events — document which.
- **Flush triggers:** queue threshold (e.g., 10), lifecycle events (install/update/startup), and best-effort on idle.

## 4. Transport

- **Endpoint resolution:** built-in default + optional override (e.g., `telemetryEndpoint` in storage). The override must be documented and privacy-reviewed — a custom endpoint receives whatever the product sends.
- **Payload format:** platform adapter's job (GA4 Measurement Protocol JSON, generic JSON, etc.). The event spec (`event-specification.yaml`) is the contract; adapters translate.
- **Failures are silent:** network errors requeue a capped tail; they never surface to the user or break product functionality. Telemetry must degrade to "no data," never to "broken product."

## 5. Identity strategy — choose deliberately

| Strategy | Enables | Costs |
|---|---|---|
| Persistent ID (GA client_id, UUID in storage) | Funnels, retention, cohorts | Linkability → privacy review required; survives as personal data under LGPD/GDPR |
| Per-batch random ID | Aggregate counts only | No user/session/retention analysis — **cannot** compute activation rate or retention |
| No ID (anonymous pings) | Raw counters | Minimal |

**Rule:** the identity strategy is a product decision recorded in the event spec and privacy doc. DevTools Enabler uses per-batch random `client_id` — unlinkable by design. Consequence: store-side metrics (installs per store) carry the acquisition story; GA4 carries only event volumes. Do not attempt to "fix" this by adding identifiers without a privacy review.

## 6. Deduplication & integrity

- Include `timestamp_micros` (or platform equivalent) so delayed flushes keep true event time.
- Retries can duplicate events — platforms dedupe imperfectly; design thresholds assuming occasional double-counting.
- Sequence/version params (`v`, `b`, `l` in DevTools Enabler) make cross-version analysis possible without identity.

## 7. Offline behavior

- Queue must survive offline periods up to the cap; oldest events drop first.
- Never block product functions waiting for telemetry.

## 8. Secrets & endpoints

- API secrets embedded in client code are **public by necessity** in MV3/browser contexts. Treat them as spam-only credentials: they must never grant data read access. Document rotation path.
- If a provider offers secretless client-side collection (gtag.js where CSP allows), prefer it over embedded secrets — but MV3 CSP often forbids it; document the trade-off.

## 9. Reference implementation

DevTools Enabler `background.js` telemetry block (~lines 1–130): queue cap 100, flush at 10, per-batch random client_id, silent failure requeue, `value_delivered` aggregated every 5 unblocks, whitelist on `TRACK_EVENT`. Audit it against this file before copying the pattern elsewhere.
