# State Management

| Field | Value |
|---|---|
| Document ID | ZOV-09-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Store: server is the source of truth; cart id in an HttpOnly cookie; minimal client state.
- Ops: server state via a query cache (e.g. TanStack Query) keyed by URL; no global client store needed initially.
- Form state local to forms; drafts autosaved to localStorage (non-sensitive fields only).
- Never store tokens in localStorage; Clerk SDK manages session.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [09_FRONTEND_ARCHITECTURE/API_CLIENT_STRATEGY.md](API_CLIENT_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
