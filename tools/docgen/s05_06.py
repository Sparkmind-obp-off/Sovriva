from lib import doc, tbl, ul, ol
from data import FRS, OPS_SCREENS, CUSTOMER_SCREENS, ac_index, tc_for, FR_JOURNEY

R = "05_PRODUCT_REQUIREMENTS/"
U = "06_UX_UI_DESIGN/"
PM, QA, UXA, DSE, PD, UXR, WRITER = "Product Manager", "QA and Test Architect", "UI/UX Architect", "Design System Engineer", "Senior Product Designer", "UX Researcher", "Technical Writer"
ALL_FR = [f[0] for f in FRS]

NFRS = [
    ("NFR-001", "Security", "All operations endpoints require verified authentication; fail closed on any verification error.", "Must", "Auth boundary tests (existing test_auth_boundary.py)"),
    ("NFR-002", "Security", "Tenant isolation: every workspace-scoped query filters by workspace_id derived from verified membership; composite FKs prevent cross-workspace references.", "Must", "Existing schema test + API tests"),
    ("NFR-003", "Security", "No secret in repository, logs, prompts or browser output.", "Must", "Secret scan before commit; log redaction tests"),
    ("NFR-004", "Performance", "Storefront API p95 < 500 ms (edge, cached reads); ops API p95 < 1 s excluding agent runs.", "Should", "Load test on staging (k6/autocannon from dev machine)"),
    ("NFR-005", "Performance", "Each Worker invocation stays within Free plan 10 ms CPU for non-agent routes; agent work is chunked.", "Must (Rp0)", "wrangler tail CPU metrics; profiling"),
    ("NFR-006", "Cost", "Stay within Cloudflare Free limits: 100k requests/day, D1 5M reads/100k writes per day, R2 10 GB.", "Must (Rp0)", "Daily usage review; COST_AND_QUOTA_GOVERNANCE"),
    ("NFR-007", "Reliability", "Mutating commands accept Idempotency-Key; retries never duplicate orders, approvals or audit events.", "Must", "Idempotency tests"),
    ("NFR-008", "Reliability", "Agent runs are resumable from checkpoints after interruption; side effects only after approval nodes.", "Must", "Graph resume tests"),
    ("NFR-009", "Auditability", "100% of state changes and denials produce an audit event with correlation_id.", "Must", "API test asserting audit rows"),
    ("NFR-010", "Accessibility", "WCAG 2.2 AA for storefront and ops UI.", "Must", "axe-core automated + manual keyboard test"),
    ("NFR-011", "Usability", "Storefront mobile-first; core purchase flow completable on a 360 px wide screen.", "Must", "Responsive E2E test"),
    ("NFR-012", "Localization", "Customer UI in Bahasa Indonesia; currency IDR formatted 'Rp128.000'; timezone Asia/Jakarta.", "Must", "Snapshot tests"),
    ("NFR-013", "Privacy", "Personal data minimization, encryption of phone/address at application level, deletion workflow (UU PDP).", "Must", "Privacy review + tests"),
    ("NFR-014", "Observability", "Structured JSON logs with correlation_id; Workers observability enabled (existing wrangler.jsonc).", "Should", "Log inspection"),
    ("NFR-015", "Maintainability", "Domain code free of provider SDK imports; ports/adapters enforced.", "Must", "Import-lint test"),
    ("NFR-016", "Portability", "Graph definitions and domain logic run on CPython for tests and in Python Workers (async entry points only).", "Must", "Dual test run (CPython + pywrangler dev)"),
    ("NFR-017", "Data integrity", "Money stored as integer minor units; no floats in money paths.", "Must", "Schema + unit tests"),
    ("NFR-018", "Compatibility", "Every Python dependency verified as pure-Python or PyEmscripten/Pyodide-available before adoption.", "Must", "Compatibility spike record"),
]

STORIES = []


