# Scalability Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-07-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Dimension | Free-plan ceiling | Expected pilot load (estimate) | Strategy when approaching |
|---|---|---|---|
| Requests | 100,000/day (SRC-004) | < 10,000/day | Cache storefront GETs at edge (Cache API), static assets don't hit Worker |
| D1 reads | 5M rows/day (SRC-005) | Low | Indexes on (workspace_id, status); avoid full scans; cache |
| D1 writes | 100k rows/day | Low | Batch audit + change; avoid chatty writes |
| D1 size | 500 MB/DB, 5 GB/account | < 50 MB | Separate checkpoint DB; retention policy for checkpoints |
| R2 | 10 GB-month, 1M Class A, 10M Class B (SRC-006) | < 1 GB | Resize images before upload; cache |
| CPU | 10 ms/request | Risk for agent routes | See RUNTIME_COMPATIBILITY |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/COST_AND_QUOTA_GOVERNANCE.md](../17_INFRASTRUCTURE_DEPLOYMENT/COST_AND_QUOTA_GOVERNANCE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
