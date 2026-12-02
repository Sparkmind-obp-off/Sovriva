# Clerk Authentication Integration

## Selected identity provider

Clerk is the selected identity provider for ZOVRENA. Clerk owns sign-up/sign-in, credential storage, sessions, MFA, and OAuth identity. ZOVRENA owns its application workspaces, roles, permissions, and resource authorization.

## Request flow

1. A browser or mobile client uses a Clerk frontend SDK to sign in and obtain a short-lived Clerk session token.
2. The client sends the session token to the ZOVRENA API using `Authorization: Bearer <token>` (preferred for cross-origin API calls) or the Clerk `__session` cookie for same-origin requests.
3. The Python Worker verifies the token signature and claims before reading or mutating protected data.
4. ZOVRENA maps the verified Clerk `sub` user ID to workspace membership and application permissions.
5. Each protected operation checks role, tenant/workspace scope, and action-specific approval policy.

Clerk documentation:
- https://clerk.com/docs/guides/sessions/manual-jwt-verification
- https://clerk.com/articles/how-to-add-authentication-to-a-python-backend

## Security requirements

- Never accept a user ID, role, workspace ID, or permission supplied only by the client as proof of authorization.
- Verify signature, allowed algorithm, issuer, expiry, not-before, and authorized party/origin as applicable.
- Reject missing, malformed, expired, or unverifiable tokens. No fail-open mode.
- Prefer local/networkless JWT verification with the Clerk JWT public key when supported by the selected verifier.
- Cache JWKS safely if network-based verification is used; do not fetch JWKS on every request.
- Keep `CLERK_SECRET_KEY` server-side only. The publishable key may be exposed to the frontend; the JWT public key is verification material, not a secret.
- Do not store passwords or Clerk session tokens in D1.
- Persist the stable Clerk user ID as the external identity key.
- Do not enable production sign-in until the Clerk instance, allowed origins, and production keys are explicitly configured by the owner.

## Cloudflare Python Worker compatibility gate

The official Clerk Python backend SDK is a candidate for server-side token verification, but its transitive dependencies and cryptographic verification path must be tested under the exact Cloudflare Python Workers/Pyodide runtime before adding it as a production dependency.

If the SDK is incompatible, implement a narrowly scoped verifier using the Worker's supported Web Crypto interface or another verified compatible implementation. Do not decode JWT payloads without signature verification, and do not accept tokens based on claims alone.

## Application authorization model

Initial roles:
- owner
- admin
- operator
- analyst
- customer

Role assignment and workspace membership are stored and enforced by ZOVRENA. Clerk authentication proves identity; it does not grant owner or admin privileges automatically.

## Current status

Clerk is selected in the architecture. This repository currently has no frontend sign-in UI and no production token verifier. The next implementation step is a Clerk verification compatibility spike and protected API middleware, followed by role/workspace authorization tests. No Clerk keys are present in source control.
