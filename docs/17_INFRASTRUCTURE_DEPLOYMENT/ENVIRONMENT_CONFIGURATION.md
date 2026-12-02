# Environment Configuration

| Field | Value |
|---|---|
| Document ID | ZOV-17-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Variable | local | staging | production |
|---|---|---|---|
| APP_ENV | local | staging | production |
| PROVIDER_MODE | mock | mock | mock (until approvals) |
| CLERK_AUTHORIZED_PARTIES | http://localhost:8787 | staging origin | https://zovrena.biz.id (+ ops origin) |
| MARGIN_FLOOR_BPS default | 2000 | 2000 | from workspace settings |
| AGENTS_ENABLED | true (mock) | true (mock) | false until MVP-1 approval |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [07_SYSTEM_ARCHITECTURE/ENVIRONMENT_STRATEGY.md](../07_SYSTEM_ARCHITECTURE/ENVIRONMENT_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
