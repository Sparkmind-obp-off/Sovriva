# Resilience Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-07-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Idempotency keys on all mutating endpoints (08_BACKEND_ARCHITECTURE/IDEMPOTENCY.md).
- Agent runs checkpointed per step; resume after interruption; side effects only after approval nodes and idempotent.
- Provider calls: timeout 1-60 s (existing ProviderPolicy), max 3 retries with backoff, circuit breaker per provider (open after 5 consecutive failures for 10 min).
- D1 quota exhaustion: storefront serves cached catalog with notice; writes fail closed.
- Clerk outage: ops fails closed; storefront browsing unaffected.
- Backups: D1 Time Travel (availability on Free to be verified) + periodic `wrangler d1 export` by owner (BACKUP_AND_RECOVERY).
- Rollback: Workers versions retained 30 days / 100 versions (SRC-004) -> `wrangler rollback`.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [10_DATA_ARCHITECTURE/BACKUP_AND_RECOVERY.md](../10_DATA_ARCHITECTURE/BACKUP_AND_RECOVERY.md)
- [17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md](../17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
