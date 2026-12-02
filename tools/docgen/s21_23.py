from lib import doc, tbl, ul, ol
from data import FRS, ac_index, tc_for

RM = "21_ROADMAP/"
AD = "22_DECISION_RECORDS/"
IH = "23_IMPLEMENTATION_HANDOFF/"
CPO, CTA, PM, WRITER, QA = "Chief Product Officer", "Chief Technology Architect", "Product Manager", "Technical Writer", "QA and Test Architect"

PHASES = [
    ("P0 Discovery", "Repo audit, market desk research, owner constraints", "Documentation v1.0 (this)", "Done (this phase)", "-"),
    ("P1 Definition", "PRD, requirements, personas (hypothesis)", "05_PRODUCT_REQUIREMENTS", "Done as draft; owner review pending", "P0"),
    ("P2 Design", "UX/UI specs, design system proposal", "06_UX_UI_DESIGN", "Done as draft", "P1"),
    ("P3 Architecture validation", "Runtime spike (LangGraph, D1 saver, Clerk verifier, CPU)", "Spike report + ADR updates", "NOT STARTED - blocking", "Owner approval of blueprint"),
    ("P4 Foundation implementation", "Router, auth, authz, D1 repos, audit, idempotency, migration 0002", "MVP-1 foundation", "Not started", "P3"),
    ("P5 MVP implementation", "MVP-1 Ops core, then MVP-2 storefront read", "MVP-1, MVP-2", "Not started", "P4"),
    ("P6 Integration", "Approved providers (one at a time), payment sandbox", "Adapters behind flags", "Not started", "P5 + approvals"),
    ("P7 Testing", "Full test pyramid, E2E, accessibility, security", "Quality gate evidence", "Not started", "P5/P6"),
    ("P8 Pilot", "1-2 categories, <= 20 SKUs, real orders", "Pilot learnings", "Not started", "P7 + GO_LIVE_READINESS"),
    ("P9 Production readiness", "Legal, payment KYC, support, incident drills", "Signed readiness", "Not started", "P8 partial"),
    ("P10 Business launch", "Public launch and acquisition", "Launch", "Not started", "P9"),
]

