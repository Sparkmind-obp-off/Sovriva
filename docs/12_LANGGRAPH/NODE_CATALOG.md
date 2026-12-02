# Node Catalog

| Field | Value |
|---|---|
| Document ID | ZOV-12-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Node | Input | Output | Implementation | Side effect | External calls | Failure handling |
|---|---|---|---|---|---|---|
| validate_input | request | request (normalized) \| error | Deterministic | No | - | Invalid -> END(failed) |
| plan_research | request | plan | Template (default) or LLM (structured output) | No | LLM optional | Fallback to template plan |
| collect_evidence | plan, budget | evidence[], usage | Provider ports (mock default) | Idempotent reads | Yes (calls) | Provider error -> retry <=2 then continue with partial |
| validate_evidence | evidence | accepted evidence, rejected_evidence_count | Deterministic (provenance, URL, dedupe by sha256, injection heuristics) | No | - | - |
| evaluate_product | evidence, request | evaluation (score breakdown) | Deterministic rubric | No | - | - |
| evaluate_supplier | request, supplier offers (read) | supplier_assessment | Deterministic + optional LLM summary | No | LLM optional | No supplier -> assessment 'none' |
| analyze_margin | offers, target price | margin | calculate_margin() (existing) | No | - | Stale -> stale_inputs=true |
| recommend | evaluation, margin, supplier_assessment | recommendation | Deterministic thresholds + optional LLM narrative | No | LLM optional | - |
| request_approval | recommendation | approval_id | Service call: create approval (idempotent by run_id) | Yes (DB write, idempotent) | - | - |
| await_decision | approval_id | decision | interrupt() with typed response_schema | No (pure) | - | Resume only via approval API |
| apply_decision | decision | product status change | Service call after re-reading fresh state | Yes (idempotent) | - | State changed meanwhile -> conflict, mark needs_review |
| finalize | * | status, usage persisted | Service call | Yes | - | - |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/GRAPH_DESIGN.md](GRAPH_DESIGN.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
