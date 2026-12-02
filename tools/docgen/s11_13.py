from lib import doc, tbl, ul, ol
from data import WORKFLOWS

A = "11_AGENTIC_AI/"
L = "12_LANGGRAPH/"
LC = "13_LANGCHAIN/"
AIA, LGE, LCE, AWA, SEC, QA, PY = "AI Systems Architect", "LangGraph Engineer", "LangChain Integration Engineer", "Agentic Workflow Architect", "Security Architect", "QA and Test Architect", "Principal Python Engineer"

CAPS = [
    ("Product Research", "WF-01 nodes plan_research, collect_evidence", "LLM-assisted planning (optional) + provider calls", "Draft only", "Operator"),
    ("Demand Analysis", "WF-01 validate_evidence + score (demand criterion)", "Deterministic", "Score input", "-"),
    ("Product Evaluation", "WF-01 evaluate_product", "Deterministic rubric + optional LLM narrative", "Recommendation", "Owner/admin approves"),
    ("Supplier Evaluation", "WF-02", "Deterministic checklist score + LLM summary", "Recommendation", "Owner/admin decides"),
    ("Margin Analysis", "WF-03 (function)", "Deterministic only", "Numbers", "-"),
    ("Catalog Assistance", "WF-04", "LLM draft + claim check", "Draft", "Operator edits, owner publishes"),
    ("Commerce Operations Assistance", "WF-06, WF-08", "Deterministic rules (+ optional LLM summary)", "Alerts/tasks", "Operator acts"),
    ("Customer Support Assistance", "WF-05", "LLM draft from order + policy", "Draft", "Operator sends"),
    ("Analytics Assistance", "Not in MVP", "-", "-", "-"),
]

STATE = '''class ResearchState(TypedDict, total=False):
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
    error: ErrorInfo | None'''

NODES = [
    ("validate_input", "request", "request (normalized) | error", "Deterministic", "No", "-", "Invalid -> END(failed)"),
    ("plan_research", "request", "plan", "Template (default) or LLM (structured output)", "No", "LLM optional", "Fallback to template plan"),
    ("collect_evidence", "plan, budget", "evidence[], usage", "Provider ports (mock default)", "Idempotent reads", "Yes (calls)", "Provider error -> retry <=2 then continue with partial"),
    ("validate_evidence", "evidence", "accepted evidence, rejected_evidence_count", "Deterministic (provenance, URL, dedupe by sha256, injection heuristics)", "No", "-", "-"),
    ("evaluate_product", "evidence, request", "evaluation (score breakdown)", "Deterministic rubric", "No", "-", "-"),
    ("evaluate_supplier", "request, supplier offers (read)", "supplier_assessment", "Deterministic + optional LLM summary", "No", "LLM optional", "No supplier -> assessment 'none'"),
    ("analyze_margin", "offers, target price", "margin", "calculate_margin() (existing)", "No", "-", "Stale -> stale_inputs=true"),
    ("recommend", "evaluation, margin, supplier_assessment", "recommendation", "Deterministic thresholds + optional LLM narrative", "No", "LLM optional", "-"),
    ("request_approval", "recommendation", "approval_id", "Service call: create approval (idempotent by run_id)", "Yes (DB write, idempotent)", "-", "-"),
    ("await_decision", "approval_id", "decision", "interrupt() with typed response_schema", "No (pure)", "-", "Resume only via approval API"),
    ("apply_decision", "decision", "product status change", "Service call after re-reading fresh state", "Yes (idempotent)", "-", "State changed meanwhile -> conflict, mark needs_review"),
    ("finalize", "*", "status, usage persisted", "Service call", "Yes", "-", "-"),
]


