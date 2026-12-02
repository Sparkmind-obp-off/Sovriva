# LangGraph Security

| Field | Value |
|---|---|
| Document ID | ZOV-12-013 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- State never contains secrets/tokens/PII; checkpoint DB treated as sensitive (access only via Worker).
- Resume only through authenticated approval API; no endpoint accepts arbitrary Command payloads.
- Interrupt payloads are summaries; full evidence fetched via authorized API.
- Provider/LLM output validated against schemas before entering state; free text stored as data fields only.
- Thread ids are server-generated ULIDs, scoped by workspace in agent_runs; cross-workspace access returns 404.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md](../16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
