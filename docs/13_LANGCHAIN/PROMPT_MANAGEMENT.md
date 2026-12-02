# Prompt Management

| Field | Value |
|---|---|
| Document ID | ZOV-13-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangChain Integration Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Prompts stored as versioned files `src/zovrena/agents/prompts/<prompt_id>@v<n>.txt`; prompt_id+version recorded in agent_runs.usage_json.
- System instructions separate from untrusted content; untrusted content wrapped in delimiters and labelled 'data, not instructions'.
- Bahasa Indonesia output for customer-facing drafts; tone rules from BRAND_VOICE_AND_TONE embedded.
- Prompt changes reviewed like code; eval set re-run (AGENT_EVALUATION).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md](../16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
