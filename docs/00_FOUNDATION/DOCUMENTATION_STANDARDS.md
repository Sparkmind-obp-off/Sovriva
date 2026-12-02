# Documentation Standards

| Field | Value |
|---|---|
| Document ID | ZOV-00-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Technical Writer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Every document starts with a metadata table: Document ID (ZOV-<folder>-<nnn>), Version, Status, Owner role, Last updated, Approval status.
- Every document ends with: Source references, Related documents, Related requirements, Open questions.
- Status values: Draft - Proposed (not approved) | Accepted | Superseded | Rejected; owner-locked items are marked as such.
- Evidence classification: VERIFIED, PARTIALLY VERIFIED, NOT VERIFIED, CONFLICT, BLOCKED, OWNER-REPORTED; market labels [FACT]/[SIGNAL]/[ESTIMATE]/[HYPOTHESIS]/[RECOMMENDATION].
- IDs: BO-, FR-, NFR-, AC-, US-, UC-, SCR-C/O, UF-, CJ-/OJ-, WF-, TC-, ADR-, SRC-, BR-, TR-, TM-.
- Diagrams in Mermaid; tables for comparisons.
- Language: English for engineering docs; Bahasa Indonesia for customer-facing copy examples.
- Docs are generated from a single structured source for IDs; manual edits must keep IDs consistent with 00_FOUNDATION/TRACEABILITY_MATRIX.md.
- Never claim implementation or verification without evidence.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [00_FOUNDATION/DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
