# Phase 1 — Clerk Production Authentication & Workspace Authorization

**Date:** 2026-12-02 · **Branch:** `feature/phase1-clerk-auth` · **Status:** implemented, tested, deployed to `zovrena-api` (workers.dev). Browser sign-in requires the owner step "custom domain" below.

## Phase 0 evidence (verified)

| Item | Evidence | Status |
|---|---|---|
| Clerk Production instance | `pk_live_…` decodes to `clerk.zovrena.biz.id`; `/v1/environment` reports `instance_environment_type=production`, app "Zovrena" | VERIFIED |
| Google sign-in | `oauth_google` enabled, the only social provider | VERIFIED (credential ownership visible only in dashboard) |
| Clerk DNS | `clerk.zovrena.biz.id` and `accounts.zovrena.biz.id` resolve to Clerk; zone on Cloudflare NS | VERIFIED |
| JWKS | `https://clerk.zovrena.biz.id/.well-known/jwks.json`: 1 RSA key, RS256, kid `ins_3MvZZrcZeclP3b8qaDa2NWtdgp8` | VERIFIED (fixture committed) |
| Allowed origins | Clerk FAPI accepts `Origin: https://app.zovrena.biz.id`, rejects `*.workers.dev` | VERIFIED |
| Production `/health` before fix | `database: unavailable` — root cause `TypeError: 'pyodide.ffi.JsProxy' object is not subscriptable` (D1 rows are JS objects) | VERIFIED via local `wrangler dev`, fixed |
| Apex `zovrena.biz.id`, `app.zovrena.biz.id` | No DNS records | VERIFIED |

## What was implemented

- `security/jwt_rs256.py` — dependency-free RS256 verification (PKCS#1 v1.5 full-encoding compare, constant time, ≥2048-bit keys). Pure Python because native crypto wheels are not guaranteed in Pyodide.
- `security/clerk.py` — issuer derived from the publishable key; JWKS cached per isolate with bounded forced refresh on unknown `kid` (rotation); checks `alg`, signature, `iss`, `exp`, `nbf` (5 s leeway), `azp` ∈ `CLERK_AUTHORIZED_PARTIES`, `sub`, `sid`, rejects pending sessions. Production config requires `pk_live_`, HTTPS parties, and rejects issuer overrides that differ from the key. Any gap → fail closed.
- `security/authz.py` — roles owner / admin / operator / analyst (read-only); admins cannot grant or modify owner/admin; last owner cannot be demoted/suspended.
- `http/app.py` — runtime-independent API: 401 unauthenticated, 403 insufficient role (audited as `authz.denied`), 404 for non-members (no existence leak), 503 when auth config/JWKS unavailable. Workspace creation only for `OWNER_CLERK_USER_IDS`. All mutations write audit events in the same D1 batch.
- `infra/db.py` — D1 adapter (JSON conversion of results, `null` binding) + sqlite adapter for tests.
- `web/` — Ops console on the same origin: `/sign-in`, `/sign-up` (Clerk components, Google), `/app` (protected, user button, sign-out, memberships, catalog lists, members, audit log), strict CSP, no inline scripts, no keys hard-coded (publishable key fetched from `/api/v1/auth/config`).

## API (implemented)

| Method & path | Auth | Permission |
|---|---|---|
| `GET /health`, `GET /api/v1/meta`, `GET /api/v1/auth/config` | public | — |
| `GET /api/v1/me` | Clerk session | any verified user |
| `POST /api/v1/workspaces` | Clerk session | user in `OWNER_CLERK_USER_IDS` |
| `GET /api/v1/workspaces/{id}` and `/products`, `/suppliers`, `/categories` | member | all roles |
| `GET/POST /api/v1/workspaces/{id}/members`, `PATCH …/members/{user}` | member | owner, admin (limited) |
| `GET /api/v1/workspaces/{id}/audit-events` | member | owner, admin |

## Tests (executed)

`python3 -m pytest -q` → **82 passed, 55 subtests** (26 pre-existing + 56 new). Covers: missing token, invalid signature, tampered payload, expired, not-yet-valid, wrong issuer, wrong/missing `azp`, malformed tokens, alg confusion (`none`/HS256/RS512), unknown kid, key rotation, JWKS caching, JWKS failure, invalid JWKS, missing config, prod-requires-live-key, valid user, user without membership, insufficient role, cross-workspace access, client-supplied user id ignored, last-owner protection, audit of denials.

Local runtime check (`wrangler dev`, Pyodide + local D1, test JWKS server): health ok; 401/401/401 for missing/bad/forged tokens; owner creates workspace (201); analyst reads products (200) but audit 403; outsider 404/403; last-owner demotion 409; CORS only for allowed origin.

## Owner-only steps remaining

1. **Custom domain (DNS change — needs your explicit approval):** serve the Worker at `app.zovrena.biz.id`. Clerk Production rejects the `workers.dev` origin, so browser sign-in only works there. Command: `npx wrangler deploy` after adding `"routes": [{"pattern": "app.zovrena.biz.id", "custom_domain": true}]` to `wrangler.jsonc`, or Dashboard → Workers → zovrena-api → Settings → Domains & Routes → Add custom domain.
2. **Clerk Dashboard → Domains / Paths:** confirm `https://app.zovrena.biz.id` as application origin; set sign-in URL `/sign-in`, sign-up URL `/sign-up`, after-sign-in `/app` (Account Portal at `accounts.zovrena.biz.id` stays as fallback).
3. **Google OAuth:** confirm production uses your own Google Cloud OAuth client (Clerk requires custom credentials in production); authorized redirect URI is shown in Clerk → SSO connections → Google.
4. **Bootstrap owner:** sign in once at `https://app.zovrena.biz.id/app`, copy the Clerk user id shown, set `OWNER_CLERK_USER_IDS` (wrangler var) and redeploy, then create the workspace in the UI.
5. **Secret key:** not needed by this implementation. Do not paste `sk_live_…` in chat or files; if a later phase needs it, use `wrangler secret put CLERK_SECRET_KEY`.
