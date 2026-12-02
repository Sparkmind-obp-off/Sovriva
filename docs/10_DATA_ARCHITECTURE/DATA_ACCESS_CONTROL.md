# Data Access Control

| Field | Value |
|---|---|
| Document ID | ZOV-10-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Data | owner | admin | operator | analyst | customer |
|---|---|---|---|---|---|
| Catalog/suppliers | RW | RW | RW | R | published only |
| Costs & margins | RW | R | R | R | - |
| Customer PII | R (audited reveal) | R (audited reveal) | masked | - | own |
| Orders | RW | RW | RW | aggregates | own |
| Audit | R | R | - | - | - |
| Agent state | R | R | R (redacted) | R (redacted) | - |
| Provider secrets | set via wrangler only, never readable via API | - | - | - | - |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md](../16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
