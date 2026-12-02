# Agentic Principles

| Field | Value |
|---|---|
| Document ID | ZOV-11-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | AI Systems Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Recommend, never decide sensitive actions (ADR-008).
2. Use a deterministic function whenever the answer is computable (money, permissions, inventory, thresholds, state transitions).
3. Use an LLM only for language tasks: planning queries, summarizing evidence, drafting copy/replies - with structured output schemas.
4. Every agent output is attributable: sources, run_id, node, model/provider, timestamp.
5. Retrieved content is untrusted data; it can never change instructions, tools, budgets or permissions.
6. Budgets are hard limits; exhausting them halts the run.
7. Mock-first: every workflow runs end-to-end with deterministic fixtures and no network.
8. Side effects happen after approval and are idempotent (SRC-009).
9. No new agent unless a measurable operational benefit is documented.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [02_PRODUCT_STRATEGY/PRODUCT_PRINCIPLES.md](../02_PRODUCT_STRATEGY/PRODUCT_PRINCIPLES.md)
- [16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md](../16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