ADRS = [
    ("ADR-001-brand-identity.md", "ADR-001 Brand identity and parent relationship", "Accepted (owner-locked 2026-12-02)",
     "Project previously used the working name SOVRIVA; owner selected ZOVRENA under VORLANT with domain zovrena.biz.id (existing docs/BRAND_IDENTITY.md).",
     "Use ZOVRENA everywhere; VORLANT is parent/endorser; SOVRIVA retired.", "Keep SOVRIVA (rejected by owner); VORLANT as master brand (rejected: risk propagation).",
     "Consistent identifiers; leftover 'SOVRIVA' comment in migration 0001 must be fixed.", "Trademark conflict (screening is not legal clearance).", "Grep repo for SOVRIVA = only the known migration comment.", "Owner (done)."),
    ("ADR-002-commerce-first.md", "ADR-002 Commerce-first business direction", "Accepted (direction) / Proposed (starting model)",
     "ZOVRENA is a physical-goods business; software is internal.", "Software is internal infrastructure, not sold. Starting model proposed: local supplier-fulfilled, marketplace-first + owned storefront; hybrid later.",
     "SaaS-first (rejected by owner); inventory-first (violates Rp0); cross-border dropship (regulatory/lead-time risk).", "Lower margins initially; supplier dependency; fast learning at Rp0.", "Supplier quality; marketplace dependency.", "Pilot PFO and refund metrics.", "Owner approval of starting model required."),
    ("ADR-003-python-first.md", "ADR-003 Python-first architecture", "Accepted (owner-locked)",
     "Owner directs Python-first; LangGraph ecosystem is Python-native.", "Backend, domain, graphs in Python on Python Workers.", "TypeScript Workers (platform default, stronger tooling) - rejected as primary; may be used for frontend/BFF.",
     "Pyodide package constraints; frontend may still need JS.", "Package incompatibility (TR-02).", "Spike passes with pinned deps.", "Owner (done)."),
    ("ADR-004-cloudflare-first.md", "ADR-004 Cloudflare-first infrastructure", "Accepted (owner-locked)",
     "Rp0, no VPS, edge hosting.", "Workers + D1 + R2 on owner's Cloudflare account; manual Wrangler deployment (BYOK).", "VPS (prohibited), other serverless clouds.",
     "Free-plan limits (10 ms CPU, D1 daily limits) shape design.", "Hitting limits; vendor lock-in.", "Quota monitoring; spike CPU measurements.", "Owner (done); each deployment separately approved."),
    ("ADR-005-langgraph-orchestration.md", "ADR-005 LangGraph as primary orchestration", "Accepted (direction) / Proposed (runtime placement)",
     "Need durable, interruptible workflows with human approval.", "LangGraph is the single orchestrator; async-only in Workers; D1 checkpoints. Runtime placement (Worker Free plan vs alternatives) decided after spike.", "Custom state machine only; LangChain agents; hosted LangGraph Platform (paid).",
     "Requires checkpointer; idempotent side effects.", "CPU/startup limits (TR-01).", "Spike: ainvoke + interrupt + resume with WorkerCloudflareD1Saver within limits.", "Owner approval of spike results and of any paid fallback."),
    ("ADR-006-langchain-supporting.md", "ADR-006 LangChain as supporting integration layer", "Accepted (direction)",
     "Avoid two orchestration runtimes.", "LangChain used only inside LangGraph nodes for model/tool adapters and structured output.", "No LangChain at all (possible; keep optional); LangChain agents (rejected).",
     "Smaller dependency surface if used sparingly.", "Version drift with LangGraph.", "Import-lint: no AgentExecutor usage.", "Owner."),
    ("ADR-007-d1-database.md", "ADR-007 D1 database direction", "Proposed",
     "Need relational, Cloudflare-native, free-tier storage.", "D1 for transactional data (zovrena-core) and a separate D1 for agent checkpoints.", "Hyperdrive + external Postgres (cost, external dependency); KV (not relational).",
     "SQLite semantics; 500 MB/DB on Free; daily limits.", "Limits enforcement since 2026-09-01.", "Schema tests; quota monitoring.", "Owner approval before creating databases."),
    ("ADR-008-human-approval.md", "ADR-008 Human approval policy", "Accepted (owner-locked)",
     "Sensitive actions must remain human-accountable.", "Approval required for actions in 16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md; agents recommend only.", "Autonomous agents with thresholds (rejected).",
     "Approval queue may become a bottleneck.", "Owner fatigue.", "100% sensitive actions have approval records (audit test).", "Owner (done)."),
    ("ADR-009-rp0-first.md", "ADR-009 Rp0-first resource policy", "Accepted (owner-locked)",
     "Owner prohibits paid resources without approval.", "Free tiers and mocks by default; any spend needs explicit approval with cap.", "Paid plans for convenience (rejected).",
     "Design must respect free limits.", "Unknown pricing mistaken as free.", "Cost report shows Rp0 unapproved spend.", "Owner (done)."),
    ("ADR-010-modular-monolith.md", "ADR-010 Modular monolith vs distributed", "Proposed",
     "Small team, single Worker exists.", "One Worker, strict modules; split via service bindings only with measured need.", "Microservices per domain (premature).",
     "Simpler deploys; must watch bundle/startup.", "Worker size/startup growth.", "Bundle size + startup recorded each release.", "Owner."),
    ("ADR-011-experience-separation.md", "ADR-011 Customer and operator experience separation", "Proposed",
     "Store and ops have different users, risks and UX needs.", "Separate surfaces (store vs ops), route groups, design density, and preferably origins.", "Single combined app (mixing risk, CSP complexity).",
     "Two frontends to maintain.", "Inconsistent design.", "Shared tokens; separate CSP.", "Owner."),
    ("ADR-012-provider-abstraction.md", "ADR-012 Provider abstraction and mock-first integration", "Accepted (implemented in code)",
     "Avoid provider lock-in and accidental spend.", "Ports/adapters; default-deny registry; mock adapters; live requires enabled+live+approval (existing contracts.py/registry.py).", "Direct SDK use in domain (rejected).",
     "Slight indirection.", "Mocks diverge from real APIs.", "Contract tests with recorded fixtures.", "Owner (done for policy)."),
]


