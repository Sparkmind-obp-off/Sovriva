# Product Principles

| Field | Value |
|---|---|
| Document ID | ZOV-02-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. **Humans decide sensitive actions.** Agents recommend; owners/admins approve (ADR-008).
2. **Evidence over opinion.** Every recommendation links to sources with access dates and confidence.
3. **Deterministic where correctness matters.** Money, permissions, inventory and state machines are never delegated to an LLM.
4. **Fail closed.** Missing auth, stale data or unknown provider state blocks the action instead of guessing.
5. **Rp0 first.** Free tiers and mocks by default; any spend needs explicit owner approval (ADR-009).
6. **Honest UI.** Show stale/unknown states explicitly; never fake stock, urgency or reviews.
7. **Mobile-first, Bahasa Indonesia first** for customers.
8. **Small, auditable increments.** Every state change has an audit event and correlation id.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/AGENTIC_PRINCIPLES.md](../11_AGENTIC_AI/AGENTIC_PRINCIPLES.md)
- [07_SYSTEM_ARCHITECTURE/ARCHITECTURE_PRINCIPLES.md](../07_SYSTEM_ARCHITECTURE/ARCHITECTURE_PRINCIPLES.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
