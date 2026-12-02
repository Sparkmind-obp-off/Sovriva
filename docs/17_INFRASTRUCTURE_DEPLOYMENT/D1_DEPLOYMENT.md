# D1 Deployment

| Field | Value |
|---|---|
| Document ID | ZOV-17-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```bash
# Owner-run, only after approval
npx wrangler d1 create zovrena-core-staging
npx wrangler d1 migrations apply zovrena-core-staging --local      # local first
npx wrangler d1 migrations apply zovrena-core-staging --remote --env staging
npx wrangler d1 export zovrena-core --remote --output=backup-$(date +%F).sql   # before prod migrations
npx wrangler d1 migrations apply zovrena-core --remote
```
Rules: MIGRATION_STRATEGY; backups never committed; production migration requires explicit owner approval each time.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [10_DATA_ARCHITECTURE/MIGRATION_STRATEGY.md](../10_DATA_ARCHITECTURE/MIGRATION_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
