# Cost and Quota Governance

| Field | Value |
|---|---|
| Document ID | ZOV-17-014 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Resource | Free allowance | Monitor | Action at 80% |
|---|---|---|---|
| Workers requests | 100,000/day | Dashboard metrics | Increase caching; owner review |
| Workers CPU | 10 ms/request | Invocation statuses (exceededCpu) | Optimize / split steps |
| D1 rows read | 5M/day | D1 metrics | Query optimization, caching |
| D1 rows written | 100k/day | D1 metrics | Batch/trim writes |
| D1 storage | 5 GB account, 500 MB/DB | D1 metrics | Retention cleanup |
| R2 | 10 GB-month, 1M A, 10M B ops | R2 metrics | Image optimization |
| Cron triggers | 5/account | - | Consolidate |

Cost report: current spend Rp0 (no resources created in this phase). Spending limit feature exists for paid plans (SRC-004).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/SCALABILITY_STRATEGY.md](../07_SYSTEM_ARCHITECTURE/SCALABILITY_STRATEGY.md)
- [22_DECISION_RECORDS/ADR-009-rp0-first.md](../22_DECISION_RECORDS/ADR-009-rp0-first.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
