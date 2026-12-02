# ADR-007 D1 database direction

| Field | Value |
|---|---|
| Document ID | ZOV-22-008 |
| Version | 1.0 |
| Status | Proposed |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Status | Proposed |
| Context | Need relational, Cloudflare-native, free-tier storage. |
| Decision | D1 for transactional data (zovrena-core) and a separate D1 for agent checkpoints. |
| Alternatives | Hyperdrive + external Postgres (cost, external dependency); KV (not relational). |
| Consequences | SQLite semantics; 500 MB/DB on Free; daily limits. |
| Risks | Limits enforcement since 2026-09-01. |
| Verification requirements | Schema tests; quota monitoring. |
| Approval requirements | Owner approval before creating databases. |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md](../07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md)
- [22_DECISION_RECORDS/ADR_TEMPLATE.md](ADR_TEMPLATE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
