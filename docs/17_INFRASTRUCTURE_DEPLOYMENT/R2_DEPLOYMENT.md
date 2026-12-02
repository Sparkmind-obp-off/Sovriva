# R2 Deployment

| Field | Value |
|---|---|
| Document ID | ZOV-17-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```bash
npx wrangler r2 bucket create zovrena-media-staging
npx wrangler r2 bucket create zovrena-media
```
Private buckets; no public r2.dev access in MVP; CORS not required when served via Worker. Free allowance SRC-006.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [10_DATA_ARCHITECTURE/R2_STORAGE_STRATEGY.md](../10_DATA_ARCHITECTURE/R2_STORAGE_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
