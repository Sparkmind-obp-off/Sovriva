# External Action Policy

| Field | Value |
|---|---|
| Document ID | ZOV-16-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Agents perform no external writes (messages, purchases, listings, form submissions).
2. Browser automation (if ever enabled) runs read-only tasks unless a specific action is approved, and must stop before payment/commitment screens.
3. Supplier contact is human-performed after owner approval during pilot.
4. All external actions are audited with actor and approval id.
5. Emergency: kill switch disables all providers; 'agents off' disables all workflows.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md](HUMAN_APPROVAL_POLICY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
