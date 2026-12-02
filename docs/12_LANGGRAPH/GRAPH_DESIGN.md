# Graph Design - WF-01 Product Research

| Field | Value |
|---|---|
| Document ID | ZOV-12-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
flowchart TD
  S([START]) --> V[validate_input]
  V -->|invalid| F([END failed])
  V -->|valid| P[plan_research]
  P --> C[collect_evidence]
  C --> EV[validate_evidence]
  EV -->|accepted < 3 and budget left and attempts < 2| P
  EV -->|accepted < 3 otherwise| R
  EV -->|accepted >= 3| PE[evaluate_product]
  PE --> SE[evaluate_supplier - subgraph WF-02 lite]
  SE --> M[analyze_margin - WF-03]
  M --> R[recommend]
  R --> RA[request_approval]
  RA --> AW[await_decision - interrupt]
  AW -->|approved| AD[apply_decision]
  AW -->|rejected| AD
  AW -->|more_evidence| P
  AD --> FN[finalize]
  FN --> E([END completed])
  C -.budget exhausted.-> FN
```
Mapping to the brief: Request -> Input Validation -> Research Planning -> Evidence Collection -> Evidence Validation -> Product Evaluation -> Supplier Evaluation -> Margin Analysis -> Recommendation -> Human Approval -> Approved Product Readiness (apply_decision sets product `approved`; publication readiness is checked by FR-017 outside the graph).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/NODE_CATALOG.md](NODE_CATALOG.md)
- [12_LANGGRAPH/EDGE_AND_ROUTING_RULES.md](EDGE_AND_ROUTING_RULES.md)

## Related requirements

FR-008, FR-009, FR-010, FR-014, FR-016

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
