# Environment Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-07-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Environment | Purpose | Resources | Data | Deploy |
|---|---|---|---|---|
| local | Development and tests | pywrangler dev with local D1/R2 (Miniflare state in .wrangler/) | Fixtures only | - |
| staging | Owner acceptance | Worker zovrena-api-staging, D1 zovrena-core-staging, R2 zovrena-media-staging | Synthetic | Manual by owner |
| production | Live business | Worker zovrena-api, D1 zovrena-core, D1 zovrena-agent-state, R2 zovrena-media | Real | Manual by owner after approval |

Wrangler environments (`env.staging`) are proposed; current wrangler.jsonc has a single top-level config without bindings (VERIFIED). Free plan allows 10 D1 databases (SRC-005), enough for staging + production.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/ENVIRONMENT_CONFIGURATION.md](../17_INFRASTRUCTURE_DEPLOYMENT/ENVIRONMENT_CONFIGURATION.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
