# Domain and DNS

| Field | Value |
|---|---|
| Document ID | ZOV-17-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

**No DNS changes in this phase.** Domain zovrena.biz.id is owner-reported (SRC-019); registrar and Cloudflare zone status NOT VERIFIED.

Proposed layout (owner decision):
| Host | Target | Purpose |
|---|---|---|
| zovrena.biz.id | Store (Worker route or Pages custom domain) | Customer storefront |
| www.zovrena.biz.id | Redirect to apex | Canonical |
| ops.zovrena.biz.id | Ops SPA | Internal console (separate origin simplifies CSP/cookies) |
| api.zovrena.biz.id or zovrena.biz.id/api/* | zovrena-api Worker | API |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-019 | Owner-reported naming screening | OWNER-REPORTED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/SSL_TLS.md](SSL_TLS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Is the zone already on Cloudflare (nameservers)?
- API on subdomain or path?
