# ADR-001 Brand identity and parent relationship

| Field | Value |
|---|---|
| Document ID | ZOV-22-002 |
| Version | 1.0 |
| Status | Accepted (owner-locked 2026-12-02) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Owner-locked |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Status | Accepted (owner-locked 2026-12-02) |
| Context | Project previously used the working name SOVRIVA; owner selected ZOVRENA under VORLANT with domain zovrena.biz.id (existing docs/BRAND_IDENTITY.md). |
| Decision | Use ZOVRENA everywhere; VORLANT is parent/endorser; SOVRIVA retired. |
| Alternatives | Keep SOVRIVA (rejected by owner); VORLANT as master brand (rejected: risk propagation). |
| Consequences | Consistent identifiers; leftover 'SOVRIVA' comment in migration 0001 must be fixed. |
| Risks | Trademark conflict (screening is not legal clearance). |
| Verification requirements | Grep repo for SOVRIVA = only the known migration comment. |
| Approval requirements | Owner (done). |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |
| SRC-019 | Owner-reported naming screening | OWNER-REPORTED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md](../07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md)
- [22_DECISION_RECORDS/ADR_TEMPLATE.md](ADR_TEMPLATE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
