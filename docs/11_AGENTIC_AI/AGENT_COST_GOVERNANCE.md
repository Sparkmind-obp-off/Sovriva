# Agent Cost Governance

| Field | Value |
|---|---|
| Document ID | ZOV-11-016 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | AI Systems Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Default budgets per AGENT_REGISTRY; workspace daily cap per provider (ProviderPolicy.daily_request_limit, existing field, default 0).
- Cost estimate per call recorded in provider_usage; unknown pricing recorded as `unknown`, never as zero.
- Any budget increase above defaults requires owner approval.
- Kill switch per provider (FR-021) and global 'agents off' setting.
- Monthly cost report (OWNER_CONTROL_PLAYBOOK).
- Rp0 default: mock adapters + deterministic nodes => zero external cost.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md](../14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md)

## Related requirements

FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
