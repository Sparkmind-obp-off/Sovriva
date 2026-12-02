import os, re
from lib import doc, tbl, ul, ol, REGISTRY, SOURCES, ROOT, DATE
from data import FRS, BUSINESS_OBJECTIVES, FR_JOURNEY, ac_index, tc_for, OPS_SCREENS, CUSTOMER_SCREENS, ENTITIES, WORKFLOWS

F = "00_FOUNDATION/"
CPO, CTA, WRITER, DGA = "Chief Product Officer", "Chief Technology Architect", "Technical Writer", "Data Governance Architect"

AUDIT = [
    ("Latest commit", "6db89b6 'Link ZOVRENA brand decision from README' (2026-12-02 21:30 +0700); 70 commits on main", "VERIFIED"),
    ("Branches", "main only (local + origin/main)", "VERIFIED"),
    ("README.md", "Brand decision, business direction, architecture baseline, constraints; links to 7 docs", "VERIFIED"),
    ("docs/ARCHITECTURE.md", "Layers, runtime decision, LangGraph/LangChain split, 7 bounded agents, first vertical slice", "VERIFIED - preserved, extended by 07/11"),
    ("docs/BRAND_IDENTITY.md", "ZOVRENA locked; SOVRIVA retired; owner-reported naming checks", "VERIFIED - preserved"),
    ("docs/CLERK_INTEGRATION.md", "Clerk selected; verification requirements; no verifier yet", "VERIFIED - preserved"),
    ("docs/PROVIDER_POLICY.md", "Tavily/SerpApi/Firecrawl/TinyFish OFF; adapter contract; rollout gates 0-4", "VERIFIED - preserved"),
    ("docs/ROADMAP.md", "Phases 0-6 with checkboxes; implementation snapshot", "VERIFIED - preserved, mapped in 21_ROADMAP/MVP_ROADMAP.md"),
    ("docs/RUNTIME_COMPATIBILITY.md", "Python Workers + LangGraph evidence; async-only; spike steps", "VERIFIED - preserved, extended"),
    ("docs/SECURITY_AND_APPROVALS.md", "Roles, approval-required actions, audit fields, secrets", "VERIFIED - preserved"),
    ("src/entry.py", "WorkerEntrypoint: GET /health, GET /api/v1/meta, else 404 JSON", "VERIFIED (code read); NOT VERIFIED running in Workers (pywrangler not executed)"),
    ("src/zovrena/commerce/margin.py", "Deterministic Decimal margin; rejects negative and zero price", "VERIFIED (tests pass)"),
    ("src/zovrena/agents/product_research.py", "Deterministic mock research; draft-only; needs_evidence status", "VERIFIED (tests pass)"),
    ("src/zovrena/providers/contracts.py, registry.py", "Capability/ProviderMode enums, ProviderPolicy validation, default-deny registry (4 providers off)", "VERIFIED (tests pass)"),
    ("src/zovrena/security/auth.py", "Fail-closed token extraction (Bearer / __session) and verifier protocol; no JWT decoding", "VERIFIED (tests pass); concrete Clerk verifier NOT IMPLEMENTED"),
    ("Python package", "pyproject: name zovrena 0.1.0, requires-python >= 3.13, no runtime deps, dev dep workers-py, pytest pythonpath src", "VERIFIED"),
    ("Tests", "3 files, 15 tests; all pass on CPython 3.12.3 (`python3 -m pytest -q`, 0.21 s)", "PARTIALLY VERIFIED (ran on 3.12, project declares >= 3.13)"),
    ("wrangler.jsonc", "name zovrena-api, main src/entry.py, compatibility_date 2026-12-02, python_workers flag, observability on", "VERIFIED"),
    ("D1 bindings", "None configured in wrangler.jsonc", "VERIFIED (absent)"),
    ("R2 bindings", "None configured", "VERIFIED (absent)"),
    ("migrations/0001_commerce_core.sql", "8 tables + 10 indexes, workspace-scoped composite FKs; not applied to any D1", "VERIFIED; header comment says 'SOVRIVA' -> CONFLICT (cosmetic)"),
    ("Authentication configuration", ".env.example placeholders for Clerk and providers; no keys committed", "VERIFIED"),
    (".gitignore", "Ignores .env*, .dev.vars, .wrangler, node_modules, caches", "VERIFIED"),
    ("package.json / frontend", "Absent; wrangler.jsonc $schema points to node_modules path that does not exist", "VERIFIED (absent) -> minor CONFLICT"),
    ("Existing architecture decisions", "Embedded in README/docs, no ADR folder before this work", "VERIFIED -> formalised as ADR-001..012"),
    ("Deployment status", "No evidence of any deployed Worker, D1, R2 or DNS in repo", "NOT VERIFIED (no Cloudflare access used)"),
    ("Domain zovrena.biz.id", "Owner-reported only", "NOT VERIFIED"),
    ("LangGraph / LangChain code", "Absent", "VERIFIED (absent)"),
    ("Clerk real verification", "Absent; blocked on owner-provided Clerk instance", "BLOCKED"),
]


