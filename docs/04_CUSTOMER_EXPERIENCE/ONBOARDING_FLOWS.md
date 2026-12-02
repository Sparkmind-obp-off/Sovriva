# Onboarding Flows

| Field | Value |
|---|---|
| Document ID | ZOV-04-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Owner onboarding (SCR-O02/O03)
```mermaid
sequenceDiagram
  actor Owner
  participant UI as Ops UI
  participant API as zovrena-api Worker
  participant DB as D1
  Owner->>UI: Sign in (Clerk)
  UI->>API: GET /api/v1/me (Bearer)
  API-->>UI: 200 {memberships: []}
  UI->>Owner: Step 1 Workspace name/slug
  Owner->>UI: Submit
  UI->>API: POST /api/v1/workspaces (Idempotency-Key)
  API->>DB: INSERT workspace, owner membership, audit_event (batch)
  API-->>UI: 201 workspace
  UI->>Owner: Step 2 Policies (margin floor, freshness 72h, SLA)
  UI->>API: PATCH settings
  UI->>Owner: Step 3 Invite members (optional)
  UI->>Owner: Step 4 Provider status (all mock/off)
  UI->>Owner: Step 5 Start first research
```

## Customer post-purchase account creation (SCR-C10 -> SCR-C12)
Order confirmation -> 'Simpan pesanan ke akun' -> Clerk sign-up (email/phone) -> server links customer record by verified email/phone match + order token -> purchase history available.

Failure handling: slug conflict -> suggestion; network error -> retry keeps the same Idempotency-Key; abandoned onboarding -> resumes at last completed step.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [04_CUSTOMER_EXPERIENCE/ONBOARDING_STRATEGY.md](ONBOARDING_STRATEGY.md)
- [15_API_CONTRACTS/ADMIN_API.md](../15_API_CONTRACTS/ADMIN_API.md)

## Related requirements

FR-002, FR-035

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
