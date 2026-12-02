# R2 Storage Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-10-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Bucket `zovrena-media` (private). Keys: `ws/{workspace_id}/products/{product_id}/{media_id}.{ext}`; evidence snapshots `ws/{workspace_id}/evidence/{research_id}/{evidence_id}.txt` (optional, text only).
- Served through the Worker (authorization for private objects; public product images with long cache headers) - no public bucket in MVP.
- Free allowance: 10 GB-month, 1M Class A, 10M Class B per month; egress free (SRC-006).
- Uploads validated (mime sniffing, size <= 5 MB); EXIF stripped client-side before upload where possible.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/R2_DEPLOYMENT.md](../17_INFRASTRUCTURE_DEPLOYMENT/R2_DEPLOYMENT.md)

## Related requirements

FR-007

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