def build():
    doc(RM + "PRODUCT_ROADMAP.md", "Product Roadmap", CPO, tbl(["Phase", "Focus", "Deliverable", "Status", "Depends on"], PHASES) + "\n\nSoftware deployment does not mean business readiness: Pilot requires supplier, legal, payment and support readiness (GO_LIVE_READINESS).", related=["21_ROADMAP/PHASE_DEPENDENCIES.md", "21_ROADMAP/MVP_ROADMAP.md"])

    doc(RM + "TECHNICAL_ROADMAP.md", "Technical Roadmap", CTA, tbl(["Step", "Work", "Exit criteria"], [
        ["T1 Spike", "pywrangler dev of existing entry; LangGraph ainvoke; D1 saver; interrupt/resume; Clerk verifier via Web Crypto; CPU/startup/bundle measurement", "Spike report; ADR-005/007 updated"],
        ["T2 Foundation", "Router, error model, correlation id, auth middleware, authz matrix, idempotency, audit writer, migration 0002", "Foundation tests pass"],
        ["T3 Catalog & suppliers", "Modules + APIs + Ops screens", "FR-005/006/011/013 ACs"],
        ["T4 Research & approvals", "WF-01 graph (mock), approval API, run monitor", "FR-008..010, 016, 018-020 ACs"],
        ["T5 Pricing & providers", "Margin API, price change, provider registry API, kill switch, budgets", "FR-014/015/021/040 ACs"],
        ["T6 Storefront read", "Store templates, media, search, cart", "MVP-2 ACs"],
        ["T7 Transactions", "Checkout, payment sandbox, orders, fulfillment, support, returns", "Pilot ACs"],
    ]), related=["23_IMPLEMENTATION_HANDOFF/BACKEND_IMPLEMENTATION_PLAN.md"])

    doc(RM + "MVP_ROADMAP.md", "MVP Roadmap", PM, f"""
Aligns with existing `docs/ROADMAP.md` phases (0-6) and maps them:
{tbl(["Existing ROADMAP phase", "Blueprint phase/release"], [
    ["Phase 0 Repository and architecture foundation", "P0 + this documentation (threat model now in 16_SECURITY_GOVERNANCE)"],
    ["Phase 1 Runtime and identity spike", "P3 / T1"],
    ["Phase 2 Commerce foundation", "P4 / T2-T3"],
    ["Phase 3 First agentic vertical slice", "MVP-1 / T4"],
    ["Phase 4 Provider adapters", "P6 / T5 (adapters gated by approvals)"],
    ["Phase 5 Commerce launch readiness", "MVP-2 + Pilot / T6-T7 + GO_LIVE_READINESS"],
    ["Phase 6 Expansion", "After Pilot"],
])}
""", related=["02_PRODUCT_STRATEGY/MVP_DEFINITION.md"])

    doc(RM + "PHASE_DEPENDENCIES.md", "Phase Dependencies", PM, "```mermaid\nflowchart LR\n  A[Owner approves blueprint] --> B[P3 Runtime spike]\n  B --> C[P4 Foundation]\n  C --> D[MVP-1 Ops core]\n  D --> E[MVP-2 Storefront read]\n  E --> F[Pilot transactions]\n  G[Category research + supplier qualification] --> F\n  H[Legal review] --> F\n  I[Payment provider approval + KYC] --> F\n  J[Clerk instance by owner] --> C\n  K[Cloudflare D1/R2 creation approval] --> C\n```", related=["21_ROADMAP/RISKS_AND_BLOCKERS.md"])

    doc(RM + "IMPLEMENTATION_SEQUENCE.md", "Implementation Sequence", CTA, ol(["Fix migration 0001 header comment (before first application).", "Runtime spike (T1) - record results.", "HTTP foundation + error model.", "Auth verifier + authorization + /me.", "Migration 0002 (local only until approved).", "Workspaces/members/settings.", "Categories, products, suppliers, offers.", "Margin API + price change approvals.", "Approvals service + queue API.", "WF-01 LangGraph with mock providers + agent run APIs.", "Provider registry API + kill switch + budgets.", "Ops SPA screens in the order of UF-01, UF-02, UF-03, UF-04.", "Storefront read + media.", "Pilot transaction features."]), related=["23_IMPLEMENTATION_HANDOFF/ENGINEERING_HANDOFF.md"])

    doc(RM + "RISKS_AND_BLOCKERS.md", "Risks and Blockers", PM, tbl(["ID", "Blocker", "Blocks", "Owner action"], [
        ["BL-01", "Blueprint not yet approved", "All implementation", "Review and approve/annotate"],
        ["BL-02", "Runtime spike not executed (TR-01/TR-02)", "LangGraph in Workers", "Authorize spike"],
        ["BL-03", "Clerk instance/keys not provided", "Auth", "Create Clerk app, provide keys via secrets"],
        ["BL-04", "D1/R2 resources not created", "Persistence", "Approve resource creation"],
        ["BL-05", "Categories not selected", "Pilot", "Approve desk research + interviews"],
        ["BL-06", "Legal entity / KYC unknown", "Payments", "Confirm entity"],
        ["BL-07", "Legal review not done", "Pilot", "Decide on legal advisor (may be paid)"],
    ]) + "\n\nSee also BUSINESS_RISK_REGISTER and TECHNICAL_RISK_REGISTER.", related=["01_BRAND_BUSINESS/BUSINESS_RISK_REGISTER.md", "07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md"])

    doc(RM + "GO_LIVE_READINESS.md", "Go-Live Readiness Checklist", CPO, tbl(["Area", "Criterion", "Status"], [
        ["Product", ">= 10 approved SKUs with fresh offers and real photos", "Not started"],
        ["Suppliers", "Each SKU: qualified supplier + backup identified", "Not started"],
        ["Legal", "Business entity, PMSE obligations reviewed, consumer policies, privacy notice (UU PDP)", "Not started"],
        ["Payments", "Provider approved, KYC done, sandbox E2E passed, refund procedure", "Not started"],
        ["Fulfillment", "Order forwarding SOP, AWB SLA, exception SOP", "Draft (20_OPERATIONS)"],
        ["Support", "Channels live, SLA published, templates", "Draft"],
        ["Software", "Pilot release gate passed", "Not started"],
        ["Security", "Threat model mitigations implemented; secrets set; backups tested", "Not started"],
        ["Analytics", "PFO and funnel measurable", "Not started"],
        ["Owner sign-off", "Written approval", "Not started"],
    ]), related=["05_PRODUCT_REQUIREMENTS/RELEASE_CRITERIA.md"])

    # ---------------- ADR ----------------
    doc(AD + "ADR_TEMPLATE.md", "ADR Template", CTA, """
```markdown
# ADR-NNN Title
- Status: Proposed | Accepted | Superseded by ADR-XXX | Rejected
- Date: YYYY-MM-DD
## Context
## Decision
## Alternatives considered
## Consequences
## Risks
## Verification requirements
## Approval requirements
```
Unresolved decisions stay **Proposed**; only owner-locked or owner-approved decisions are **Accepted**.
""", related=["07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md"])

    for fname, title, status, ctx, dec, alt, cons, risk, ver, appr in ADRS:
        doc(AD + fname, title, CTA, tbl(["Section", "Content"], [
            ["Status", status], ["Context", ctx], ["Decision", dec], ["Alternatives", alt], ["Consequences", cons],
            ["Risks", risk], ["Verification requirements", ver], ["Approval requirements", appr]]),
            status=status, approval=("Owner-locked" if "owner-locked" in status.lower() or "implemented" in status.lower() else "Pending owner review"),
            sources=(["SRC-016"] + (["SRC-004", "SRC-008", "SRC-009"] if "005" in fname else []) + (["SRC-005"] if "007" in fname else []) + (["SRC-019"] if "001" in fname else [])),
            related=["07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md", "22_DECISION_RECORDS/ADR_TEMPLATE.md"])

    # ---------------- HANDOFF ----------------
    doc(IH + "ENGINEERING_HANDOFF.md", "Engineering Handoff", CTA, f"""
## State of the repository at handoff (commit 6db89b6 + this documentation)
- Implemented & tested: Worker health/meta entry, margin calculator, mock research function, provider contracts/registry (default-off), fail-closed auth boundary, migration 0001 + schema tests (15 tests pass).
- Not implemented: everything else in 05_PRODUCT_REQUIREMENTS.

## Read order
1. docs/ZOVRENA_MASTER_BLUEPRINT.md
2. 22_DECISION_RECORDS (all ADRs; only Accepted ones are binding)
3. 05_PRODUCT_REQUIREMENTS (PRD, FRs, ACs, business rules)
4. 07-10 architecture docs
5. 11-13 agentic docs
6. 15 API contracts, 16 security, 18 testing
7. This folder's plans

## Non-negotiables
Rp0-first, human approvals, no CI/CD, manual owner-approved deployment, no secrets in repo, async-only LangGraph in Workers, mock-first providers.
""", related=["23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_MASTER_PROMPT.md"])

    doc(IH + "IMPLEMENTATION_MASTER_PROMPT.md", "Implementation Master Prompt (prepared, not executed)", WRITER, """
```text
You are the implementation agent for ZOVRENA (parent brand VORLANT), repository
https://github.com/Sparkmind-obp-off/zovrena, branch main.

BEFORE WRITING CODE
1. Read docs/ZOVRENA_MASTER_BLUEPRINT.md completely.
2. Read every ADR in docs/22_DECISION_RECORDS/. Treat only "Accepted" ADRs as binding;
   "Proposed" ADRs require owner confirmation before you rely on them.
3. Read docs/00_FOUNDATION/REPOSITORY_AUDIT.md to know what already exists.

WHAT TO BUILD
4. Implement only requirements of the release the owner authorizes (MVP-1 first),
   as specified in docs/05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md, with the
   acceptance criteria in ACCEPTANCE_CRITERIA.md and rules in BUSINESS_RULES.md.
5. Follow UI/UX specs in docs/06_UX_UI_DESIGN/ (UI_UX_SPECIFICATION.md,
   WIREFRAME_SPECIFICATIONS.md, DESIGN_SYSTEM.md, ACCESSIBILITY.md).
6. Follow backend/frontend/data architecture in docs/07..10, the module structure in
   docs/08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md and API contracts in docs/15_API_CONTRACTS/.
7. LangGraph is the only orchestrator (docs/12_LANGGRAPH). LangChain only inside nodes
   (docs/13_LANGCHAIN/LANGCHAIN_ROLE_BOUNDARY.md). Use graph.ainvoke/astream only in Workers.
8. Providers stay mock/disabled; respect docs/14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md.

HOW TO WORK
9. First execute the runtime spike in docs/07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md
   and report results before adding LangGraph to production dependencies.
10. Write tests for every FR (TC-xxx in docs/18_TESTING_QUALITY/ACCEPTANCE_TESTING.md);
    tests must verify behaviour, not file existence. Run them locally before each commit.
11. Small commits; never rewrite history; never force-push; never add GitHub Actions/CI.
12. Report evidence: commands run, test output, files changed, open issues, and the
    updated rows of docs/23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md.

NEVER WITHOUT EXPLICIT OWNER APPROVAL
- Deploy Workers/Pages, apply remote D1 migrations, change DNS or Cloudflare config.
- Enable providers, spend money, contact suppliers, publish listings, send messages,
  create payments/refunds, or modify production data.
```
""", related=["23_IMPLEMENTATION_HANDOFF/ENGINEERING_HANDOFF.md", "ZOVRENA_MASTER_BLUEPRINT.md"])

    doc(IH + "BACKEND_IMPLEMENTATION_PLAN.md", "Backend Implementation Plan", "Backend Architect", tbl(["Step", "Scope", "Files", "Tests", "FRs"], [
        ["B1", "HTTP router, error model, correlation id", "src/zovrena/http/*", "router + error mapping tests", "-"],
        ["B2", "Clerk verifier (Web Crypto), authz matrix, /me", "security/clerk_verifier.py, security/authz.py", "auth/authz tests", "FR-001, FR-003, FR-004"],
        ["B3", "Infra: D1 repo helper, idempotency, audit writer", "infra/*, audit/*", "integration", "FR-022"],
        ["B4", "Workspaces, members, settings", "identity/*", "API", "FR-002, FR-003, FR-027"],
        ["B5", "Catalog + suppliers + offers", "catalog/*, suppliers/*", "API + state machine", "FR-005, FR-006, FR-011, FR-012, FR-013"],
        ["B6", "Pricing + approvals", "pricing/*, approvals/*", "unit + API", "FR-014, FR-015, FR-016, FR-020"],
        ["B7", "Providers API, budgets, kill switch", "providers/*", "unit + API", "FR-021, FR-040"],
        ["B8", "Storefront read + media", "catalog/storefront.py, media", "API", "FR-007, FR-028..FR-031"],
        ["B9", "Orders, payments (sandbox), fulfillment, support, returns", "orders/*, fulfillment/*, support/*", "API + webhook contract", "FR-025, FR-026, FR-032..FR-037"],
    ]), related=["08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md"])

    doc(IH + "FRONTEND_IMPLEMENTATION_PLAN.md", "Frontend Implementation Plan", "Frontend Architect", tbl(["Step", "Scope", "Screens"], [
        ["F0", "Confirm stack decision (FRONTEND_STACK) via ADR", "-"],
        ["F1", "Design tokens + primitives", "-"],
        ["F2", "Ops shell, login, onboarding", "SCR-O01..O04"],
        ["F3", "Catalog, categories, suppliers", "SCR-O05..O07, O10..O12"],
        ["F4", "Research, runs, approvals, margin", "SCR-O08, O09, O13..O17"],
        ["F5", "Admin: providers, members, audit, settings", "SCR-O21..O24"],
        ["F6", "Store read", "SCR-C01..C07"],
        ["F7", "Store transactions + account", "SCR-C08..C15, SCR-O18..O20"],
    ]), related=["09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md", "06_UX_UI_DESIGN/UI_UX_SPECIFICATION.md"])

    doc(IH + "AGENT_IMPLEMENTATION_PLAN.md", "Agent Implementation Plan", "LangGraph Engineer", ol(["Spike (RUNTIME_COMPATIBILITY) with pinned versions.", "State schema + node functions as pure async functions (CPython tests with MemorySaver).", "Compile WF-01 graph; mock providers; deterministic scoring; margin node reuses calculate_margin.", "Approval integration (interrupt/Command) + agent_runs table.", "Step-per-request advance endpoint; measure CPU.", "WF-02, WF-04, WF-05 after WF-01 acceptance.", "Evaluation sets (AGENT_EVALUATION)."]), related=["12_LANGGRAPH/GRAPH_DESIGN.md"], reqs=["FR-008", "FR-009", "FR-010", "FR-016", "FR-018", "FR-019", "FR-040"])

    doc(IH + "DATABASE_IMPLEMENTATION_PLAN.md", "Database Implementation Plan", "Database Architect", ol(["Fix 0001 header comment (not yet applied anywhere).", "Write 0002 (variants, prices, research, evidence, agent_runs, idempotency, media, qualifications, provider policies/usage) + tests.", "Rebuild approval_requests CHECK in 0003 (copy-swap) + tests.", "Pilot tables (customers, addresses, carts, orders, items, payment refs, fulfillments, tickets, returns, analytics) in 0004.", "Apply locally only; staging/prod after approval with backups."]), related=["10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md", "10_DATA_ARCHITECTURE/MIGRATION_STRATEGY.md"])

    doc(IH + "INTEGRATION_IMPLEMENTATION_PLAN.md", "Integration Implementation Plan", "API and Integration Architect", ol(["Mock adapters with recorded fixtures for every port.", "Contract tests.", "One live provider at a time after activation approval (Gate 1-3 of existing PROVIDER_POLICY).", "Payment sandbox only after Pilot approval; production keys last.", "Notification provider after consent flows exist."]), related=["14_PROVIDER_INTEGRATION/PROVIDER_INTEGRATION_OVERVIEW.md"])

    doc(IH + "QA_EXECUTION_PLAN.md", "QA Execution Plan", QA, ol(["Per commit: unit + schema tests (local).", "Per feature: API + integration tests; update acceptance matrix.", "Per release: E2E, accessibility, security checklist, performance on staging.", "Owner acceptance session using E2E scripts.", "Evidence stored in release notes in repo (no CI)."]), related=["18_TESTING_QUALITY/TEST_STRATEGY.md", "18_TESTING_QUALITY/RELEASE_QUALITY_GATE.md"])

    acs = ac_index()
    doc(IH + "IMPLEMENTATION_ACCEPTANCE_MATRIX.md", "Implementation Acceptance Matrix", QA, "Status values: NOT STARTED / IN PROGRESS / PASS / FAIL. Existing code partially satisfies FR-014 (margin) and FR-021 (default-off providers) at domain level only (APIs missing).\n\n" + tbl(["FR", "Release", "ACs", "Test case", "Implementation status", "Evidence"], [
        (f[0], f[5], ", ".join(a for a, fr, _ in acs if fr == f[0]), tc_for(f[0]),
         "PARTIAL (domain only)" if f[0] in ("FR-014", "FR-021") else ("PARTIAL (boundary only)" if f[0] == "FR-001" else "NOT STARTED"),
         {"FR-014": "tests/test_domain.py::test_margin_is_deterministic", "FR-021": "tests/test_domain.py::ProviderPolicyTests", "FR-001": "tests/test_auth_boundary.py"}.get(f[0], "-")) for f in FRS]),
        related=["05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md", "00_FOUNDATION/TRACEABILITY_MATRIX.md"], reqs=[f[0] for f in FRS])