def build():
    acs = ac_index()
    ac_by_fr = {}
    for a, fr, t in acs:
        ac_by_fr.setdefault(fr, []).append(a)

    doc(R + "PRD.md", "Product Requirements Document", PM, f"""
## PRD-001 Purpose
Define what ZOVRENA Ops (internal) and ZOVRENA Store (customer) must do for MVP-1, MVP-2 and Pilot.

## PRD-002 Goals
Business objectives BO-01..BO-06 (01_BRAND_BUSINESS/BUSINESS_VISION.md). North Star: Weekly PFO.

## PRD-003 Users
Operators (owner, admin, operator, analyst) and customers (visitor, shopper, customer) - see 04_CUSTOMER_EXPERIENCE personas.

## PRD-004 Scope summary
{tbl(["Release", "Functional requirements"], [
    ["MVP-1", ", ".join(f[0] for f in FRS if f[5] == "MVP-1")],
    ["MVP-2", ", ".join(f[0] for f in FRS if f[5] == "MVP-2")],
    ["Pilot", ", ".join(f[0] for f in FRS if f[5] == "Pilot")],
])}

## PRD-005 Key constraints
Rp0-first; human approval for sensitive actions; Python-first Cloudflare Workers; LangGraph sole orchestrator; mock-first providers; no CI/CD; manual owner-approved deployment.

## PRD-006 Success criteria
All Must FRs of a release pass their acceptance criteria (ACCEPTANCE_CRITERIA.md) and release criteria (RELEASE_CRITERIA.md).

## PRD-007 Out of scope
02_PRODUCT_STRATEGY/PRODUCT_SCOPE.md.

## PRD-008 Dependencies
Owner-provided Clerk instance; Cloudflare account (D1/R2); compatibility spike results; legal review and payment provider approval for Pilot.
""", related=["05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md", "05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md", "02_PRODUCT_STRATEGY/MVP_DEFINITION.md"], reqs=ALL_FR)

    sections = []
    for f in FRS:
        fid, title, desc, need, prio, rel, deps, scr, apis, ents, wf, bo, acl, ver = f
        sections.append(f"""### {fid} {title}
{tbl(["Attribute", "Value"], [
    ["Description", desc], ["User/business need", need], ["Priority (MoSCoW)", prio], ["Release", rel],
    ["Dependencies", deps], ["Acceptance criteria", ", ".join(ac_by_fr[fid])], ["Verification method", ver],
    ["Related UI screen", ", ".join(scr)], ["Related API", "<br>".join(f"`{a}`" for a in apis)],
    ["Related data entity", ", ".join(ents)], ["Related agent workflow", wf], ["Business objective", bo],
    ["Journey stage", FR_JOURNEY[fid]], ["Test case", tc_for(fid)],
])}
""")
    doc(R + "FUNCTIONAL_REQUIREMENTS.md", "Functional Requirements", PM, "\n".join(sections), related=["05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md", "00_FOUNDATION/TRACEABILITY_MATRIX.md", "15_API_CONTRACTS/API_OVERVIEW.md"], reqs=ALL_FR)

    doc(R + "NON_FUNCTIONAL_REQUIREMENTS.md", "Non-Functional Requirements", "Chief Technology Architect", tbl(["ID", "Category", "Requirement", "Priority", "Verification"], NFRS),
        sources=["SRC-004", "SRC-005", "SRC-006", "SRC-002"], related=["07_SYSTEM_ARCHITECTURE/ARCHITECTURE_PRINCIPLES.md", "18_TESTING_QUALITY/TEST_STRATEGY.md"])

    stories = []
    for n, f in enumerate(FRS, 1):
        role = "customer" if f[5] in ("MVP-2", "Pilot") and f[0] in ("FR-028", "FR-029", "FR-030", "FR-031", "FR-032", "FR-033", "FR-034", "FR-035", "FR-036", "FR-037") else ("owner" if f[0] in ("FR-002", "FR-015", "FR-016", "FR-021", "FR-023", "FR-027") else "operator")
        stories.append((f"US-{n:03d}", f"As a {role}, I want {f[1].lower()} so that {f[3][0].lower() + f[3][1:]}", f[0], ", ".join(ac_by_fr[f[0]]), f[4]))
    doc(R + "USER_STORIES.md", "User Stories", PM, tbl(["ID", "Story", "FR", "Acceptance criteria", "Priority"], stories), related=["05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md"], reqs=ALL_FR)

    doc(R + "USE_CASES.md", "Use Cases", PM, f"""
## UC-01 Run product research to approval
- **Actors:** Operator (primary), Owner (approver), WF-01 (system)
- **Preconditions:** Operator authenticated; workspace active; providers in mock mode or approved live mode.
- **Main flow:** 1) Operator submits request (FR-008). 2) WF-01 validates input, plans, collects evidence (FR-009). 3) Evidence validated; rubric score computed (FR-010); margin computed (FR-014). 4) Recommendation produced; graph interrupts at human approval. 5) Owner approves with note (FR-016). 6) Graph resumes; product -> `approved`; audit events written.
- **Alternatives:** 3a evidence < 3 -> recommendation 'needs_evidence'. 5a owner rejects -> product `rejected`. 5b run cancelled -> not resumable.
- **Postconditions:** research record, evidence, approval, audit events persisted.

## UC-02 Qualify supplier
Operator completes checklist (FR-012) -> WF-02 score + summary -> approval -> supplier `approved` or remains `under_review`.

## UC-03 Change live price
Operator proposes -> WF-07 margin check -> approval by owner (financial) -> new Price row valid_from now -> storefront shows new price -> audit.

## UC-04 Publish product
Request publish (FR-017) -> readiness checks -> owner approval -> `published` -> visible in storefront (FR-028).

## UC-05 Customer purchase
Browse -> PDP -> cart -> checkout (FR-032) -> payment (FR-033) -> fulfillment (FR-026) -> tracking (FR-034).

## UC-06 Handle return
Customer request (FR-037) -> ticket + return request -> operator review -> owner approves refund -> payment provider refund (manual in Pilot) -> audit.

## UC-07 Provider activation
Owner requests activation (FR-021) -> approval record with cost class and limits -> secret set via `wrangler secret put` by owner -> provider mode live with daily limit -> kill switch available.
""", related=["05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md", "12_LANGGRAPH/GRAPH_DESIGN.md"], reqs=["FR-008", "FR-010", "FR-012", "FR-015", "FR-016", "FR-017", "FR-021", "FR-032", "FR-037"])

    doc(R + "ACCEPTANCE_CRITERIA.md", "Acceptance Criteria", QA, "Format: Given/When/Then. Each AC maps to exactly one FR and to a test case (TC-xxx where xxx = FR number).\n\n" + tbl(["AC", "FR", "Criterion", "Test case"], [(a, fr, t, tc_for(fr)) for a, fr, t in acs]),
        related=["18_TESTING_QUALITY/ACCEPTANCE_TESTING.md", "23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md"], reqs=ALL_FR)

    doc(R + "BUSINESS_RULES.md", "Business Rules", PM, tbl(["ID", "Rule", "Enforced in", "Related FR"], [
        ["BR-R01", "Money is integer minor units (IDR has 0 decimals in practice but stored as minor units x100 for consistency with existing `supplier_cost_minor`)", "Schema + domain", "FR-014"],
        ["BR-R02", "Contribution margin floor default 20% after return reserve; below floor blocks product approval and price change approval unless owner overrides with note", "Domain + approval", "FR-014, FR-015, FR-016"],
        ["BR-R03", "Supplier offer freshness window default 72 h; stale offer blocks publication, approval and add-to-cart", "Domain", "FR-013, FR-017, FR-030"],
        ["BR-R04", "Product state transitions only as defined in PRODUCT_LIFECYCLE", "Domain state machine", "FR-006"],
        ["BR-R05", "Evidence item requires source URL, provider id, retrieved_at; minimum 3 accepted evidence items for 'recommend approve'", "WF-01 validation node", "FR-009, FR-010"],
        ["BR-R06", "Approvals: requester cannot approve own request when a second eligible approver exists; owner may self-approve in single-person pilot with explicit 'sole operator' flag recorded", "Approval service", "FR-016, FR-020"],
        ["BR-R07", "Financial approvals (price, refund, payment, provider activation with cost) are owner-only", "Permission matrix", "FR-015, FR-021, FR-037"],
        ["BR-R08", "Order is `paid` only through a verified payment webhook", "Webhook handler", "FR-033"],
        ["BR-R09", "Refunds always require human approval; never automatic", "Approval service", "FR-037"],
        ["BR-R10", "Return requests outside window are flagged, not auto-rejected", "Support service", "FR-037"],
        ["BR-R11", "Providers default disabled/mock; live mode requires enabled=true and owner approval (existing ProviderPolicy validation)", "Provider registry", "FR-021"],
        ["BR-R12", "Agent runs stop at budget exhaustion (calls, tokens, IDR estimate)", "Graph budget guard", "FR-040"],
        ["BR-R13", "Storefront shows only `published` products of active categories", "Storefront query", "FR-028"],
        ["BR-R14", "Category nesting max depth 3; categories in use cannot be deleted", "Domain + schema RESTRICT", "FR-005"],
        ["BR-R15", "Product media: JPEG/PNG/WebP, <= 5 MB, <= 10 per product", "Media service", "FR-007"],
    ]), related=["05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md", "08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md"])

    doc(R + "MVP_REQUIREMENTS.md", "MVP Requirements", PM, tbl(["Release", "Must", "Should", "Could"], [
        [r, ", ".join(f[0] for f in FRS if f[5] == r and f[4] == "Must"), ", ".join(f[0] for f in FRS if f[5] == r and f[4] == "Should"), ", ".join(f[0] for f in FRS if f[5] == r and f[4] == "Could")]
        for r in ("MVP-1", "MVP-2", "Pilot")]) + "\n\nWon't (this cycle): see 02_PRODUCT_STRATEGY/PRODUCT_SCOPE.md.", related=["02_PRODUCT_STRATEGY/MVP_DEFINITION.md", "21_ROADMAP/MVP_ROADMAP.md"], reqs=ALL_FR)

    doc(R + "RELEASE_CRITERIA.md", "Release Criteria", QA, tbl(["Release", "Functional", "Quality", "Governance"], [
        ["MVP-1", "All MVP-1 Must FR ACs pass", "Unit+API+graph tests green on CPython and pywrangler dev; no Critical/High security findings", "Owner approves staging deployment and D1 migration"],
        ["MVP-2", "All MVP-2 Must FR ACs pass; >= 1 approved product", "Accessibility AA on storefront; p95 targets met on staging", "Owner approves production deployment + DNS"],
        ["Pilot", "All Pilot Must FR ACs pass", "E2E purchase flow passes with payment sandbox; incident runbook rehearsed", "Legal review done; payment provider approved; supplier readiness; GO_LIVE_READINESS signed"],
    ]), related=["18_TESTING_QUALITY/RELEASE_QUALITY_GATE.md", "21_ROADMAP/GO_LIVE_READINESS.md"])

    doc(R + "FEATURE_PRIORITIZATION.md", "Feature Prioritization (MoSCoW)", PM, tbl(["FR", "Title", "MoSCoW", "Release", "Rationale"], [
        (f[0], f[1], f[4], f[5], f[3]) for f in FRS]) + "\n\n**Won't have (this cycle):** loyalty, coupons engine, affiliate, native apps, ads automation, automated supplier purchasing, automated marketplace publishing, cross-border.",
        related=["02_PRODUCT_STRATEGY/PRODUCT_PRIORITIZATION.md"], reqs=ALL_FR)

    doc(R + "EDGE_CASES.md", "Edge Cases", QA, tbl(["ID", "Scenario", "Expected behaviour", "FR"], [
        ["EC-01", "Two approvers decide the same approval concurrently", "First write wins via conditional UPDATE ... WHERE status='pending'; second gets 409", "FR-016"],
        ["EC-02", "Supplier price changes between approval and publication", "Readiness gate re-reads offer; stale/changed -> re-approval needed", "FR-017"],
        ["EC-03", "Agent run resumed after 7 days", "Resume node re-reads offers/prices before side effects (SRC-009 guidance)", "FR-016"],
        ["EC-04", "Customer double-clicks 'Place order'", "Same Idempotency-Key -> one order", "FR-032"],
        ["EC-05", "Webhook arrives before order commit is visible", "Retry-safe: provider retries; handler returns 404 -> provider re-sends; or store pending event", "FR-033"],
        ["EC-06", "Webhook replayed", "Idempotent by provider event id; no duplicate status change", "FR-033"],
        ["EC-07", "D1 daily read limit reached (Free plan)", "Queries fail until 00:00 UTC; storefront serves cached responses + maintenance notice", "NFR-006"],
        ["EC-08", "Provider returns prompt-injection text", "Treated as data; never executed as instructions; flagged", "FR-009"],
        ["EC-09", "Category deactivated with published products", "Products hidden from storefront; ops warning", "FR-005"],
        ["EC-10", "Member suspended while holding pending approvals", "Approvals remain pending, reassigned to owner queue", "FR-003"],
        ["EC-11", "Variant out of stock after payment", "Order flagged exception; operator contacts customer; refund requires approval", "FR-025"],
        ["EC-12", "Clerk outage", "Ops unavailable (fail closed); storefront browsing unaffected", "FR-001"],
    ]), related=["05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md"])

    doc(R + "ERROR_AND_RECOVERY_REQUIREMENTS.md", "Error and Recovery Requirements", "Backend Architect", tbl(["ID", "Error class", "User-facing behaviour", "System behaviour", "Recovery"], [
        ["ER-01", "Authentication failure", "Redirect to sign-in; keep unsaved form locally", "401 with code; audit denial (rate-limited)", "Re-auth"],
        ["ER-02", "Authorization failure", "'Anda tidak memiliki akses' message", "403; audit", "Request access from owner"],
        ["ER-03", "Validation error", "Field-level messages in Bahasa Indonesia", "422 with field errors", "Correct input"],
        ["ER-04", "Conflict/state transition", "Explain current state, offer refresh", "409", "Refresh and retry"],
        ["ER-05", "Provider failure/timeout", "Run shows 'sumber data tidak tersedia'", "Bounded retries; fallback to mock or halt", "Retry later / manual evidence"],
        ["ER-06", "Budget exhausted", "Run halted with budget reason", "No further calls", "Owner raises budget (approval)"],
        ["ER-07", "Quota exceeded (Cloudflare Free)", "Maintenance notice", "Fail closed for writes", "Wait for reset / owner decision on paid plan"],
        ["ER-08", "Unexpected server error", "Generic message + correlation id", "500; structured log", "Incident process if repeated"],
    ]), related=["08_BACKEND_ARCHITECTURE/ERROR_HANDLING.md", "15_API_CONTRACTS/API_ERROR_MODEL.md"])

    # ---------------- 06 UX/UI ----------------
    doc(U + "UX_STRATEGY.md", "UX Strategy", UXA, f"""
## Two experience areas (ADR-011)
{tbl(["Area", "Users", "Primary UX goal", "Style"], [
    ["ZOVRENA Store", "Customers (mobile-first)", "Trust and effortless purchase", "Calm, airy, product-led, Bahasa Indonesia"],
    ["ZOVRENA Ops", "Operators (desktop-first, tablet OK)", "Fast, safe, evidence-backed decisions", "Dense, data-first, explicit states, keyboard-friendly"],
])}

## UX principles
{ol(["Show the truth about state (stale, pending, mock) explicitly.", "Every sensitive action shows consequences before confirmation (old vs new price, margin impact).", "Agent output is visually distinct (label 'Draf AI') and always attributable to sources.", "Progressive disclosure: summary first, evidence on demand.", "Error messages say what happened and what to do next."])}
""", related=["06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md", "22_DECISION_RECORDS/ADR-011-experience-separation.md"])

    doc(U + "INFORMATION_ARCHITECTURE.md", "Information Architecture", UXA, f"""
## Store
```
/                       Homepage (SCR-C01)
/kategori               Category listing (SCR-C02)
/kategori/:slug         Product listing (SCR-C04)
/cari?q=                Search results (SCR-C03)
/produk/:slug           Product detail + gallery (SCR-C05/C06)
/keranjang              Cart (SCR-C07)
/checkout               Checkout (SCR-C08)
/pesanan/:id/pembayaran Payment status (SCR-C09)
/pesanan/:id            Confirmation / tracking (SCR-C10/C11)
/akun                   Account (SCR-C12)
/akun/pesanan           Purchase history (SCR-C13)
/bantuan                Support (SCR-C14)
/pengembalian           Returns & refunds (SCR-C15)
/kebijakan-privasi, /syarat-ketentuan  Legal
```

## Ops (`/ops`)
```
/ops/login, /ops/onboarding, /ops/setup
/ops                     Executive dashboard
/ops/products, /ops/products/:id, /ops/categories
/ops/research, /ops/research/:id
/ops/suppliers, /ops/suppliers/:id, /ops/suppliers/:id/qualification
/ops/pricing/margin
/ops/approvals, /ops/approvals/:id
/ops/agent-runs, /ops/agent-runs/:id
/ops/orders, /ops/fulfillments, /ops/analytics
/ops/admin/providers, /ops/admin/members, /ops/admin/audit, /ops/settings
```
Hosting decision for the ops surface (same domain path vs `ops.zovrena.biz.id` subdomain) is open (DOMAIN_AND_DNS.md).
""", related=["06_UX_UI_DESIGN/SITEMAP.md", "09_FRONTEND_ARCHITECTURE/ROUTING_STRATEGY.md"])

    doc(U + "SITEMAP.md", "Sitemap", UXA, f"""
```mermaid
graph TD
  H[Homepage C01] --> CL[Categories C02] --> PL[Product listing C04] --> PD[Product detail C05]
  H --> SR[Search C03] --> PD
  PD --> G[Gallery C06]
  PD --> CA[Cart C07] --> CO[Checkout C08] --> PS[Payment status C09] --> OC[Confirmation C10] --> OT[Tracking C11]
  H --> AC[Account C12] --> PH[Purchase history C13] --> OT
  H --> SU[Support C14]
  OT --> RT[Returns C15]
```
```mermaid
graph TD
  L[Login O01] --> ON[Onboarding O02] --> WS[Workspace setup O03] --> D[Dashboard O04]
  D --> PC[Catalog O05] --> PDM[Product mgmt O06]
  D --> CM[Categories O07]
  D --> RS[Research O08] --> OPP[Opportunity O09] --> AQ[Approval queue O17]
  D --> SD[Suppliers O10] --> SP[Supplier profile O11] --> SQ[Qualification O12] --> AQ
  D --> MC[Margin O13] --> AQ
  AQ --> PA[Product approval O14]
  D --> AR[Agent runs O15] --> ARD[Run detail O16]
  D --> OO[Orders O18] --> FM[Fulfillment O19]
  D --> AN[Analytics O20]
  D --> PR[Providers O21]
  D --> RP[Members O22]
  D --> AU[Audit O23]
  D --> ST[Settings O24]
```
""", related=["06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md"])

    doc(U + "NAVIGATION_MODEL.md", "Navigation Model", UXA, f"""
## Store
Mobile: top bar (logo, search, cart badge) + bottom nav (Beranda, Kategori, Keranjang, Akun). Desktop: header with category menu. Breadcrumbs on listing/PDP. Footer: policies, support, business identity.

## Ops
Left sidebar grouped by job: **Overview** (Dashboard, Approvals [badge]), **Catalog** (Products, Categories), **Sourcing** (Research, Suppliers, Margin), **Agents** (Runs), **Orders** (Orders, Fulfillment), **Insight** (Analytics), **Admin** (Providers, Members, Audit, Settings). Items hidden when the role lacks permission (UI convenience only; server enforces). Global command palette (Ctrl/Cmd+K) for search by ID.
""", related=["06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md", "16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md"])

    flows = [
        ("UF-01", "Owner onboarding", "SCR-O01 > O02 > O03 > O04", "FR-001, FR-002"),
        ("UF-02", "Research to approval", "SCR-O08 > O15 > O16 > O09 > O17 > O14", "FR-008..FR-010, FR-016"),
        ("UF-03", "Supplier qualification", "SCR-O10 > O11 > O12 > O17", "FR-011, FR-012"),
        ("UF-04", "Margin and price change", "SCR-O13 > O17", "FR-014, FR-015"),
        ("UF-05", "Publish product", "SCR-O06 > O14 > (C05 visible)", "FR-017"),
        ("UF-06", "Provider activation / kill", "SCR-O21 > O17", "FR-021"),
        ("UF-07", "Customer purchase", "SCR-C01 > C04/C03 > C05 > C07 > C08 > C09 > C10", "FR-028..FR-033"),
        ("UF-08", "Order tracking", "SCR-C11 (via link or C13)", "FR-034"),
        ("UF-09", "Support ticket", "SCR-C14 > (O18 reply)", "FR-036, FR-038"),
        ("UF-10", "Return request", "SCR-C15 > O17", "FR-037"),
        ("UF-11", "Order exception", "SCR-O19 > O18", "FR-025, FR-026"),
        ("UF-12", "Member management", "SCR-O22", "FR-003"),
    ]
    doc(U + "USER_FLOW_CATALOG.md", "User Flow Catalog", PD, tbl(["ID", "Flow", "Screens", "Requirements"], flows), related=["06_UX_UI_DESIGN/UX_FLOWS.md"], reqs=ALL_FR)

    doc(U + "UX_FLOWS.md", "UX Flows (detailed)", PD, f"""
## UF-02 Research to approval
```mermaid
flowchart TD
  A[O08: New research request form] -->|submit, Idempotency-Key| B[Run created - status running]
  B --> C[O15: Run list shows progress]
  C --> D{{Run outcome}}
  D -->|waiting_approval| E[O09: Opportunity detail - score, breakdown, evidence, margin]
  D -->|halted_budget / failed| F[O16: Run detail - error, retry guidance]
  E -->|Send for approval| G[O17: Queue item]
  G --> H{{Owner decision}}
  H -->|approve + note| I[Run resumes -> product approved -> toast + audit]
  H -->|reject + note| J[Product rejected]
  H -->|request more evidence| K[New run linked to same research]
```

## UF-07 Customer purchase (mobile)
```mermaid
flowchart LR
  P[PDP: select variant] --> Q{{Offer fresh?}}
  Q -->|no| R[Add-to-cart disabled + 'sedang dikonfirmasi']
  Q -->|yes| S[Add to cart -> bottom sheet 'Lihat keranjang']
  S --> T[Cart: qty, total incl. est. shipping]
  T --> U[Checkout: contact, address, shipping option]
  U --> V[Review total -> Place order]
  V --> W{{Payment provider enabled?}}
  W -->|yes| X[Payment page/instructions] --> Y[Status polling + webhook]
  W -->|no| Z[Clear notice: pembayaran belum aktif]
```

## UF-04 Price change
Margin calculator -> 'Ajukan perubahan harga' -> confirmation dialog shows old price, new price, contribution old/new, margin floor check -> creates approval -> owner sees diff in queue -> approve -> price applied with valid_from timestamp.
""", related=["06_UX_UI_DESIGN/USER_FLOW_CATALOG.md", "12_LANGGRAPH/INTERRUPT_AND_RESUME.md"], reqs=["FR-008", "FR-015", "FR-016", "FR-030", "FR-032"])

    def screen_block(s, area):
        sid, name, purpose, user, primary, secondary, perm, frs = s
        return f"""### {sid} {name}
{tbl(["Aspect", "Specification"], [
    ["Purpose", purpose], ["Target user", user], ["Primary action", primary], ["Secondary actions", ", ".join(secondary)],
    ["Permission", perm], ["Related requirements", ", ".join(frs)],
    ["Related acceptance criteria", ", ".join(a for a, fr, _ in acs if fr in frs)],
])}
"""
    doc(U + "UI_UX_SPECIFICATION.md", "UI/UX Screen Specification", UXA, "## A. Customer commerce experience\n\n" + "\n".join(screen_block(s, "C") for s in CUSTOMER_SCREENS) + "\n## B. Internal commerce operations\n\n" + "\n".join(screen_block(s, "O") for s in OPS_SCREENS) + "\nLayout, components, data, states, responsive and accessibility details per screen: WIREFRAME_SPECIFICATIONS.md.",
        related=["06_UX_UI_DESIGN/WIREFRAME_SPECIFICATIONS.md", "05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md"], reqs=ALL_FR)

    WF = {
        "SCR-C01": ("Header (logo, search, cart) / Hero with value statement + trust strip (pengiriman, retur, dukungan) / Featured categories grid / Curated products row / 'Mengapa ZOVRENA' / Footer", "ProductCard, CategoryTile, TrustBadge", "GET storefront/categories, products?featured=1", "Skeleton cards", "'Produk segera hadir' + support link (no products published)", "Cached fallback message", "1 col mobile, 2-4 col desktop", "Hero text not in image; skip link"),
        "SCR-C02": ("Header / Category tree list with counts / Footer", "CategoryTile, Breadcrumb", "GET storefront/categories", "Skeleton list", "'Belum ada kategori'", "Retry button", "List mobile, grid desktop", "Headings hierarchy"),
        "SCR-C03": ("Search bar (sticky) / Filter chips / Result grid / Pagination", "SearchInput, FilterChip, ProductCard", "GET storefront/search", "Skeleton grid", "No result: suggestions + categories", "Retry", "Filters in bottom sheet on mobile", "Results count announced via aria-live"),
        "SCR-C04": ("Breadcrumb / Title + count / Sort + filter / Product grid / Load more", "ProductCard, SortSelect, PriceFilter", "GET storefront/products?category=", "Skeleton", "'Belum ada produk di kategori ini'", "Retry", "2 col mobile, 4 desktop", "Card is single link; price read as 'Rp128.000'"),
        "SCR-C05": ("Gallery / Title, price, variant selector / Stock freshness state / Shipping estimate / Add to cart (sticky on mobile) / Specs / Return summary / Support CTA", "Gallery, VariantSelector, PriceTag, StockState, StickyCTA", "GET storefront/products/{slug}", "Skeleton blocks", "404 page with search", "Stale offer: disabled CTA", "Sticky CTA bottom on mobile; 2-column desktop", "Variant radios labeled; contrast AA"),
        "SCR-C06": ("Full-screen modal / Image / Thumbnails / Close", "GalleryModal", "media list", "Blur placeholder", "Placeholder image", "Broken image fallback", "Swipe mobile, arrows desktop", "Focus trap, Esc closes, alt text"),
        "SCR-C07": ("Item list (image, name, variant, qty stepper, price) / Price-change notices / Summary / Checkout button", "CartItem, QtyStepper, Notice, Summary", "GET/PUT storefront/cart", "Skeleton", "'Keranjang kosong' + browse CTA", "Item unavailable notice", "Single column", "Stepper buttons labeled"),
        "SCR-C08": ("Contact / Address (province-city-district) / Shipping option / Order review / Place order", "Form, AddressFields, RadioGroup, Summary", "POST storefront/checkout", "Button spinner, disabled during submit", "-", "Field errors + top summary", "Single column", "Labels, error association, autocomplete attributes"),
        "SCR-C09": ("Order number / Amount / Payment instructions or provider redirect / Status badge / Refresh", "StatusBadge, CopyField, Timer", "GET storefront/orders/{id}/payment", "Polling indicator", "-", "Expired/failed with retry", "Single column", "Status changes announced aria-live"),
        "SCR-C10": ("Success message / Order summary / Next steps / Track + create account CTA", "SuccessPanel, Summary", "GET storefront/orders/{id}", "Skeleton", "-", "Order not found", "Single column", "Focus moves to heading"),
        "SCR-C11": ("Timeline (paid, processed, shipped, delivered) / Courier + AWB copy / Support + return CTA", "Timeline, CopyField", "GET storefront/orders/{id}/tracking", "Skeleton", "'Menunggu pengiriman'", "Tracking unavailable", "Single column", "Ordered list semantics"),
        "SCR-C12": ("Profile / Addresses / Consent settings / Data deletion request / Sign out", "Form, AddressCard, Toggle", "GET storefront/me", "Skeleton", "-", "Save error", "Single column", "Toggle has text state"),
        "SCR-C13": ("Order list (date, total, status) / Buy again", "OrderRow", "GET storefront/me/orders", "Skeleton", "'Belum ada pesanan'", "Retry", "Cards mobile, table desktop", "Table headers"),
        "SCR-C14": ("FAQ accordion / Ticket form (order optional) / Contact channels / Ticket confirmation", "Accordion, Form", "POST storefront/support-tickets", "Submit spinner", "-", "Field errors", "Single column", "Accordion buttons aria-expanded"),
        "SCR-C15": ("Policy text / Eligibility checker / Return request form", "PolicyText, Form", "POST storefront/return-requests", "Spinner", "-", "Outside window: accepted + review notice", "Single column", "Plain language"),
        "SCR-O01": ("Centered card / Clerk sign-in component / Environment badge (DEV/STAGING/PROD)", "AuthCard, EnvBadge", "Clerk", "Clerk loader", "-", "Auth error message", "Same", "Clerk component a11y verified in spike"),
        "SCR-O02": ("Stepper (5 steps) / Step content / Back-Next", "Stepper, Form", "POST workspaces, PATCH settings", "Step spinner", "-", "Inline errors", "Single column", "Step status announced"),
        "SCR-O03": ("Workspace form / Defaults / Invite section", "Form", "PATCH settings, POST members", "Spinner", "-", "Errors", "Single column", "-"),
        "SCR-O04": ("KPI row (PFO, margin, refund rate, on-time) / Pending approvals list / Alerts (stale offers, exceptions, provider budget) / Agent success", "KpiCard, ApprovalList, AlertList, Sparkline", "GET analytics/summary, approvals?status=pending", "Skeleton KPIs", "'Belum ada data pesanan' explanation", "Partial failure per widget", "4 col desktop, 1 col mobile", "KPI values with text, not color only"),
        "SCR-O05": ("Filters (status, category, supplier, stale) / Data table / Bulk actions / Create", "DataTable, FilterBar, StatusBadge", "GET products", "Table skeleton", "Empty + 'Mulai riset produk' CTA", "Retry", "Horizontal scroll on tablet", "Sortable headers aria-sort"),
        "SCR-O06": ("Header (status, actions) / Tabs: Detail, Variants, Media, Suppliers & offers, Content draft, History", "Tabs, Form, MediaUploader, AiDraftPanel, AuditTimeline", "GET/PATCH products/{id}, media", "Skeleton", "-", "Save conflict (409) banner", "Tabs collapse to select on mobile", "Tab keyboard navigation"),
        "SCR-O07": ("Tree view / Detail panel", "TreeView, Form", "GET/POST/PATCH categories", "Skeleton", "Empty + create", "In-use delete refusal", "Stacked on mobile", "Tree keyboard pattern"),
        "SCR-O08": ("New request form (keyword/category, price band, constraints, budget) / Runs table", "Form, DataTable, BudgetField", "POST research/requests, GET research/requests", "Spinner", "Empty + example request", "Provider disabled notice", "Stacked", "-"),
        "SCR-O09": ("Score header (0-100, recommendation) / Rubric breakdown table / Evidence list with provenance / Margin summary / Actions", "ScoreGauge (with number), RubricTable, EvidenceItem, MarginSummary", "GET research/{id}, evidence", "Skeleton", "-", "Evidence fetch error", "Stacked", "Gauge has numeric text"),
        "SCR-O10": ("Filters / Supplier table (status, score, lead time, last checked)", "DataTable", "GET suppliers", "Skeleton", "Empty + add", "Retry", "Scroll", "-"),
        "SCR-O11": ("Header / Tabs: Profile, Offers (freshness badges), Qualification, Performance, History", "Tabs, OfferTable, FreshnessBadge", "GET suppliers/{id}, offers", "Skeleton", "No offers", "Retry", "Tabs->select", "-"),
        "SCR-O12": ("Checklist (mandatory marked) / Evidence attachments / WF-02 summary (AI draft label) / Score / Submit", "Checklist, AiDraftPanel, ScoreBadge", "POST qualifications", "Spinner", "-", "Missing items list", "Stacked", "Checklist uses fieldset/legend"),
        "SCR-O13": ("Inputs (price, costs, fees, return reserve) / Results (total cost, contribution, margin %, floor check) / Scenario save / Propose price change", "MoneyInput, ResultPanel", "POST pricing/margin-calculations", "Inline", "-", "Validation errors", "Stacked", "Results in live region"),
        "SCR-O14": ("Readiness checklist (green/red with reasons) / Summary / Approve-Reject with mandatory note", "ReadinessList, DecisionForm", "GET products/{id}, POST approvals/{id}/decision", "Skeleton", "-", "Not-ready reasons", "Stacked", "Status icons + text"),
        "SCR-O15": ("Filters (workflow, status, date) / Runs table (status, duration, cost est., interrupts)", "DataTable, StatusBadge", "GET agent-runs", "Skeleton", "Empty", "Retry", "Scroll", "-"),
        "SCR-O16": ("Header (status, thread_id, correlation_id) / Node timeline / State snapshot (redacted JSON) / Evidence / Errors / Usage", "Timeline, JsonViewer, UsagePanel", "GET agent-runs/{id}", "Skeleton", "-", "Load error", "Stacked", "JSON viewer keyboard accessible"),
        "SCR-O17": ("Filter tabs by type / Queue list (age, risk, requester) / Detail drawer with diff + evidence / Decision form", "QueueList, DiffView, DecisionForm", "GET approvals, POST decision", "Skeleton", "'Tidak ada persetujuan tertunda'", "409 already decided", "Drawer full-screen on mobile", "Drawer focus management"),
        "SCR-O18": ("Order table / Order detail drawer (items, payment ref, fulfillment, tickets) / Transition form / Support reply editor with AI draft", "DataTable, Drawer, AiDraftPanel", "GET orders, POST transitions, draft-replies", "Skeleton", "Empty", "Transition 409", "Scroll", "-"),
        "SCR-O19": ("Exception filters / Fulfillment table (ETA, status, exception) / Update tracking form", "DataTable, Form", "GET/PATCH fulfillments", "Skeleton", "Empty", "Retry", "Scroll", "-"),
        "SCR-O20": ("Report selector / Date range / Charts with data tables / Export", "Chart (with table alternative), DateRange", "GET analytics/*", "Skeleton", "No data explanation", "Retry", "Stacked", "Every chart has tabular alternative"),
        "SCR-O21": ("Provider table (capability, enabled, mode, limits, usage, cost class) / Activation request / Kill switch (confirm)", "DataTable, ConfirmDialog", "GET providers, usage; POST activation/kill", "Skeleton", "-", "Errors", "Scroll", "Kill switch requires typed confirmation"),
        "SCR-O22": ("Members table / Invite form / Role change / Suspend", "DataTable, Form, ConfirmDialog", "GET/POST/PATCH admin/members", "Skeleton", "Only owner", "403 for disallowed role grant", "Scroll", "-"),
        "SCR-O23": ("Search filters (actor, action, resource, correlation, date) / Event table / Event detail", "DataTable, JsonViewer", "GET admin/audit-events", "Skeleton", "No events", "Retry", "Scroll", "-"),
        "SCR-O24": ("Sections: Commerce policy, Freshness, Approvals SLA, Legal pages, Notifications", "Form", "GET/PATCH settings", "Skeleton", "-", "Validation", "Stacked", "-"),
    }
    blocks = []
    for s in CUSTOMER_SCREENS + OPS_SCREENS:
        lay, comp, data, load, empty, err, resp, a11y = WF[s[0]]
        blocks.append(f"### {s[0]} {s[1]}\n" + tbl(["Aspect", "Specification"], [
            ["Information hierarchy / layout regions", lay], ["Components", comp], ["Data requirements", data],
            ["Loading state", load], ["Empty state", empty], ["Error state", err], ["Responsive behaviour", resp],
            ["Accessibility", a11y], ["Permission", s[6]]]) + "\n")
    doc(U + "WIREFRAME_SPECIFICATIONS.md", "Wireframe Specifications", PD, "Text wireframes (layout regions top-to-bottom). Visual mockups are a later design task.\n\n```\nSCR-C05 Product detail (mobile 360px)\n+--------------------------------+\n| < Back      ZOVRENA     [cart] |\n| [   gallery image 1/5      ]   |\n| Title (2 lines max)            |\n| Rp128.000   (variant: Hitam)   |\n| [o Hitam] [o Putih]            |\n| Stok tersedia - dicek 3 jam lalu|\n| Est. ongkir Rp9.000-15.000     |\n| Spesifikasi  v                 |\n| Kebijakan retur  v             |\n|--------------------------------|\n| [  Tambah ke keranjang  ]      |  <- sticky\n+--------------------------------+\n```\n\n" + "\n".join(blocks),
        related=["06_UX_UI_DESIGN/UI_UX_SPECIFICATION.md", "06_UX_UI_DESIGN/COMPONENT_LIBRARY.md"], reqs=ALL_FR)

    doc(U + "DESIGN_DIRECTION.md", "Design Direction (proposal)", PD, f"""
## Mood
Store: warm-neutral, clean, honest ("toko yang rapi dan jujur"). Ops: neutral, high-contrast, information-dense.

## Proposed visual identity (pending owner approval)
- Primary: deep teal (trust, calm) ; Accent: warm amber (action, Indonesian warmth) ; Neutrals: warm greys.
- Typography: one open-source sans with good Latin coverage (e.g. Inter or Plus Jakarta Sans - both OFL; Plus Jakarta Sans has local relevance).
- Imagery: real product photos on neutral backgrounds; no stock lifestyle images with unclear licenses.
- Iconography: one open-source outline icon set.

No logo is proposed here; logo design is an open brand task.
""", related=["06_UX_UI_DESIGN/COLOR_TOKENS.md", "06_UX_UI_DESIGN/TYPOGRAPHY.md", "01_BRAND_BUSINESS/BRAND_IDENTITY.md"], questions=["Approve color and font direction?"])

    doc(U + "DESIGN_SYSTEM.md", "Design System", DSE, f"""
## Structure
Tokens (color, type, spacing, radius, shadow, motion) -> primitives (Button, Input, Badge...) -> patterns (DataTable, DecisionForm, AiDraftPanel) -> screens. Tokens are CSS custom properties so they work with any frontend approach chosen in 09_FRONTEND_ARCHITECTURE.

## Theming
`data-surface="store"` and `data-surface="ops"` switch density and some tokens (ops uses compact spacing scale).

## Governance
New components require: purpose, states (default/hover/focus/active/disabled/loading/error), a11y notes, usage do/don't.
""", related=["06_UX_UI_DESIGN/COLOR_TOKENS.md", "06_UX_UI_DESIGN/COMPONENT_LIBRARY.md", "06_UX_UI_DESIGN/SPACING_AND_LAYOUT.md"])

    doc(U + "COLOR_TOKENS.md", "Color Tokens (proposal)", DSE, tbl(["Token", "Value", "Use", "Contrast note"], [
        ["--color-primary-700", "#0F5E5A", "Primary buttons, links (store)", "White text on it >= 4.5:1 (verify with tool)"],
        ["--color-primary-50", "#E8F3F2", "Subtle backgrounds", "-"],
        ["--color-accent-500", "#E0A12B", "Highlights, badges (not text on white)", "Use dark text on it"],
        ["--color-neutral-900", "#1F1D1A", "Body text", "-"],
        ["--color-neutral-600", "#5E5A54", "Secondary text", "Check >= 4.5:1 on white"],
        ["--color-neutral-100", "#F4F2EF", "Surface", "-"],
        ["--color-success-700", "#1E6B3A", "Success states", "-"],
        ["--color-warning-700", "#8A5A00", "Stale/pending states", "-"],
        ["--color-danger-700", "#A3261F", "Errors, destructive", "-"],
        ["--color-ai-600", "#5B4BB7", "'Draf AI' label/border", "-"],
    ]) + "\n\nAll contrast ratios must be verified with a contrast checker before adoption; values are a starting proposal. Status never relies on color alone.", related=["06_UX_UI_DESIGN/DESIGN_DIRECTION.md", "06_UX_UI_DESIGN/ACCESSIBILITY.md"])

    doc(U + "TYPOGRAPHY.md", "Typography", DSE, tbl(["Token", "Size / line-height", "Weight", "Use"], [
        ["--text-display", "32/40 (store desktop), 26/34 mobile", "700", "Hero"],
        ["--text-h1", "24/32", "700", "Page titles"],
        ["--text-h2", "20/28", "600", "Section titles"],
        ["--text-body", "16/24", "400", "Body (store minimum 16px)"],
        ["--text-body-sm", "14/20", "400", "Ops tables, secondary"],
        ["--text-caption", "12/16", "500", "Labels, badges"],
        ["--text-mono", "13/20", "400", "IDs, JSON, correlation ids"],
    ]) + "\n\nFont: open-source sans (OFL), self-hosted or via a privacy-friendly CDN; numerals tabular in tables and prices.", related=["06_UX_UI_DESIGN/DESIGN_SYSTEM.md"])

    doc(U + "SPACING_AND_LAYOUT.md", "Spacing and Layout", DSE, f"""
- Base unit 4 px. Scale: 4, 8, 12, 16, 24, 32, 48, 64.
- Store container max 1200 px; gutters 16 px mobile, 24 px desktop.
- Ops: sidebar 240 px (collapsible to 64 px), content max 1440 px, compact density (row height 40 px).
- Breakpoints: sm 360, md 768, lg 1024, xl 1280.
- Touch targets >= 44x44 px (store), >= 32 px (ops desktop) while keeping 24 px minimum per WCAG 2.2 target size.
""", related=["06_UX_UI_DESIGN/RESPONSIVE_DESIGN.md"])

    doc(U + "COMPONENT_LIBRARY.md", "Component Library", DSE, tbl(["Component", "Surface", "Variants/States", "Notes"], [
        ["Button", "both", "primary, secondary, ghost, destructive; loading, disabled", "Destructive requires confirm"],
        ["Input / MoneyInput", "both", "default, error, disabled", "MoneyInput formats IDR, stores integer"],
        ["Select / RadioGroup / Checkbox / Toggle", "both", "-", "Native elements preferred"],
        ["ProductCard", "store", "default, out-of-stock, stale", "Single link target"],
        ["Gallery / GalleryModal", "store", "-", "Focus trap"],
        ["VariantSelector", "store", "available, unavailable", "Radio semantics"],
        ["PriceTag", "both", "normal, changed", "Shows old price only for real changes"],
        ["StockState / FreshnessBadge", "both", "fresh, stale, unknown", "Text + icon"],
        ["StatusBadge", "both", "per state machine", "Consistent wording"],
        ["DataTable", "ops", "sortable, selectable, empty, loading", "Server pagination"],
        ["FilterBar", "ops", "-", "URL-synced filters"],
        ["DecisionForm", "ops", "approve, reject, request changes", "Note mandatory"],
        ["DiffView", "ops", "-", "Old vs new values"],
        ["AiDraftPanel", "ops", "draft, edited, accepted", "Label 'Draf AI', sources list"],
        ["EvidenceItem", "ops", "accepted, rejected", "Provider, URL, retrieved_at, confidence"],
        ["Timeline", "both", "-", "Ordered list"],
        ["JsonViewer", "ops", "-", "Redacted values shown as ***"],
        ["ConfirmDialog", "both", "standard, typed confirmation", "Focus management"],
        ["Toast / Notice / Banner", "both", "info, success, warning, error", "aria-live"],
        ["EnvBadge", "ops", "DEV, STAGING, PROD", "Always visible"],
    ]), related=["06_UX_UI_DESIGN/DESIGN_SYSTEM.md", "09_FRONTEND_ARCHITECTURE/COMPONENT_ARCHITECTURE.md"])

    doc(U + "INTERACTION_PATTERNS.md", "Interaction Patterns", UXA, ul([
        "**Optimistic UI only for reversible, low-risk actions** (e.g. cart quantity). Never for approvals, prices, orders.",
        "**Confirm-with-consequence** dialogs for sensitive actions: show impact (price diff, margin, affected orders).",
        "**Typed confirmation** for kill switch and destructive admin actions.",
        "**Idempotent submit**: buttons disable on submit; client generates Idempotency-Key per form instance.",
        "**Polling with backoff** for agent run and payment status (2s, 4s, 8s, max 30s); stop when terminal.",
        "**Undo** only where the backend supports reversal (e.g. pause product), otherwise none.",
        "**Keyboard shortcuts** in ops: `/` search, `g a` approvals, `j/k` table navigation.",
    ]), related=["06_UX_UI_DESIGN/FORM_DESIGN.md"])

    doc(U + "FORM_DESIGN.md", "Form Design", UXA, ul([
        "Labels above fields; required fields marked with text '(wajib)' not only an asterisk.",
        "Validate on blur and on submit; server errors mapped to fields via `errors[].field`.",
        "Address fields: province -> city/regency -> district -> postal code; free-text line for street.",
        "Phone: Indonesian format guidance '08xx / +62'; normalize server-side to E.164.",
        "Money inputs: 'Rp' prefix, thousand separators while typing, stored as integer.",
        "Long forms (qualification) autosave drafts every 10 s to local storage; server save explicit.",
        "Never clear user input on error.",
    ]), related=["09_FRONTEND_ARCHITECTURE/FORM_AND_VALIDATION.md"])

    doc(U + "TABLE_AND_DATA_DISPLAY.md", "Table and Data Display", UXA, ul([
        "Server-side pagination (cursor), default 25 rows, URL-synced filters/sort.",
        "Numbers right-aligned with tabular numerals; money as 'Rp1.250.000'.",
        "Dates: relative ('3 jam lalu') with absolute tooltip in Asia/Jakarta.",
        "IDs truncated with copy button; full ID in monospace on hover/focus.",
        "Status columns use StatusBadge with text.",
        "Charts always paired with a data table toggle.",
        "PII columns (phone, address) masked by default; reveal requires permission and is audited.",
    ]), related=["06_UX_UI_DESIGN/COMPONENT_LIBRARY.md", "16_SECURITY_GOVERNANCE/DATA_PRIVACY.md"])

    doc(U + "EMPTY_LOADING_ERROR_STATES.md", "Empty, Loading and Error States", UXA, tbl(["State", "Pattern", "Copy example (ID)"], [
        ["Initial loading", "Skeleton matching final layout (no spinners for full pages)", "-"],
        ["Action loading", "Button spinner + disabled", "Menyimpan..."],
        ["Empty (first use)", "Explain + primary CTA", "Belum ada produk. Mulai dengan riset produk pertama Anda."],
        ["Empty (filtered)", "Explain + clear filters", "Tidak ada hasil untuk filter ini."],
        ["Stale data", "Warning badge + disabled dependent action", "Data harga sudah lebih dari 72 jam. Perbarui penawaran supplier."],
        ["Mock mode", "Info banner on ops and checkout", "Mode simulasi: penyedia eksternal tidak aktif."],
        ["Recoverable error", "Inline message + retry", "Gagal memuat. Coba lagi."],
        ["Fatal error", "Error page + correlation id + support", "Terjadi kesalahan. Kode referensi: 7f3a..."],
        ["Permission denied", "Explain + who to ask", "Anda tidak memiliki akses. Hubungi pemilik workspace."],
        ["Quota exceeded", "Maintenance banner", "Layanan sedang dibatasi sementara. Silakan coba lagi nanti."],
    ]), related=["05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md"])

    doc(U + "RESPONSIVE_DESIGN.md", "Responsive Design", UXA, tbl(["Surface", "360-767", "768-1023", ">= 1024"], [
        ["Store", "Primary target; bottom nav; sticky CTA; 2-col grid", "3-col grid", "Header nav; 4-col grid; 2-col PDP"],
        ["Ops", "Read-only friendly (approvals usable); tables -> cards", "Collapsed sidebar; horizontal table scroll", "Full layout"],
    ]) + "\n\nPerformance budget for store mobile: LCP < 2.5 s on 4G mid-range device (PERFORMANCE_STRATEGY).", related=["09_FRONTEND_ARCHITECTURE/PERFORMANCE_STRATEGY.md"], reqs=["FR-028", "FR-030"])

    doc(U + "ACCESSIBILITY.md", "Accessibility", UXA, f"""
Target: **WCAG 2.2 AA** (NFR-010).

{ul(["Semantic HTML landmarks (header, nav, main, footer); one h1 per page.", "Keyboard operable everything; visible focus ring (2 px, contrast >= 3:1).", "Text contrast >= 4.5:1; large text >= 3:1; status not color-only.", "Images: meaningful alt text from product data; decorative images alt=''.", "Forms: programmatic labels, aria-describedby for errors, autocomplete tokens.", "Dynamic updates (cart, payment status, run status) via aria-live polite.", "Target size >= 24x24 CSS px (WCAG 2.2 2.5.8).", "Respect prefers-reduced-motion.", "Language attribute lang='id' on store, lang='en' or 'id' on ops per content.", "Charts have data tables."])}

Testing: axe-core in E2E, manual keyboard pass, screen reader smoke test (NVDA/TalkBack) per release.
""", related=["18_TESTING_QUALITY/UI_UX_TESTING.md"])

    doc(U + "CONTENT_AND_MICROCOPY.md", "Content and Microcopy", WRITER, tbl(["Key", "Bahasa Indonesia", "Context"], [
        ["cta.add_to_cart", "Tambah ke keranjang", "PDP"],
        ["cta.checkout", "Lanjut ke pembayaran", "Cart"],
        ["cta.place_order", "Buat pesanan", "Checkout"],
        ["stock.fresh", "Stok tersedia - dicek {relative_time}", "PDP"],
        ["stock.stale", "Ketersediaan sedang dikonfirmasi", "PDP"],
        ["price.changed", "Harga berubah dari {old} menjadi {new}", "Cart"],
        ["payment.mock", "Pembayaran online belum aktif. Pesanan Anda tercatat dan tim kami akan menghubungi Anda.", "Checkout (mock mode)"],
        ["order.delay", "Pesanan Anda terlambat. Estimasi baru: {date}.", "Notification"],
        ["ops.ai_draft", "Draf AI - periksa sebelum digunakan", "AiDraftPanel"],
        ["ops.approval.note_required", "Catatan keputusan wajib diisi", "DecisionForm"],
        ["ops.provider.mock", "Mode simulasi - tidak ada panggilan ke penyedia eksternal", "Banner"],
        ["error.generic", "Terjadi kesalahan. Kode referensi: {correlation_id}", "Error page"],
    ]) + "\n\nStore copy follows BRAND_VOICE_AND_TONE. Message catalogs are keyed for future localization.", related=["01_BRAND_BUSINESS/BRAND_VOICE_AND_TONE.md"])

    doc(U + "USABILITY_TEST_PLAN.md", "Usability Test Plan", UXR, f"""
## Rounds
{tbl(["Round", "When", "Participants", "Tasks", "Success metric"], [
    ["R1 Ops prototype", "Before MVP-1 build of UI", "Owner + 1-2 operators", "Run research, review evidence, approve; qualify supplier; price change", "Task success >= 80%, no critical errors on approvals"],
    ["R2 Store prototype", "Before MVP-2", "5 participants matching personas (hypothesis)", "Find product, evaluate, add to cart, checkout (mock)", "Completion >= 80%; SUS >= 70"],
    ["R3 Pilot", "First 4 weeks", "Real customers (analytics + optional survey)", "-", "Checkout conversion, support contacts per order"],
])}
Method: moderated remote sessions, think-aloud, recorded only with consent; findings logged with severity (critical/major/minor).
""", related=["18_TESTING_QUALITY/UI_UX_TESTING.md", "04_CUSTOMER_EXPERIENCE/CUSTOMER_PERSONAS.md"])
