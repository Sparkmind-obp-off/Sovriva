# ADR-008 Human approval policy

| Field | Value |
|---|---|
| Document ID | ZOV-22-009 |
| Version | 1.0 |
| Status | Accepted (owner-locked) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Owner-locked |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Status | Accepted (owner-locked) |
| Context | Sensitive actions must remain human-accountable. |
| Decision | Approval required for actions in 16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md; agents recommend only. |
| Alternatives | Autonomous agents with thresholds (rejected). |
| Consequences | Approval queue may become a bottleneck. |
| Risks | Owner fatigue. |
| Verification requirements | 100% sensitive actions have approval records (audit test). |
| Approval requirements | Owner (done). |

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
