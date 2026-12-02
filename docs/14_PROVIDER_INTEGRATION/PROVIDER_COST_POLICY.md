# Provider Cost Policy

| Field | Value |
|---|---|
| Document ID | ZOV-14-015 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Default: no paid provider enabled; Rp0.
2. Activation request must state: provider, capability, verified pricing URL + date, expected monthly volume, monthly cap, kill criteria.
3. Owner approval recorded (approval_requests resource_type=provider_policy).
4. daily_request_limit enforced; unknown pricing = treated as paid.
5. Monthly cost review; auto-disable when cap reached.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/AGENT_COST_GOVERNANCE.md](../11_AGENTIC_AI/AGENT_COST_GOVERNANCE.md)
- [22_DECISION_RECORDS/ADR-009-rp0-first.md](../22_DECISION_RECORDS/ADR-009-rp0-first.md)

## Related requirements

FR-021, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
