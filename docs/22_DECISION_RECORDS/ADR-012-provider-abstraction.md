# ADR-012 Provider abstraction and mock-first integration

| Field | Value |
|---|---|
| Document ID | ZOV-22-013 |
| Version | 1.0 |
| Status | Accepted (implemented in code) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Owner-locked |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Status | Accepted (implemented in code) |
| Context | Avoid provider lock-in and accidental spend. |
| Decision | Ports/adapters; default-deny registry; mock adapters; live requires enabled+live+approval (existing contracts.py/registry.py). |
| Alternatives | Direct SDK use in domain (rejected). |
| Consequences | Slight indirection. |
| Risks | Mocks diverge from real APIs. |
| Verification requirements | Contract tests with recorded fixtures. |
| Approval requirements | Owner (done for policy). |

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
