# Implementation Sequence

| Field | Value |
|---|---|
| Document ID | ZOV-21-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Fix migration 0001 header comment (before first application).
2. Runtime spike (T1) - record results.
3. HTTP foundation + error model.
4. Auth verifier + authorization + /me.
5. Migration 0002 (local only until approved).
6. Workspaces/members/settings.
7. Categories, products, suppliers, offers.
8. Margin API + price change approvals.
9. Approvals service + queue API.
10. WF-01 LangGraph with mock providers + agent run APIs.
11. Provider registry API + kill switch + budgets.
12. Ops SPA screens in the order of UF-01, UF-02, UF-03, UF-04.
13. Storefront read + media.
14. Pilot transaction features.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [23_IMPLEMENTATION_HANDOFF/ENGINEERING_HANDOFF.md](../23_IMPLEMENTATION_HANDOFF/ENGINEERING_HANDOFF.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
