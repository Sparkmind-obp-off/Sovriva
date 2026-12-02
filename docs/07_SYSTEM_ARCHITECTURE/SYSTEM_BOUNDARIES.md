# System Boundaries

| Field | Value |
|---|---|
| Document ID | ZOV-07-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Boundary | Inside | Outside | Contract |
|---|---|---|---|
| Public vs privileged API | /api/v1/storefront/* (public read, customer-scoped writes) | /api/v1/* ops (authenticated) | Separate route groups, separate rate limits |
| Domain vs providers | Domain logic | Provider SDKs | Ports (ProviderAdapter protocol) - domain never imports SDKs |
| Deterministic vs LLM | Money, permissions, inventory, transitions, scoring | Narratives, drafts, summaries | LLM output is advisory data, validated by schema |
| Transactional vs agent state | D1 zovrena-core | D1 zovrena-agent-state (checkpoints) | Linked by agent_runs.thread_id |
| System vs humans | Recommendations, drafts | Approvals, external communication, purchases | Approval records + interrupts |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [22_DECISION_RECORDS/ADR-012-provider-abstraction.md](../22_DECISION_RECORDS/ADR-012-provider-abstraction.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
