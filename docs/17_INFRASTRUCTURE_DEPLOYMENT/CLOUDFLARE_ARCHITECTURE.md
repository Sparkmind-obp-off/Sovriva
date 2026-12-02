# Cloudflare Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-17-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Deployment target
**Owner's own Cloudflare account (BYOK)** - owner stated deployment will later use the BYOK path (conversation 2026-12-02). Not executed in this phase.

```mermaid
flowchart TB
  subgraph Zone[zovrena.biz.id zone - owner account]
    DNS[DNS records - unchanged in this phase]
  end
  subgraph Workers
    API[zovrena-api Python Worker]
    APIS[zovrena-api-staging]
  end
  subgraph Data
    D1C[(D1 zovrena-core)]
    D1A[(D1 zovrena-agent-state)]
    R2M[(R2 zovrena-media)]
  end
  subgraph Static
    ST[Store + Ops static assets - Workers static assets or Pages]
  end
  DNS --> API
  DNS --> ST
  API --> D1C & D1A & R2M
```

## Important deployment-tooling note
The existing project is a **Python Worker** deployed with `pywrangler deploy` / `wrangler deploy`, not a Cloudflare Pages project. The generic BYOK Pages workflow (`wrangler pages deploy dist`) does not deploy Python Workers; static frontends may use Pages or Workers static assets. The BYOK deployment runbook must therefore cover `wrangler deploy` for the API Worker plus (optionally) `wrangler pages deploy` for static assets - to be finalised when deployment is authorized.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-001 | [Cloudflare Docs - Python Workers](https://developers.cloudflare.com/workers/languages/python/) | VERIFIED |
| SRC-002 | [Cloudflare Docs - Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md](PRODUCTION_DEPLOYMENT.md)
- [22_DECISION_RECORDS/ADR-004-cloudflare-first.md](../22_DECISION_RECORDS/ADR-004-cloudflare-first.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Static frontends on Workers static assets (single deployable) or Pages (separate project)?