def build_early():
    doc(F + "REPOSITORY_AUDIT.md", "Repository Audit", CTA, f"""
Inspection date {DATE}, local clone of `Sparkmind-obp-off/zovrena` branch `main`.

{tbl(["Item", "Finding", "Classification"], AUDIT)}

## Existing implementation vs proposed design
- **Existing implementation:** only items above classified VERIFIED in `src/`, `migrations/`, `tests/`, `wrangler.jsonc`.
- **Proposed design:** everything in docs/00..23 unless explicitly marked VERIFIED. No endpoint beyond /health and /api/v1/meta exists.

## Conflicts found
{tbl(["ID", "Conflict", "Resolution proposal"], [
    ["CF-01", "Migration 0001 header comment says 'SOVRIVA commerce core'", "Fix comment before first application (safe: never applied)"],
    ["CF-02", "wrangler.jsonc `$schema` references node_modules but no package.json", "Add package.json with wrangler devDependency or remove $schema"],
    ["CF-03", "pyproject requires >= 3.13; audit test run used 3.12", "Use 3.13+ via uv for official runs"],
    ["CF-04", "docs/ROADMAP.md says schema tests 'not yet executed'; they now pass locally", "Update ROADMAP snapshot in implementation phase"],
    ["CF-05", "approval_requests.resource_type enum lacks price_change/publication/refund", "Table rebuild migration (proposed 0003)"],
])}
No existing file was deleted or overwritten by this documentation work; only README gained a link to the master blueprint.
""", sources=["SRC-016"], related=["00_FOUNDATION/PROJECT_AUDIT.md", "ZOVRENA_MASTER_BLUEPRINT.md"])

    doc(F + "PROJECT_OVERVIEW.md", "Project Overview", CPO, f"""
{tbl(["Field", "Value"], [
    ["Project", "ZOVRENA"], ["Parent brand", "VORLANT"], ["Domain", "https://zovrena.biz.id (owner-reported)"],
    ["Repository", "https://github.com/Sparkmind-obp-off/zovrena (main)"], ["Market", "Indonesia"],
    ["Business", "Physical-products, multi-category commerce"], ["Software role", "Internal commerce operating infrastructure"],
    ["Architecture", "Cloudflare-first, Python Workers, D1, R2, LangGraph (+LangChain supporting)"],
    ["Phase", "Discovery -> Definition -> Design -> Architecture validation (documentation-first)"],
])}

## Scope of this documentation
Product, business, UX/UI, full-stack, agentic AI and integration blueprint (docs/00-23).

## Current state
Minimal Python Worker, domain primitives, schema and tests (REPOSITORY_AUDIT).

## Target state
MVP-1 Ops core -> MVP-2 Storefront -> Pilot with real orders (21_ROADMAP).
""", related=["ZOVRENA_MASTER_BLUEPRINT.md", "00_FOUNDATION/REPOSITORY_AUDIT.md"])

    doc(F + "PROJECT_AUDIT.md", "Project Audit (business & documentation)", CPO, tbl(["Area", "State before this work", "State after", "Gap remaining"], [
        ["Brand", "Name locked; identity details open", "Identity, positioning, voice documented", "Tagline/logo, trademark decision"],
        ["Business model", "Direction stated", "Models compared; starting model proposed", "Owner approval; supplier validation"],
        ["Market", "No research", "Methodology + verified macro facts", "Category/demand fieldwork"],
        ["Customers", "None", "Hypothesis personas, journeys", "Interviews"],
        ["Requirements", "Roadmap checklists", "40 FRs, 18 NFRs, ACs", "Owner prioritisation review"],
        ["UX/UI", "None", "39 screens specified", "Visual design, usability tests"],
        ["Architecture", "Good baseline docs", "Full-stack architecture + ADRs", "Runtime spike"],
        ["Security", "Approvals doc", "Threat model, matrix, privacy", "Legal review"],
        ["Testing", "15 tests", "Strategy + acceptance matrix", "Implementation"],
    ]), related=["00_FOUNDATION/REPOSITORY_AUDIT.md", "00_FOUNDATION/DOCUMENTATION_COMPLETENESS.md"])

    doc(F + "DOCUMENTATION_STANDARDS.md", "Documentation Standards", WRITER, ul([
        "Every document starts with a metadata table: Document ID (ZOV-<folder>-<nnn>), Version, Status, Owner role, Last updated, Approval status.",
        "Every document ends with: Source references, Related documents, Related requirements, Open questions.",
        "Status values: Draft - Proposed (not approved) | Accepted | Superseded | Rejected; owner-locked items are marked as such.",
        "Evidence classification: VERIFIED, PARTIALLY VERIFIED, NOT VERIFIED, CONFLICT, BLOCKED, OWNER-REPORTED; market labels [FACT]/[SIGNAL]/[ESTIMATE]/[HYPOTHESIS]/[RECOMMENDATION].",
        "IDs: BO-, FR-, NFR-, AC-, US-, UC-, SCR-C/O, UF-, CJ-/OJ-, WF-, TC-, ADR-, SRC-, BR-, TR-, TM-.",
        "Diagrams in Mermaid; tables for comparisons.",
        "Language: English for engineering docs; Bahasa Indonesia for customer-facing copy examples.",
        "Docs are generated from a single structured source for IDs; manual edits must keep IDs consistent with 00_FOUNDATION/TRACEABILITY_MATRIX.md.",
        "Never claim implementation or verification without evidence.",
    ]), related=["00_FOUNDATION/DOCUMENTATION_INDEX.md"])

    doc(F + "GLOSSARY.md", "Glossary", WRITER, tbl(["Term", "Definition"], [
        ["PFO", "Profitable Fulfilled Order - delivered, not refunded in window, positive contribution (North Star)"],
        ["Contribution margin", "Price minus variable costs (supplier, shipping, platform fee, payment fee, other, return reserve)"],
        ["Supplier-fulfilled", "Supplier ships directly to ZOVRENA's customer under ZOVRENA's order"],
        ["Dropshipping", "Selling without holding stock; supplier ships (often via marketplace agents)"],
        ["Offer freshness", "Age of supplier price/stock data; stale after the configured window (default 72 h)"],
        ["Workspace", "Tenant boundary for all business data"],
        ["Approval", "Recorded human decision for a sensitive action"],
        ["Agent run", "One execution of a LangGraph workflow, identified by thread_id"],
        ["Checkpoint", "Persisted LangGraph state enabling resume"],
        ["Interrupt", "LangGraph pause awaiting human input (interrupt())"],
        ["Mock mode", "Providers replaced by deterministic fixtures; no external calls"],
        ["Kill switch", "Immediate disable of a provider or all agents"],
        ["Minor units", "Integer money representation (amount_minor)"],
        ["PMSE", "Perdagangan Melalui Sistem Elektronik (electronic-system trade)"],
        ["UU PDP", "Undang-Undang No. 27/2022 Pelindungan Data Pribadi"],
        ["QRIS", "Indonesian standard QR payment"],
        ["VA", "Virtual account bank transfer"],
        ["AWB", "Air waybill / courier tracking number"],
        ["BYOK", "Bring your own key - deployment to the owner's own Cloudflare account"],
        ["Pyodide / PyEmscripten", "Python compiled to WebAssembly used by Python Workers / packaging platform (PEP 783)"],
    ]), related=["00_FOUNDATION/DOCUMENTATION_STANDARDS.md"])

    doc(F + "ASSUMPTIONS_AND_OPEN_QUESTIONS.md", "Assumptions and Open Questions", CPO, f"""
## Assumptions
See 01_BRAND_BUSINESS/BUSINESS_ASSUMPTIONS.md (BA-01..07) and 07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md.

## Open questions (owner decisions)
{tbl(["ID", "Question", "Blocks", "Proposed default"], [
    ["OQ-01", "Approve the blueprint (or annotate changes)?", "All implementation", "-"],
    ["OQ-02", "Approve starting model: local supplier-fulfilled, marketplace-first + owned store?", "ADR-002", "Yes"],
    ["OQ-03", "Which marketplace first?", "Pilot", "One marketplace with verified fee schedule"],
    ["OQ-04", "Authorize runtime spike (local only, Rp0)?", "ADR-005", "Yes"],
    ["OQ-05", "If LangGraph exceeds Free CPU, accept Workers Paid (USD 5/month) or local agent runner?", "ADR-005", "Decide after spike"],
    ["OQ-06", "Provide Clerk instance and keys?", "Auth", "-"],
    ["OQ-07", "Approve frontend split (server-rendered store, SPA ops)?", "Frontend", "Yes"],
    ["OQ-08", "Legal entity (seller of record) and legal review approach?", "Pilot", "-"],
    ["OQ-09", "Payment provider for Pilot?", "Pilot", "Midtrans candidate"],
    ["OQ-10", "Sample-purchase budget per candidate product?", "Supplier qualification", "-"],
    ["OQ-11", "Return policy terms?", "Pilot", "7 days defects/wrong/missing"],
    ["OQ-12", "Tagline, logo, color/font approval?", "Store design", "Proposal in DESIGN_DIRECTION"],
    ["OQ-13", "Ops on subdomain (ops.zovrena.biz.id)?", "DNS", "Yes"],
    ["OQ-14", "Is the Cloudflare zone for zovrena.biz.id active in the owner account?", "Deployment", "-"],
])}
Per-document open questions are listed at the end of each document and aggregated in DOCUMENTATION_COMPLETENESS.md.
""", related=["00_FOUNDATION/STAKEHOLDER_AND_APPROVAL_MODEL.md"])

    doc(F + "PROJECT_CONSTRAINTS.md", "Project Constraints", CTA, tbl(["ID", "Constraint", "Source", "Type"], [
        ["PC-01", "Brand ZOVRENA, parent VORLANT, not renamed", "Owner", "Locked"],
        ["PC-02", "Indonesia primary market", "Owner", "Locked"],
        ["PC-03", "Rp0-first; paid resources need explicit approval", "Owner", "Locked"],
        ["PC-04", "No VPS", "README", "Locked"],
        ["PC-05", "No GitHub Actions / CI/CD; manual deployment", "README", "Locked"],
        ["PC-06", "Python-first Cloudflare Workers", "Owner", "Locked"],
        ["PC-07", "LangGraph single orchestrator; LangChain supporting", "Owner", "Locked"],
        ["PC-08", "Human approval for sensitive actions", "Owner", "Locked"],
        ["PC-09", "Documentation-first; no implementation/deployment in this phase", "Brief", "Phase"],
        ["PC-10", "Workers Free: 10 ms CPU, 100k req/day; D1 Free daily limits", "SRC-004, SRC-005", "Platform"],
        ["PC-11", "Push to GitHub main required; deployment later via owner's Cloudflare (BYOK)", "Owner conversation 2026-12-02", "Process"],
    ]), sources=["SRC-004", "SRC-005"], related=["00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md"])

    doc(F + "STAKEHOLDER_AND_APPROVAL_MODEL.md", "Stakeholder and Approval Model", CPO, tbl(["Stakeholder", "Interest", "Decision authority"], [
        ["Owner (VORLANT/ZOVRENA)", "Business outcome, money, brand, risk", "Final on all Accepted decisions, spend, deployment, approvals"],
        ["Admin (future)", "Operations", "Non-financial approvals"],
        ["Operators (future)", "Daily execution", "Propose, prepare"],
        ["Customers", "Good products, trust", "-"],
        ["Suppliers", "Orders, payment", "Contract terms (negotiated by owner)"],
        ["Implementation agents", "Build per blueprint", "None on business decisions; must request approval"],
    ]) + "\n\nDocumentation ownership: each document lists an owner role; the owner approves. Decision authority for architecture: ADRs require owner approval to move from Proposed to Accepted.", related=["16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md"])

    rows = [(k, v[0], v[1], v[2], v[3], DATE) for k, v in SOURCES.items()]
    doc(F + "SOURCE_AND_EVIDENCE_REGISTER.md", "Source and Evidence Register", DGA, "Confidence follows classification: VERIFIED = page opened and claim read; PARTIALLY VERIFIED = official page exists but only part of the claim read or derived from official snippet; NOT VERIFIED = secondary/snippet only.\n\n" + tbl(["ID", "Source", "URL", "Classification", "Claim supported / limitation", "Access date"], rows), sources=list(SOURCES.keys()), related=["03_MARKET_RESEARCH/RESEARCH_METHODOLOGY.md"])