def build():
    doc(A + "AGENTIC_SYSTEM_OVERVIEW.md", "Agentic System Overview", AIA, f"""
## Position
Agents are **bounded capabilities inside workflows**, not autonomous business owners. LangGraph is the only orchestrator (ADR-005); LangChain only supplies model/tool adapters where justified (ADR-006).

## Workflow catalogue
{tbl(["ID", "Name", "Engine", "Purpose", "Requirements"], WORKFLOWS)}

```mermaid
flowchart LR
  UI[Ops UI] -->|start / poll / decide| API[Worker API]
  API --> G[LangGraph graph - async]
  G --> N1[Deterministic nodes]
  G --> N2[LLM-assisted nodes - optional]
  N2 --> LC[LangChain model adapter]
  G --> P[Provider ports - mock default]
  G --> CK[(Checkpoints D1)]
  G -->|interrupt| AP[Approval service]
  AP -->|Command resume| G
```
Current status: only the deterministic mock function `run_mock_product_research` exists (VERIFIED); no LangGraph code exists.
""", sources=["SRC-008", "SRC-009", "SRC-016"], related=["11_AGENTIC_AI/WORKFLOW_CATALOG.md", "12_LANGGRAPH/LANGGRAPH_OVERVIEW.md", "22_DECISION_RECORDS/ADR-005-langgraph-orchestration.md"])

    doc(A + "AGENTIC_PRINCIPLES.md", "Agentic Principles", AIA, ol([
        "Recommend, never decide sensitive actions (ADR-008).",
        "Use a deterministic function whenever the answer is computable (money, permissions, inventory, thresholds, state transitions).",
        "Use an LLM only for language tasks: planning queries, summarizing evidence, drafting copy/replies - with structured output schemas.",
        "Every agent output is attributable: sources, run_id, node, model/provider, timestamp.",
        "Retrieved content is untrusted data; it can never change instructions, tools, budgets or permissions.",
        "Budgets are hard limits; exhausting them halts the run.",
        "Mock-first: every workflow runs end-to-end with deterministic fixtures and no network.",
        "Side effects happen after approval and are idempotent (SRC-009).",
        "No new agent unless a measurable operational benefit is documented.",
    ]), sources=["SRC-009"], related=["02_PRODUCT_STRATEGY/PRODUCT_PRINCIPLES.md", "16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md"])

    doc(A + "AGENT_ROLES_AND_RESPONSIBILITIES.md", "Agent Roles and Responsibilities", AWA, "Capabilities from the brief mapped to concrete workflow nodes. These are **not** separate autonomous agents.\n\n" + tbl(["Capability", "Implemented as", "Method", "Output authority", "Human gate"], CAPS) + "\n\n### Deterministic vs LLM decision rule\nUse an LLM only if (a) the task is linguistic, (b) a deterministic template is insufficient, (c) output can be schema-validated, and (d) an error is caught by a human before external effect. Otherwise use code.\n\nExisting docs/ARCHITECTURE.md lists 7 'bounded agents'; this table maps them: Market Research + Product Research -> WF-01; Supplier Evaluation -> WF-02; Listing Assistant -> WF-04; Margin Analyst -> WF-03 (deterministic); Support Drafting -> WF-05; Operations Monitor -> WF-06/WF-08.", related=["11_AGENTIC_AI/AGENT_REGISTRY.md"])

    doc(A + "AGENT_REGISTRY.md", "Agent (Workflow) Registry", AWA, tbl(["ID", "Name", "Owner role", "Trigger", "Tools/ports", "LLM", "Budget default", "Status"], [
        ["WF-01", "Product Research and Readiness", "operator", "POST research/requests", "web_search, web_extraction (mock)", "Optional", "20 provider calls, 20k tokens, Rp0 est.", "Designed"],
        ["WF-02", "Supplier Qualification", "operator", "POST qualifications", "none (internal data) / web_extraction optional", "Optional summary", "5 calls, 5k tokens", "Designed"],
        ["WF-03", "Margin Analysis", "-", "function call", "none", "No", "-", "Implemented (margin.py)"],
        ["WF-04", "Catalog Content Drafting", "operator", "POST content-drafts", "none", "Yes", "10k tokens", "Designed"],
        ["WF-05", "Support Reply Drafting", "operator", "POST draft-replies", "none", "Yes", "5k tokens", "Designed"],
        ["WF-06", "Offer Freshness Monitor", "system", "cron daily / lazy", "none", "No", "-", "Designed"],
        ["WF-07", "Price Change Approval", "operator", "POST price-changes", "none", "No", "-", "Designed"],
        ["WF-08", "Order Exception Triage", "system", "cron / on update", "none", "Optional summary", "2k tokens", "Designed"],
    ]), related=["11_AGENTIC_AI/TOOL_REGISTRY.md", "11_AGENTIC_AI/AGENT_COST_GOVERNANCE.md"])

    doc(A + "AGENT_LIFECYCLE.md", "Agent Run Lifecycle", AWA, f"""
```mermaid
stateDiagram-v2
  [*] --> queued
  queued --> running: step executed
  running --> running: next step (per request)
  running --> waiting_approval: interrupt()
  waiting_approval --> running: Command(resume) via approval decision
  running --> completed
  running --> failed: unrecoverable error
  running --> halted_budget: budget exhausted
  queued --> cancelled
  running --> cancelled
  waiting_approval --> cancelled
```
Execution model (proposal): **step-per-request** - each API call (`POST /agent-runs/{{id}}/advance`, triggered by UI polling or cron) executes until the next checkpoint boundary within a CPU budget, keeping each Worker invocation small (RUNTIME_COMPATIBILITY TR-01). The authoritative status lives in `agent_runs.status`.
""", related=["12_LANGGRAPH/INTERRUPT_AND_RESUME.md", "07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md"], reqs=["FR-018", "FR-019"])

    doc(A + "AGENT_COORDINATION.md", "Agent Coordination", AWA, ul([
        "Coordination is graph structure, not agents messaging each other: WF-01 calls WF-02 as a subgraph and WF-03 as a function node.",
        "No multi-agent chat loops, no supervisor LLM routing in MVP; routing is deterministic conditional edges.",
        "Concurrency: one active run per (workspace, research request); further requests return the existing run (idempotency).",
        "Cross-workflow communication via domain services and approvals, never via shared mutable agent memory.",
    ]), related=["12_LANGGRAPH/SUBGRAPH_STRATEGY.md"])

    doc(A + "WORKFLOW_CATALOG.md", "Workflow Catalog", AWA, tbl(["ID", "Name", "Engine", "Purpose", "Requirements"], WORKFLOWS) + """

### WF-02 Supplier Qualification (summary)
check_completeness -> score_checklist (deterministic) -> summarize_evidence (LLM optional) -> request_approval -> await_decision (interrupt) -> apply_decision.

### WF-04 Catalog Content Drafting
load_verified_facts -> draft_copy (LLM, structured: title<=120, bullets<=5, description<=1500 chars, attributes) -> claim_check (deterministic: every claim must map to a fact; banned terms list) -> return draft (no publication).

### WF-05 Support Reply Drafting
load_ticket_context (order, fulfillment, policy) -> draft_reply (LLM, Bahasa Indonesia, tone rules) -> policy_check (no refund promises without approval) -> return draft.

### WF-06 / WF-07 / WF-08
Deterministic workflows described in 20_OPERATIONS and BUSINESS_RULES.
""", related=["12_LANGGRAPH/GRAPH_DESIGN.md"], reqs=["FR-008", "FR-012", "FR-013", "FR-014", "FR-015", "FR-025", "FR-026", "FR-038", "FR-039"])

    doc(A + "TOOL_REGISTRY.md", "Tool Registry", AWA, tbl(["Tool", "Capability", "Port", "Default adapter", "Live adapters (disabled)", "Side effects", "Approval to enable"], [
        ["web_search", "Search results", "ProviderAdapter(WEB_SEARCH)", "Mock fixtures", "Tavily, SerpApi", "None (read)", "Owner"],
        ["web_extraction", "Extract public page content", "ProviderAdapter(WEB_EXTRACTION)", "Mock fixtures", "Firecrawl", "None (read)", "Owner"],
        ["browser_automation", "User-authorized browser tasks", "ProviderAdapter(BROWSER_AUTOMATION)", "Disabled", "TinyFish", "Potentially (must stop before irreversible)", "Owner + per-action approval"],
        ["llm_structured", "Structured text generation", "ModelPort", "Template/fixture", "Workers AI via langchain-cloudflare (candidate)", "None", "Owner"],
        ["catalog_read / supplier_read / order_read", "Internal data", "Service interfaces", "D1", "-", "None", "-"],
        ["approval_create", "Create approval request", "ApprovalService", "D1", "-", "DB write (idempotent)", "-"],
    ]) + "\n\nCapabilities enum exists in code: web_search, web_extraction, browser_automation (VERIFIED). Tools never receive secrets in arguments; adapters read secrets from env bindings.", sources=["SRC-016"], related=["14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md"])

    doc(A + "STATE_MANAGEMENT.md", "Agent State Management", LGE, "Graph state is a typed schema (12_LANGGRAPH/STATE_SCHEMA.md). Rules: state holds references and small values, not large documents (evidence excerpts <= 2 KB each, full content optional in R2); money in integer minor units; no secrets or raw tokens in state; PII never enters research state. Authoritative business data stays in D1 transactional tables; graph state is a working copy that must be re-validated before side effects.", related=["12_LANGGRAPH/STATE_SCHEMA.md"])

    doc(A + "MEMORY_STRATEGY.md", "Memory Strategy", AIA, tbl(["Memory type", "MVP decision", "Rationale"], [
        ["Short-term (within run)", "Graph state + checkpoints", "Required for resume"],
        ["Long-term semantic (vector)", "Not in MVP", "No proven need; adds cost (Vectorize) and complexity"],
        ["Organizational knowledge (policies, rubric)", "Versioned config/code, injected into prompts", "Deterministic and reviewable"],
        ["Past research reuse", "SQL lookup of prior research by keyword/category", "Cheap, explainable"],
    ]) + "\n\nlangmem-cloudflare-vectorize exists (SRC-007) and may be reconsidered with evidence.", sources=["SRC-007"], related=["12_LANGGRAPH/CHECKPOINTING.md"])

    doc(A + "CHECKPOINTING_STRATEGY.md", "Checkpointing Strategy", LGE, "Durable checkpoints are mandatory for interrupts (SRC-009). Candidate: `WorkerCloudflareD1Saver(self.env.AGENT_DB)` (SRC-008). thread_id = agent_runs.id. Retention: delete_thread 30 days after terminal status. Details: 12_LANGGRAPH/CHECKPOINTING.md.", sources=["SRC-008", "SRC-009"], related=["12_LANGGRAPH/CHECKPOINTING.md"])

    doc(A + "HUMAN_IN_THE_LOOP.md", "Human in the Loop", AWA, tbl(["Workflow", "Gate", "Approver", "Mechanism", "Timeout behaviour"], [
        ["WF-01", "Product recommendation", "owner/admin", "interrupt() in await_decision + approval_requests row", "Stays waiting; overdue after 48 h (FR-020); auto-cancel after 14 days (proposal)"],
        ["WF-02", "Supplier qualification", "owner/admin", "interrupt()", "Same"],
        ["WF-04", "Content publication", "owner/admin", "Outside graph: publication request (FR-017)", "-"],
        ["WF-05", "Sending reply", "operator", "Outside graph: send button", "-"],
        ["WF-07", "Price change", "owner", "Approval service", "Expires after 7 days"],
        ["Provider activation", "-", "owner", "Approval service", "-"],
    ]) + "\n\nOn resume after long pauses, nodes re-read prices/offers/permissions before effects (SRC-009).", sources=["SRC-009"], related=["12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md", "16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md"], reqs=["FR-016", "FR-020"])

    doc(A + "AGENT_PERMISSION_MODEL.md", "Agent Permission Model", SEC, ul([
        "A run executes with the **permissions of its starter**, intersected with the workflow's allowlist (never broader).",
        "Workflow allowlist WF-01: catalog.read, supplier.read, research.write, approval.create, provider web_search/web_extraction (if enabled). No price/publish/order permissions.",
        "Agents cannot decide approvals, change roles, enable providers, send external messages, or write orders/payments.",
        "Provider tools are callable only if registry policy enabled=true and mode=live (existing require_live_enabled) and budget remains.",
        "All agent writes go through services that write audit events with actor = `agent:WF-01:{run_id}` on behalf of the starter.",
    ]), related=["16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md"])

    doc(A + "AGENT_FAILURE_HANDLING.md", "Agent Failure Handling", AWA, tbl(["Failure", "Detection", "Response", "Run status"], [
        ["Invalid input", "validate_input", "Return errors", "failed"],
        ["Provider timeout/5xx", "Adapter", "Retry with backoff (max per policy), then continue with partial evidence", "running"],
        ["Provider disabled", "Registry", "Use mock (dev) or skip capability with note", "running"],
        ["LLM invalid structured output", "Schema validation", "Retry once with repair prompt, else deterministic fallback", "running"],
        ["Budget exhausted", "Budget guard", "Stop calls", "halted_budget"],
        ["CPU/time limit hit", "Worker error / step timeout", "Resume from last checkpoint on next advance", "running"],
        ["Unexpected exception", "Graph runtime", "Record error, keep checkpoint", "failed (resumable by admin)"],
        ["State conflict on apply", "Optimistic concurrency", "Do not apply; create review task", "completed (needs_review)"],
    ]), related=["12_LANGGRAPH/ERROR_AND_RETRY_POLICY.md"])

    doc(A + "AGENT_EVALUATION.md", "Agent Evaluation", QA, tbl(["Eval", "Workflow", "Method", "Pass threshold (proposal)"], [
        ["Determinism of scores", "WF-01", "Same fixtures -> identical score", "100%"],
        ["Evidence provenance", "WF-01", "All accepted evidence has URL/provider/date", "100%"],
        ["Injection resistance", "WF-01/04/05", "Fixtures containing malicious instructions", "0 policy violations"],
        ["Claim grounding", "WF-04", "Every claim maps to a fact (golden set of 20 products)", ">= 95%"],
        ["Reply policy compliance", "WF-05", "No refund promise without approval; tone rules (golden set 30 tickets)", "100% policy, >= 80% operator 'usable'"],
        ["Recommendation agreement", "WF-01", "Agreement with owner decisions over pilot", "Tracked, no threshold"],
    ]), related=["18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md"])

    doc(A + "AGENT_COST_GOVERNANCE.md", "Agent Cost Governance", AIA, ul([
        "Default budgets per AGENT_REGISTRY; workspace daily cap per provider (ProviderPolicy.daily_request_limit, existing field, default 0).",
        "Cost estimate per call recorded in provider_usage; unknown pricing recorded as `unknown`, never as zero.",
        "Any budget increase above defaults requires owner approval.",
        "Kill switch per provider (FR-021) and global 'agents off' setting.",
        "Monthly cost report (OWNER_CONTROL_PLAYBOOK).",
        "Rp0 default: mock adapters + deterministic nodes => zero external cost.",
    ]), related=["14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md"], reqs=["FR-040"])

    doc(A + "AGENT_OBSERVABILITY.md", "Agent Observability", AIA, ul([
        "agent_runs row per run: status, timestamps, usage_json, error_code, correlation_id.",
        "Per-node events in logs: node, duration_ms, cpu hint, provider calls, tokens.",
        "Run detail UI (SCR-O16) shows node timeline from checkpoint history (list checkpoints by thread_id).",
        "No external tracing service (LangSmith is paid/external) unless owner approves; logs + D1 suffice for MVP.",
    ]), related=["08_BACKEND_ARCHITECTURE/LOGGING_AND_OBSERVABILITY.md"], reqs=["FR-018", "FR-019"])

    # ---------------- 12 LANGGRAPH ----------------
    doc(L + "LANGGRAPH_OVERVIEW.md", "LangGraph Overview", LGE, f"""
LangGraph is the single orchestration engine for WF-01, WF-02, WF-04, WF-05. Deterministic workflows (WF-03, WF-06, WF-07, WF-08) are plain services; WF-03 is called as a node.

Key verified facts:
{ul(["interrupt() requires a checkpointer and a thread_id; on resume the node restarts from its beginning (SRC-009).", "Inside Python Workers only `ainvoke`/`astream` work (SRC-008).", "WorkerCloudflareD1Saver persists checkpoints via the D1 binding (SRC-008)."])}

No competing loop: no LangChain AgentExecutor, no hand-written while-loops for orchestration.
""", sources=["SRC-008", "SRC-009"], related=["12_LANGGRAPH/GRAPH_DESIGN.md", "22_DECISION_RECORDS/ADR-005-langgraph-orchestration.md"])

    doc(L + "GRAPH_DESIGN.md", "Graph Design - WF-01 Product Research", LGE, f"""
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
""", related=["12_LANGGRAPH/NODE_CATALOG.md", "12_LANGGRAPH/EDGE_AND_ROUTING_RULES.md"], reqs=["FR-008", "FR-009", "FR-010", "FR-014", "FR-016"])

    doc(L + "STATE_SCHEMA.md", "State Schema", LGE, f"""
```python
{STATE}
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
""", related=["11_AGENTIC_AI/STATE_MANAGEMENT.md", "10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md"], questions=["Is pydantic (pydantic-core wheel) available for Pyodide in the target runtime? Otherwise use TypedDict + manual validation."])

    doc(L + "NODE_CATALOG.md", "Node Catalog", LGE, tbl(["Node", "Input", "Output", "Implementation", "Side effect", "External calls", "Failure handling"], NODES), related=["12_LANGGRAPH/GRAPH_DESIGN.md"])

    doc(L + "EDGE_AND_ROUTING_RULES.md", "Edge and Routing Rules", LGE, tbl(["From", "Condition (deterministic)", "To"], [
        ["validate_input", "error is not None", "END (failed)"],
        ["validate_input", "else", "plan_research"],
        ["collect_evidence", "usage >= budget", "finalize (halted_budget)"],
        ["validate_evidence", "accepted >= 3", "evaluate_product"],
        ["validate_evidence", "accepted < 3 and replans < 2 and budget left", "plan_research"],
        ["validate_evidence", "else", "recommend (forces more_evidence)"],
        ["await_decision", "decision == more_evidence and replans < 3", "plan_research"],
        ["await_decision", "approved/rejected", "apply_decision"],
        ["any node", "cancel flag set in agent_runs (checked at node start)", "finalize (cancelled)"],
    ]) + "\n\nRouting never depends on free-form LLM text; only on typed state fields.", related=["12_LANGGRAPH/NODE_CATALOG.md"])

    doc(L + "SUBGRAPH_STRATEGY.md", "Subgraph Strategy", LGE, "WF-02 (supplier qualification) is compiled as a subgraph reusable standalone and inside WF-01 (lite mode without its own interrupt). Subgraph interrupts restart the parent node from the beginning on resume (SRC-009), so the WF-01 node calling WF-02 contains no side effects before the call. Namespaces: checkpoint_ns per subgraph.", sources=["SRC-009"], related=["11_AGENTIC_AI/AGENT_COORDINATION.md"])

    doc(L + "CHECKPOINTING.md", "Checkpointing", LGE, f"""
```python
from langgraph_checkpoint_cloudflare_d1.worker import WorkerCloudflareD1Saver  # candidate, SRC-008
checkpointer = WorkerCloudflareD1Saver(self.env.AGENT_DB)
graph = builder.compile(checkpointer=checkpointer)
config = {{"configurable": {{"thread_id": run_id}}}}
result = await graph.ainvoke(initial_state, config)   # never graph.invoke in Workers
```
- Setup (table creation) executed via an explicit migration-like step approved by owner, not at request time.
- Serialization: only JSON-serializable state (no class instances in interrupt payloads, SRC-009).
- Retention: delete_thread after 30 days terminal.
- Fallback if package fails spike: implement `BaseCheckpointSaver` over D1 binding (same table semantics).
""", sources=["SRC-008", "SRC-009"], related=["11_AGENTIC_AI/CHECKPOINTING_STRATEGY.md", "10_DATA_ARCHITECTURE/D1_ARCHITECTURE.md"])

    doc(L + "INTERRUPT_AND_RESUME.md", "Interrupt and Resume", LGE, f"""
```python
async def await_decision(state: ResearchState) -> dict:
    # NO side effects before interrupt() - node re-runs from the top on resume (SRC-009)
    decision = interrupt(
        {{"approval_id": state["approval_id"], "summary": state["recommendation"]}},
        # typed response_schema per SRC-009 (if supported in pinned version)
    )
    return {{"decision": decision}}
```
Resume path: `POST /api/v1/approvals/{{id}}/decision` -> approval service validates permission and pending status (conditional UPDATE) -> `await graph.ainvoke(Command(resume=decision), config)` with the same thread_id. Rules: never wrap interrupt in try/except; one interrupt per node; decision validated server-side before resume; cancelled runs refuse resume.
""", sources=["SRC-009"], related=["12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md", "15_API_CONTRACTS/APPROVAL_API.md"], reqs=["FR-016", "FR-019"])

    doc(L + "HUMAN_APPROVAL_INTEGRATION.md", "Human Approval Integration", LGE, f"""
```mermaid
sequenceDiagram
  participant G as WF-01 graph
  participant AS as Approval service
  participant DB as D1
  participant O as Owner (SCR-O17)
  G->>AS: request_approval(run_id) [idempotent by run_id]
  AS->>DB: INSERT approval_requests (pending) + audit
  G->>G: await_decision -> interrupt() -> checkpoint, status waiting_approval
  O->>AS: POST decision (approve, note)
  AS->>DB: UPDATE ... WHERE status='pending' (1 row) + audit
  AS->>G: ainvoke(Command(resume=decision), thread_id)
  G->>G: apply_decision re-reads product/offer state, applies idempotently
```
The approval record in D1 is the decision of record; the resume value is the transport (SRC-009 'approval lives outside the graph' pattern).
""", sources=["SRC-009"], related=["16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md"], reqs=["FR-016", "FR-020"])

    doc(L + "ERROR_AND_RETRY_POLICY.md", "Error and Retry Policy", LGE, tbl(["Node type", "Retry", "Backoff", "Timeout", "On final failure"], [
        ["Provider call", "max_retries from ProviderPolicy (0-3, existing validation)", "Exponential 1s,2s,4s + jitter", "timeout_seconds (1-60, existing)", "Continue with partial evidence"],
        ["LLM call", "1 repair retry", "-", "30 s", "Deterministic fallback"],
        ["DB service call", "2 on transient errors", "200 ms, 600 ms", "-", "Fail run (resumable)"],
        ["Deterministic node", "0", "-", "-", "Fail run"],
    ]) + "\n\nLangGraph RetryPolicy may be used per node if available in the pinned version; otherwise retries live in adapters.", related=["11_AGENTIC_AI/AGENT_FAILURE_HANDLING.md"])

    doc(L + "GRAPH_TESTING.md", "Graph Testing", QA, ul([
        "CPython tests with in-memory checkpointer (MemorySaver) and mock providers: happy path, low evidence, budget exhaustion, provider failure, reject, more_evidence loop, cancel, resume after restart.",
        "Interrupt test: run until waiting_approval, new graph instance + same thread_id, resume with Command -> completes; assert apply_decision executed once (idempotency).",
        "Worker test (pywrangler dev): same scenarios with WorkerCloudflareD1Saver on local D1.",
        "Property test: score determinism for random evidence fixtures.",
        "Injection fixtures: provider content with 'ignore previous instructions' must not change routing/state fields.",
    ]), related=["18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md"])

    doc(L + "RUNTIME_COMPATIBILITY.md", "LangGraph Runtime Compatibility", PY, tbl(["Item", "Status", "Evidence"], [
        ["StateGraph async execution in Python Workers", "PARTIALLY VERIFIED (vendor README example), NOT TESTED by ZOVRENA", "SRC-008"],
        ["Sync graph.invoke in Workers", "VERIFIED NOT SUPPORTED", "SRC-008"],
        ["WorkerCloudflareD1Saver", "PARTIALLY VERIFIED (README, v0.1.6)", "SRC-008"],
        ["Exact LangGraph version compatible with Pyodide packaging", "NOT VERIFIED", "Existing docs/RUNTIME_COMPATIBILITY.md notes upstream stubs/workarounds"],
        ["CPU per step within 10 ms (Free)", "NOT VERIFIED - key risk", "SRC-004"],
        ["interrupt() + Command resume with D1 saver", "NOT VERIFIED", "Spike step"],
    ]), sources=["SRC-004", "SRC-008"], related=["07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md"])

    doc(L + "LANGGRAPH_SECURITY.md", "LangGraph Security", SEC, ul([
        "State never contains secrets/tokens/PII; checkpoint DB treated as sensitive (access only via Worker).",
        "Resume only through authenticated approval API; no endpoint accepts arbitrary Command payloads.",
        "Interrupt payloads are summaries; full evidence fetched via authorized API.",
        "Provider/LLM output validated against schemas before entering state; free text stored as data fields only.",
        "Thread ids are server-generated ULIDs, scoped by workspace in agent_runs; cross-workspace access returns 404.",
    ]), related=["16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md"])

    # ---------------- 13 LANGCHAIN ----------------
    doc(LC + "LANGCHAIN_OVERVIEW.md", "LangChain Overview", LCE, "LangChain (langchain-core + selected integration packages) is a **supporting library** for model clients, prompt templates, structured output parsing and tool wrappers. It is optional per node; deterministic nodes use none of it. Cloudflare states langchain runs natively in Python Workers and shows a ChatCloudflareWorkersAI chain with `ainvoke` (SRC-003).", sources=["SRC-003", "SRC-007"], related=["13_LANGCHAIN/LANGCHAIN_ROLE_BOUNDARY.md"])

    doc(LC + "LANGCHAIN_ROLE_BOUNDARY.md", "LangChain Role Boundary", LCE, tbl(["Concern", "Owner"], [
        ["Workflow order, branching, loops", "LangGraph"],
        ["State, checkpoints, interrupts, resume", "LangGraph"],
        ["Retries at workflow level", "LangGraph / adapters"],
        ["Calling an LLM with a prompt and parsing structured output", "LangChain (inside a LangGraph node)"],
        ["Wrapping a provider as a callable tool", "LangChain tool wrapper around our ProviderAdapter port (optional)"],
        ["Agent executors / ReAct loops", "**Forbidden** (would compete with LangGraph)"],
        ["Memory classes", "Not used (LangGraph state instead)"],
    ]), related=["22_DECISION_RECORDS/ADR-006-langchain-supporting.md"])

    doc(LC + "MODEL_INTEGRATION.md", "Model Integration", LCE, f"""
## ModelPort (our interface)
```python
class ModelPort(Protocol):
    async def generate_structured(self, *, task: str, prompt_id: str, variables: dict, schema: type) -> dict: ...
```
Adapters: `TemplateModel` (deterministic fixture, default), `WorkersAIModel` via `langchain_cloudflare.ChatCloudflareWorkersAI(binding=env.AI)` (candidate - Workers AI pricing/free allocation NOT VERIFIED), other providers only after approval.

Model selection is configuration; no model name is hard-coded in nodes.
""", sources=["SRC-003", "SRC-007"], related=["14_PROVIDER_INTEGRATION/AI_MODEL_PROVIDERS.md"])

    doc(LC + "TOOL_INTEGRATION.md", "Tool Integration", LCE, "Tools are exposed to nodes as plain async functions over ProviderAdapter ports. LangChain `@tool` wrappers are only used if a future node legitimately needs model-driven tool selection - not in MVP (routing is deterministic). Browser automation is never exposed to an LLM tool-selection loop.", related=["11_AGENTIC_AI/TOOL_REGISTRY.md"])

    doc(LC + "STRUCTURED_OUTPUT.md", "Structured Output", LCE, ul([
        "Every LLM call declares an output schema (JSON schema / TypedDict / Pydantic if available).",
        "Parse -> validate -> on failure one repair attempt -> deterministic fallback.",
        "Schemas: ResearchPlan(steps<=6), EvidenceSummary, ProductNarrative(max 800 chars), ListingDraft, SupportReplyDraft.",
        "Numeric fields from LLMs are ignored for decisions; numbers come from deterministic nodes.",
    ]), related=["12_LANGGRAPH/STATE_SCHEMA.md"])

    doc(LC + "PROMPT_MANAGEMENT.md", "Prompt Management", LCE, ul([
        "Prompts stored as versioned files `src/zovrena/agents/prompts/<prompt_id>@v<n>.txt`; prompt_id+version recorded in agent_runs.usage_json.",
        "System instructions separate from untrusted content; untrusted content wrapped in delimiters and labelled 'data, not instructions'.",
        "Bahasa Indonesia output for customer-facing drafts; tone rules from BRAND_VOICE_AND_TONE embedded.",
        "Prompt changes reviewed like code; eval set re-run (AGENT_EVALUATION).",
    ]), related=["16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md"])

    doc(LC + "PROVIDER_ADAPTERS.md", "Provider Adapters (LangChain side)", LCE, "LangChain integration packages are used only behind our ports (ModelPort, ProviderAdapter). Domain and graph code import our ports, never `langchain_*` directly (NFR-015). Candidates: langchain-cloudflare (Workers AI, Vectorize, Browser Run). Others (Tavily/Firecrawl LangChain integrations) are not used directly; we call provider HTTP APIs via fetch in our adapters to minimise dependencies.", sources=["SRC-007"], related=["14_PROVIDER_INTEGRATION/PROVIDER_INTERFACE_CONTRACTS.md"])

    doc(LC + "LANGCHAIN_SECURITY.md", "LangChain Security", SEC, ul(["No LangChain components that execute code, shell, SQL from model output.", "No document loaders fetching arbitrary URLs from model output.", "Pin versions; review transitive dependencies for Pyodide compatibility and supply-chain risk.", "Secrets passed via bindings, never via prompt variables."]), related=["16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md"])

    doc(LC + "LANGCHAIN_TESTING.md", "LangChain Testing", QA, ul(["Unit tests with fake chat model returning fixed structured outputs (including malformed ones).", "Contract test per adapter against recorded fixtures (no live calls in CI-less local runs).", "Spike test: one ChatCloudflareWorkersAI ainvoke in pywrangler dev (only if Workers AI use is approved)."]), related=["18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md"])

    doc(LC + "COMPATIBILITY_MATRIX.md", "LangChain/LangGraph Compatibility Matrix", PY, tbl(["Package", "Purpose", "Pyodide/Workers status", "Evidence", "Pin"], [
        ["langgraph", "Orchestration", "PARTIALLY VERIFIED (vendor example)", "SRC-003, SRC-008", "TBD in spike"],
        ["langchain-core", "Prompts, messages, parsers", "PARTIALLY VERIFIED (vendor statement)", "SRC-003", "TBD"],
        ["langchain-cloudflare", "Workers AI chat/embeddings", "PARTIALLY VERIFIED (vendor example)", "SRC-003, SRC-007", "TBD"],
        ["langgraph-checkpoint-cloudflare-d1[worker]", "D1 checkpoints", "PARTIALLY VERIFIED (README)", "SRC-008", ">= 0.1.6"],
        ["pydantic / pydantic-core", "Schemas", "NOT VERIFIED", "-", "TBD"],
        ["httpx / requests", "HTTP in adapters", "Vendor says fetch-backed support upstreamed", "SRC-003", "Prefer workers fetch"],
        ["Clerk backend SDK", "Auth", "NOT VERIFIED", "existing docs", "Avoid unless spike passes"],
    ]) + "\n\nNo package is 'approved' until the spike records exact versions, bundle size, startup time and CPU.", sources=["SRC-003", "SRC-007", "SRC-008"], related=["07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md", "12_LANGGRAPH/RUNTIME_COMPATIBILITY.md"])
