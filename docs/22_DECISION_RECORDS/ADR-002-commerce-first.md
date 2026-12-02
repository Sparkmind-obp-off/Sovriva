# ADR-002 Commerce-first business direction

| Field | Value |
|---|---|
| Document ID | ZOV-22-003 |
| Version | 1.0 |
| Status | Accepted (direction) / Proposed (starting model) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Status | Accepted (direction) / Proposed (starting model) |
| Context | ZOVRENA is a physical-goods business; software is internal. |
| Decision | Software is internal infrastructure, not sold. Starting model proposed: local supplier-fulfilled, marketplace-first + owned storefront; hybrid later. |
| Alternatives | SaaS-first (rejected by owner); inventory-first (violates Rp0); cross-border dropship (regulatory/lead-time risk). |
| Consequences | Lower margins initially; supplier dependency; fast learning at Rp0. |
| Risks | Supplier quality; marketplace dependency. |
| Verification requirements | Pilot PFO and refund metrics. |
| Approval requirements | Owner approval of starting model required. |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md](../07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md)
- [22_DECISION_RECORDS/ADR_TEMPLATE.md](ADR_TEMPLATE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
