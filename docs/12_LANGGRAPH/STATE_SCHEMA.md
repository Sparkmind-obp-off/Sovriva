# State Schema

| Field | Value |
|---|---|
| Document ID | ZOV-12-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```python
class ResearchState(TypedDict, total=False):
    # identity & control
    run_id: str                 # == thread_id
    workspace_id: str
    requested_by: str
    correlation_id: str
    budget: Budget              # max_provider_calls, max_llm_tokens, max_cost_minor
    usage: Usage                # provider_calls, llm_tokens, est_cost_minor
    # input
    request: ResearchRequest    # keyword, category_id, price_min_minor, price_max_minor, constraints[]
    # working data
    plan: list[PlanStep]        # query, provider_capability, purpose
    evidence: Annotated[list[Evidence], operator.add]
    rejected_evidence_count: int
    evaluation: ScoreBreakdown | None
    supplier_assessment: SupplierAssessment | None
    margin: MarginResult | None   # integer minor units, stale_inputs flag
    recommendation: Recommendation | None  # approve | more_evidence | reject + narrative
    # human-in-the-loop
    approval_id: str | None
    decision: Decision | None   # approved | rejected | more_evidence, note, decided_by
    # outcome
    status: Literal["running","waiting_approval","completed","failed","cancelled","halted_budget"]
    error: ErrorInfo | None
```
Supporting types (TypedDict or Pydantic, finalised in spike for Pyodide availability of pydantic-core - NOT VERIFIED):
```python
class Evidence(TypedDict):
    id: str; provider_id: str; source_url: str; retrieved_at: str
    evidence_type: Literal["demand_signal","price_point","competitor","supplier_fact","compliance","review_theme"]
    excerpt: str            # <= 2 KB, treated as untrusted data
    excerpt_sha256: str; confidence: Literal["low","medium","high"]

class Decision(TypedDict):
    decision: Literal["approved","rejected","more_evidence"]; note: str; decided_by: str; approval_id: str
```
Reducer: `evidence` uses list concatenation (operator.add) so re-planning appends; dedupe happens in validate_evidence by sha256.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/STATE_MANAGEMENT.md](../11_AGENTIC_AI/STATE_MANAGEMENT.md)
- [10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md](../10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Is pydantic (pydantic-core wheel) available for Pyodide in the target runtime? Otherwise use TypedDict + manual validation.
