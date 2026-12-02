# Owner Control Playbook

| Field | Value |
|---|---|
| Document ID | ZOV-20-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Operations Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Control | How | Frequency |
|---|---|---|
| Approve/reject sensitive actions | SCR-O17 approval queue | Daily |
| Stop all agents | Settings: AGENTS_ENABLED=false (var) or 'agents off' toggle | Emergency |
| Stop a provider | SCR-O21 kill switch | Emergency |
| Approve spend | Provider activation / plan upgrade approvals with caps | As needed |
| Deploy | Manual BYOK deploy after checklist | Per release |
| Migrate DB | Manual after backup | Per release |
| Review cost | Cloudflare dashboard + provider usage | Monthly |
| Review business | PFO, margin, refunds, supplier scorecards | Weekly |
| Rotate secrets | wrangler secret put | 6-monthly / incident |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md](../16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