def _link_check():
    broken = []
    for d in REGISTRY:
        for r in d["related"]:
            if not os.path.exists(os.path.join(ROOT, r)):
                broken.append((d["path"], r))
    return broken


def build_late():
    acs = ac_index()
    scr_names = {s[0]: s[1] for s in OPS_SCREENS + CUSTOMER_SCREENS}
    rows = []
    for f in FRS:
        rows.append((f[11], f[0] + " " + f[1], FR_JOURNEY[f[0]], ", ".join(f[7]), "<br>".join(f[8]), ", ".join(f[9]), f[10], tc_for(f[0]), ", ".join(a for a, fr, _ in acs if fr == f[0])))
    doc(F + "TRACEABILITY_MATRIX.md", "Traceability Matrix", WRITER, "Chain: Business Objective -> Product Requirement -> User Journey -> UX/UI Screen -> API Contract -> Data Entity -> Agent Workflow -> Test Case -> Acceptance Criteria.\n\n" +
        tbl(["Business objective", "Requirement", "Journey", "Screen", "API", "Entity", "Workflow", "Test case", "Acceptance criteria"], rows) +
        "\n\n### Objectives coverage\n" + tbl(["Objective", "Requirements"], [(b[0] + " " + b[1], ", ".join(f[0] for f in FRS if f[11] == b[0])) for b in BUSINESS_OBJECTIVES]) +
        "\n\n### Screen coverage\n" + tbl(["Screen", "Requirements"], [(s[0] + " " + s[1], ", ".join(s[7])) for s in CUSTOMER_SCREENS + OPS_SCREENS]) +
        "\n\n### Workflow coverage\n" + tbl(["Workflow", "Requirements"], [(w[0] + " " + w[1], w[4]) for w in WORKFLOWS]),
        related=["05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md", "00_FOUNDATION/DOCUMENTATION_COMPLETENESS.md"], reqs=[f[0] for f in FRS])

    # completeness analysis
    used_entities = set()
    for f in FRS:
        used_entities.update(e.strip() for e in f[9])
    orphan_entities = [e[0] for e in ENTITIES if e[0] not in used_entities]
    screens_in_frs = set(s for f in FRS for s in f[7])
    orphan_screens = [s[0] for s in OPS_SCREENS + CUSTOMER_SCREENS if s[0] not in screens_in_frs]
    bos_unused = [b[0] for b in BUSINESS_OBJECTIVES if not any(f[11] == b[0] for f in FRS)]
    fr_without_wf = [f[0] for f in FRS if f[10] == "-"]
    broken = _link_check()
    open_q = [(d["path"], q) for d in REGISTRY for q in d["questions"]]
    doc(F + "DOCUMENTATION_COMPLETENESS.md", "Documentation Completeness Report", WRITER, f"""
## Summary
{tbl(["Check", "Result"], [
    ["Documents generated in docs/00-23 + master blueprint (incl. this report)", f"{len(REGISTRY) + 3} (index, master blueprint and this report counted)"],
    ["Functional requirements with screen, API, entity, test case and AC", f"{len(FRS)}/{len(FRS)}"],
    ["Acceptance criteria", str(len(acs))],
    ["Broken 'Related documents' links (at generation time)", str(len(broken))],
    ["Business objectives without requirements", ", ".join(bos_unused) or "None"],
    ["Screens not referenced by any FR", ", ".join(orphan_screens) or "None"],
    ["Entities not referenced by any FR (modelled for completeness / later phases)", ", ".join(orphan_entities) or "None"],
    ["FRs without agent workflow (by design: deterministic/CRUD)", f"{len(fr_without_wf)} - expected; agent workflow is 'if applicable'"],
])}

## Unresolved dependencies (not completed - do not treat as done)
{ul(["Runtime compatibility spike (LangGraph, D1 saver, Clerk verifier, CPU/startup) - BLOCKING for agent implementation.", "Market fieldwork: category scores, demand, competitor benchmark values are templates only.", "Customer personas unvalidated (hypotheses).", "Provider pricing/terms/rate limits NOT VERIFIED except Midtrans list prices and Cloudflare limits.", "Legal review (PMSE, consumer protection, UU PDP, product certification).", "Visual design (logo, mockups) not produced.", "OpenAPI YAML not yet authored (strategy only).", "BPS 2024 figures not extracted."])}

## Broken links
{tbl(["Document", "Missing target"], broken) if broken else "None."}

## Open questions aggregated from documents
{tbl(["Document", "Question"], open_q)}
""", related=["00_FOUNDATION/TRACEABILITY_MATRIX.md", "00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md"])

    # index
    by_dir = {}
    for d in REGISTRY:
        by_dir.setdefault(d["path"].split("/")[0], []).append(d)
    parts = []
    for k in sorted(by_dir):
        parts.append(f"### {k}\n" + tbl(["ID", "Document", "Owner role", "Status"], [(d["id"], f"[{d['title']}](../{d['path']})", d["owner"], d["status"]) for d in by_dir[k]]))
    doc(F + "DOCUMENTATION_INDEX.md", "Documentation Index", WRITER, "Pre-existing documents (preserved): ../ARCHITECTURE.md, ../BRAND_IDENTITY.md, ../CLERK_INTEGRATION.md, ../PROVIDER_POLICY.md, ../ROADMAP.md, ../RUNTIME_COMPATIBILITY.md, ../SECURITY_AND_APPROVALS.md.\n\n" + "\n\n".join(parts), related=["ZOVRENA_MASTER_BLUEPRINT.md"])

    # master blueprint
    dirs = [
        ("00_FOUNDATION", "Audit, constraints, glossary, evidence, traceability"),
        ("01_BRAND_BUSINESS", "Brand, business model, fulfillment, suppliers, risks"),
        ("02_PRODUCT_STRATEGY", "North Star (Weekly PFO), vision, scope, MVP"),
        ("03_MARKET_RESEARCH", "Methodology, verified macro facts, research plans"),
        ("04_CUSTOMER_EXPERIENCE", "Personas (hypotheses), 13-stage customer and operator journeys"),
        ("05_PRODUCT_REQUIREMENTS", "PRD, 40 FRs, 18 NFRs, ACs, business rules"),
        ("06_UX_UI_DESIGN", "IA, flows, 39 screen specs, design system"),
        ("07_SYSTEM_ARCHITECTURE", "C4, stack, runtime compatibility, risks"),
        ("08_BACKEND_ARCHITECTURE", "Modules, auth, idempotency, transactions"),
        ("09_FRONTEND_ARCHITECTURE", "Stack evaluation and structure"),
        ("10_DATA_ARCHITECTURE", "ERD, schema (existing + proposed), D1/R2"),
        ("11_AGENTIC_AI", "Workflow catalog, HITL, permissions, cost"),
        ("12_LANGGRAPH", "WF-01 graph, state, nodes, interrupts, checkpoints"),
        ("13_LANGCHAIN", "Role boundary, model integration, compatibility"),
        ("14_PROVIDER_INTEGRATION", "Registry, contracts, payments, cost policy"),
        ("15_API_CONTRACTS", "Endpoints with payloads (none implemented except health/meta)"),
        ("16_SECURITY_GOVERNANCE", "Threat model, RBAC matrix, privacy, approvals"),
        ("17_INFRASTRUCTURE_DEPLOYMENT", "Cloudflare BYOK, wrangler, environments, quotas"),
        ("18_TESTING_QUALITY", "Test strategy and quality gates"),
        ("19_ANALYTICS_METRICS", "KPI definitions and event taxonomy"),
        ("20_OPERATIONS", "Human responsibilities and runbooks"),
        ("21_ROADMAP", "Phases, dependencies, go-live readiness"),
        ("22_DECISION_RECORDS", "ADR-001..012"),
        ("23_IMPLEMENTATION_HANDOFF", "Master prompt and plans (prepared, not executed)"),
    ]
    links = []
    for k, desc in dirs:
        items = ", ".join(f"[{d['title']}]({d['path']})" for d in by_dir.get(k, []))
        links.append(f"### {k}\n{desc}.\n\n{items}\n")
    doc("ZOVRENA_MASTER_BLUEPRINT.md", "ZOVRENA Master Blueprint", CPO, f"""
**Single source of truth** for ZOVRENA product design, engineering, agent orchestration, provider integrations and business operations. Documentation-first: DOCUMENT FIRST - VALIDATE SECOND - OWNER APPROVAL THIRD - IMPLEMENTATION AFTER APPROVAL.

## 1. Identity (locked)
ZOVRENA, physical multi-category commerce under VORLANT; domain zovrena.biz.id (owner-reported); Indonesia first. -> ADR-001

## 2. Approved / locked decisions
{tbl(["Decision", "Status", "Record"], [
    ["Brand & parent", "Locked", "ADR-001"], ["Commerce-first, software internal", "Locked", "ADR-002"],
    ["Python-first", "Locked", "ADR-003"], ["Cloudflare-first, manual deploy, no CI/CD", "Locked", "ADR-004"],
    ["LangGraph sole orchestrator", "Locked (runtime placement pending spike)", "ADR-005"], ["LangChain supporting only", "Locked", "ADR-006"],
    ["Human approval for sensitive actions", "Locked", "ADR-008"], ["Rp0-first", "Locked", "ADR-009"],
    ["Provider abstraction, mock-first", "Implemented in code", "ADR-012"],
])}

## 3. Key proposals awaiting owner approval
{tbl(["Proposal", "Record"], [
    ["Start with local supplier-fulfilled, marketplace-first + owned storefront", "01_BRAND_BUSINESS/BUSINESS_MODEL.md, ADR-002"],
    ["North Star = Weekly Profitable Fulfilled Orders (PFO)", "02_PRODUCT_STRATEGY/NORTH_STAR.md"],
    ["Release sequence MVP-1 Ops core -> MVP-2 Storefront -> Pilot", "02_PRODUCT_STRATEGY/MVP_DEFINITION.md"],
    ["D1 (core + separate agent-state DB), R2 media", "ADR-007"], ["Modular monolith in one Python Worker", "ADR-010"],
    ["Store/ops separation; server-rendered store + SPA ops", "ADR-011, 09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md"],
])}

## 4. System at a glance
```mermaid
flowchart LR
  C([Customers]) --> ST[Store] --> API[zovrena-api Python Worker]
  O([Owner/Operators]) --> OPS[Ops console] --> API
  API --> D1[(D1 core)] & AS[(D1 agent state)] & R2[(R2 media)]
  API --> LG[LangGraph WF-01..05 - async, checkpointed]
  LG -->|interrupt| AP[Human approvals]
  LG -.mock by default.-> PR[Providers]
```

## 5. Primary agent workflow (WF-01)
Request -> Validation -> Planning -> Evidence -> Evidence validation -> Product evaluation -> Supplier evaluation -> Margin (deterministic) -> Recommendation -> **Human approval (interrupt)** -> Approved product readiness. -> 12_LANGGRAPH/GRAPH_DESIGN.md

## 6. Biggest risks / blockers
LangGraph CPU/startup on Workers Free (TR-01), unvalidated categories and suppliers (BR-01/02), legal/payment readiness (BL-06/07). -> 21_ROADMAP/RISKS_AND_BLOCKERS.md

## 7. Pre-existing documents (preserved)
[ARCHITECTURE](ARCHITECTURE.md), [BRAND_IDENTITY](BRAND_IDENTITY.md), [CLERK_INTEGRATION](CLERK_INTEGRATION.md), [PROVIDER_POLICY](PROVIDER_POLICY.md), [ROADMAP](ROADMAP.md), [RUNTIME_COMPATIBILITY](RUNTIME_COMPATIBILITY.md), [SECURITY_AND_APPROVALS](SECURITY_AND_APPROVALS.md).

## 8. Document map
{chr(10).join(links)}
""", sources=["SRC-001", "SRC-003", "SRC-004", "SRC-008", "SRC-009", "SRC-016"], related=["00_FOUNDATION/DOCUMENTATION_INDEX.md", "00_FOUNDATION/TRACEABILITY_MATRIX.md", "23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_MASTER_PROMPT.md"], approval="Pending owner review")
    return broken
