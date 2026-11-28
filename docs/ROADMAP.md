# Roadmap — AgriShield AI

Honest status, updated 27 November 2026. Nothing below claims users,
field results, or a working disease model that does not exist yet.

## Where we are

| Phase | What | Status |
|---|---|---|
| 0 | Clean repo scaffold: README, architecture, contributing, code of conduct, security, issue/PR templates | ✅ Done (commit `54fda7ea`, 27 Nov 2026) |
| 1 | Backend skeleton: Flask API that stores field readings in SQLite (`backend/`) | ✅ Done — first real code, tested (8 smoke tests) |
| 2 | Arduino sketch: read DHT11 / soil moisture / light / wind, send readings to the backend | ⬜ To do |
| 3 | Flutter app skeleton: show latest readings, store them offline, sync when back online | ⬜ To do |
| 4 | Disease detection: a model or rule set that turns readings + photos into advice | ⬜ To do — needs a labelled crop-disease dataset first; none chosen yet |
| 5 | Field testing with farmers | ⬜ To do — needs farmer partners; none confirmed yet |

## Phase 2 — Arduino sketch (next)

- One sketch, from scratch, for ESP8266 + DHT11 + soil-moisture + light + wind sensors.
- Posts JSON readings to `POST /api/v1/readings` (HTTP first; MQTT later).
- Deep-sleep between readings to save the LiPo battery; retry once, then keep the reading for the next attempt.

## Phase 3 — Flutter app skeleton (after phase 2)

- One screen: latest readings per field, with the time they were recorded.
- Offline first: readings cached locally (SQLite on device), synced when connectivity returns.
- Voice notifications and local languages come after the basic flow works.

## Phase 4 — Disease detection (later, not promised)

- Do not claim detection until a model is trained and tested on real, labelled data.
- First step is finding or building a small labelled dataset for one crop and a few common diseases — not writing the model first.

## Phase 5 — Field testing (later, not promised)

- Needs farmers willing to test, and a simple way for them to report whether the advice was useful.
- No field partner is confirmed today; do not present this as tested in the field.

## How to help

- Pick the next unchecked phase above, open an issue first, and follow `CONTRIBUTING.md`.
- Translations into local languages and hardware notes are welcome at any phase.
