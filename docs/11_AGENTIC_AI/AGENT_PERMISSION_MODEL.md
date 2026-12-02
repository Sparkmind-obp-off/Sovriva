# Agent Permission Model

| Field | Value |
|---|---|
| Document ID | ZOV-11-013 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- A run executes with the **permissions of its starter**, intersected with the workflow's allowlist (never broader).
- Workflow allowlist WF-01: catalog.read, supplier.read, research.write, approval.create, provider web_search/web_extraction (if enabled). No price/publish/order permissions.
- Agents cannot decide approvals, change roles, enable providers, send external messages, or write orders/payments.
- Provider tools are callable only if registry policy enabled=true and mode=live (existing require_live_enabled) and budget remains.
- All agent writes go through services that write audit events with actor = `agent:WF-01:{run_id}` on behalf of the starter.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md](../16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
