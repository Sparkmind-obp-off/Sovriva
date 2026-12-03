# ZOVRENA Production Rollout Log

**Date:** 2026-12-02  
**Target:** Cloudflare account production / APAC  
**Status:** D1 schema applied; initial Python Worker version deployed; public HTTP runtime check remains unverified from the execution environment.

## D1 database

- Name: `zovrena-production`
- ID: `98514f34-c37f-49d4-9cbb-233451938e12`
- Primary location: APAC
- Read replication: disabled
- Created: 2026-12-02
- Initial migration: `migrations/0001_commerce_core.sql`
- Migration tracking table: `d1_migrations`
- Recorded migration: `0001_commerce_core.sql`

The migration created eight application tables:
- `workspaces`
- `workspace_members`
- `categories`
- `suppliers`
- `products`
- `supplier_offers`
- `approval_requests`
- `audit_events`

It also created ten application indexes. D1's reserved `_cf_KV` table is platform-managed and is not an application table.

The schema was applied using the Cloudflare D1 API after confirming that no application tables existed. The Wrangler-compatible `d1_migrations` ledger was then created and populated with the exact migration filename, so future Wrangler migration checks can recognize this migration as applied. The migration SQL in the repository remains the source of truth.

## Worker deployment

- Worker: `zovrena-api`
- Entrypoint: `src/entry.py`
- Runtime: Python Workers
- Compatibility date: `2026-12-02`
- Compatibility flags: `python_workers`, `disable_python_external_sdk`
- D1 binding: `DB` -> `zovrena-production`
- workers.dev: enabled
- Worker version: `ddfbe993-062e-4499-aced-8256fdc369a1`
- Deployment: `229ff47e-1d3e-4ddb-a138-6daa3947a5b1`
- Traffic allocation: 100%

The external Python Workers SDK import was rejected on the first upload because no vendored `workers` SDK package was present. The successful upload used Cloudflare's `disable_python_external_sdk` compatibility flag as suggested by the runtime validation error. The same flag is recorded in `wrangler.jsonc` to keep repository configuration aligned with the deployed Worker.

## Runtime endpoints

- `GET /health`: checks the D1 binding and presence of all eight expected application tables.
- `GET /api/v1/meta`: returns product and runtime metadata; explicitly reports authentication as not configured.
- Other paths: 404.

The Worker intentionally exposes no catalogue mutations, supplier actions, customer messaging, checkout, payment, marketplace publishing, or other consequential business actions. External providers remain mock-only.

## Verification

Confirmed through Cloudflare API:
- D1 database exists in APAC.
- All eight application tables and ten application indexes are present.
- `d1_migrations` contains `0001_commerce_core.sql`.
- Worker script exists with the intended D1 binding.
- Worker version was uploaded and a 100% deployment is recorded.
- workers.dev subdomain is enabled for this Worker.

A direct HTTP request from the isolated execution environment returned Cloudflare error 1010 (HTTP 403) for both public endpoints. This does not establish whether the endpoints fail for ordinary visitors; it means public runtime behavior could not be independently verified from that network. Do not mark the health endpoint as verified until it is opened from a normal browser or another permitted network and returns the expected JSON.

## Guardrails

- No paid resource, paid plan, or billing change was made.
- No supplier was contacted.
- No external provider was enabled.
- No production data records were seeded.
- No marketplace listing, customer message, order, payment, refund, or shipment was created.
- No DNS record or custom domain route was changed.

---

## 2026-12-02 — Phase 1 deployment (Clerk authentication)

- Method: BYOK, `wrangler deploy` (wrangler 4.170.0) with the owner's Cloudflare API token, account `a167a50f1272635d3c1145aab3cd8f98`.
- Commit: `7ee2169` (merge of PR #6) on `main`.
- Worker version: `ae41423b-4c0d-4e41-9bdb-208f45171d67`; URL `https://zovrena-api.sparkmind-support.workers.dev`.
- D1: `wrangler d1 migrations list --remote` → no migrations to apply (schema unchanged, no data written).
- Vars: `APP_ENV=production`, `CLERK_PUBLISHABLE_KEY=pk_live_…` (public), `CLERK_AUTHORIZED_PARTIES=https://app.zovrena.biz.id`, `OWNER_CLERK_USER_IDS=""` (workspace creation disabled until owner sets it). No secrets set.

Live verification (curl from sandbox):
- `GET /health` → 200 `status: ok, database: connected` (previously 503 `database: unavailable`; JsProxy bug fixed).
- `GET /api/v1/meta` → 200 `authentication: clerk, authentication_ready: true`.
- `GET /api/v1/auth/config` → 200 public values only.
- `GET /api/v1/me` without token → 401 `auth.session_required`; forged token → 401.
- `/sign-in`, `/app`, `/app/static/app.js` → 200.

Not done (requires explicit owner approval): custom domain `app.zovrena.biz.id` (DNS change). Until then browser sign-in on workers.dev is rejected by Clerk Production (origin check), by design.
