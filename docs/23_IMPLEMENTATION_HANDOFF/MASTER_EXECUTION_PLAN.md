# ZOVRENA Master Execution Plan

| Field | Value |
|---|---|
| Document ID | ZOV-23-010 |
| Version | 1.0 |
| Status | Owner direction locked; execution plan proposed |
| Owner role | Business Owner / Program Lead |
| Last updated | 2026-12-02 |

> This is an execution plan, not an authorization to perform production or external actions. All work starts with local/mock validation. Rp0-first remains mandatory. Paid resources, supplier contact, marketplace publication, production changes, and deployments require separate explicit owner approval.

## 1. Owner-approved direction

- Brand: ZOVRENA, physical-products brand under VORLANT.
- Sales-channel strategy: **hybrid** — marketplace channels plus ZOVRENA-owned storefront.
- Fulfillment strategy: **supplier-fulfilled**.
- Next stage: **MVP**.
- Engineering direction already recorded in the blueprint: Python-first, Cloudflare-first, LangGraph as the single orchestration engine, LangChain as supporting model/tool integration, deterministic code for money/permissions/inventory invariants, human approval for consequential actions, mock-first provider integration.

See [Decision Register](../00_FOUNDATION/DECISION_REGISTER.md) and [ADR-002](../22_DECISION_RECORDS/ADR-002-commerce-first.md).

## 2. Product release strategy

Hybrid is the business channel decision, not a requirement to activate every channel in one release.

| Release | Outcome | Scope | Explicitly excluded |
|---|---|---|---|
| T0 — Validation and readiness | A buildable, evidence-backed MVP scope | Repository/document consistency review; runtime compatibility spike; confirm current tests/toolchain; resolve blocking architecture questions; refine acceptance criteria | Production deployment, remote migrations, paid resources |
| MVP-1 — Operations core | Owner can operate the sourcing/research/approval workflow safely | Owner authentication boundary; workspace basics; supplier and offer records; product/category records; mock product research workflow; deterministic product score and margin; approval queue; audit log; tests | Live marketplace API, live supplier automation, payment capture, automated ordering |
| MVP-2 — Hybrid channel foundation | Prepare both channel surfaces with controlled manual operations | Owned storefront catalogue/read experience; marketplace listing and order references managed manually in seller centres; shared product facts and pricing controls; operator visibility for channel status | Automated marketplace publishing; automated sync; transactional checkout unless separately approved |
| Pilot — Supplier-fulfilled transaction validation | A small, controlled set of real orders can be fulfilled with accountable operations | One approved marketplace/channel and a limited set of qualified SKUs/supplier(s); manual supplier confirmation and order placement; shipment tracking; support, returns/refunds runbooks; economics and quality monitoring | Broad launch, unbounded catalogue, unattended agent execution |
| Post-pilot | Expand only after evidence | Add channel/SKU/supplier coverage based on contribution margin, defect/return rates, fulfilment reliability, and customer outcomes | Expansion based solely on agent recommendation or vanity metrics |

The owned storefront and marketplace channel can be prepared in parallel, while release activation remains staged by readiness and owner approval.

## 3. Workstreams and execution sequence

### Workstream A — Product and commercial validation
1. Select an initial product/category hypothesis using demand, competition, differentiation, shipping risk, and margin evidence.
2. Build a candidate SKU shortlist; do not publish or buy samples yet.
3. Research local supplier candidates using public evidence only.
4. Define supplier qualification evidence: legitimacy, product quality, dispatch time, tracking, packaging, price stability, written defect/return terms, and communication.
5. Model full unit economics: selling price less marketplace fees, payment costs, shipping subsidy, supplier cost, packaging/handling, expected returns/defects, and other variable costs.
6. Validate seller-of-record/legal obligations and the chosen marketplace's current policies before pilot.
7. Present any sample purchase, supplier outreach, negotiation, or commitment for explicit owner approval.

**Gate A:** no SKU or supplier is considered approved until evidence is reviewed and the owner accepts the selection.

### Workstream B — Runtime and architecture validation
1. Verify repository state and existing implementation before changing code.
2. Resolve the Python/toolchain mismatch and run the existing tests in a supported environment.
3. Run a local, Rp0 runtime spike for Python Workers compatibility and LangGraph async execution.
4. Test deterministic graph routing, state serialization, checkpoint persistence, interrupt/resume, and error handling to the extent supported by the selected runtime.
5. Confirm Cloudflare free-plan limits from current official documentation and actual test evidence. Do not assume a plan upgrade.
6. Keep LangGraph as the only agent orchestration engine; LangChain is a supporting integration layer inside nodes only.
7. Document pass/fail, constraints, measured resource use, and fallback options before implementation depends on the runtime.

**Gate B:** no production LangGraph dependency or paid runtime decision until the spike report is reviewed and the owner explicitly approves any cost.

### Workstream C — MVP-1 operations core
1. Establish reproducible local development and test commands.
2. Correct repository/toolchain issues and baseline tests.
3. Implement authentication and authorization boundaries fail-closed.
4. Implement workspace, category, product, supplier, and supplier-offer records.
5. Implement deterministic margin and product scoring logic with edge-case tests.
6. Implement mock-only product research workflow using LangGraph only after Gate B passes.
7. Implement approval queue, immutable/auditable decision events, and owner controls.
8. Add API and UI flows in small vertical slices; update acceptance matrix with evidence.
9. Test failures, retries, duplicate actions, permission boundaries, and audit completeness.

**Gate C:** MVP-1 acceptance criteria pass locally; no provider activation or production deployment implied.

### Workstream D — Hybrid channel foundation (MVP-2)
1. Define one canonical product record and channel-specific listing references.
2. Prepare owned storefront catalogue/read experience using approved product data.
3. Define manual marketplace listing SOP and manual seller-centre order capture.
4. Define channel-specific pricing, fees, availability, shipping promises, and customer disclosure fields.
5. Ensure product/price changes are auditable and require approval.
6. Test consistency between canonical product data, storefront display, and manually maintained marketplace references.

**Gate D:** both channel operating procedures and storefront catalogue pass acceptance; publishing and live transactions still require owner approval.

### Workstream E — Supplier-fulfilled pilot readiness
1. Choose one marketplace for the pilot only after policy/fee review.
2. Qualify one primary supplier and identify a backup where feasible.
3. Confirm written stock, dispatch, packaging, tracking, cancellation, defect, and return terms.
4. Validate whether supplier-direct shipping is permitted by marketplace rules and compatible with customer disclosures.
5. Define manual order handoff and reconciliation; do not let an agent place supplier orders autonomously.
6. Define customer support, late shipment, cancellation, refund, return, and dispute procedures.
7. Recalculate unit economics using verified fees and supplier terms.
8. Present the pilot runbook, budget (if any), SKU, supplier, channel, and risk register for owner approval.

**Gate E:** no live pilot until the owner explicitly approves the supplier, SKU, channel, spend/budget, legal readiness, operational runbooks, and launch.

## 4. MVP scope guardrails

- MVP-1 is the operations core defined in [MVP Definition](../02_PRODUCT_STRATEGY/MVP_DEFINITION.md); it is not yet a full transactional commerce launch.
- Hybrid means both marketplace and owned-store channel paths are represented in the operating model. Marketplace APIs are not required for MVP; initial marketplace work is manual.
- Supplier fulfillment is the chosen business model, but supplier identity and direct-shipping mechanics remain unvalidated.
- Use mock providers and fixture data by default. Keep provider integrations disabled.
- Use deterministic application code for pricing, margin, inventory/order invariants, permissions, and approval enforcement.
- Agents may research, summarize, classify, and prepare recommendations; they may not commit spend, publish listings, place supplier orders, message customers, or issue payments/refunds without explicit human approval.
- Do not add inventory purchases as the default operating model. Any exception requires owner approval and a separate economics review.

## 5. Initial measurable acceptance outcomes

| Area | MVP acceptance outcome |
|---|---|
| Product and supplier records | Owner can create, inspect, update, and audit product, supplier, and offer data |
| Research workflow | Mock workflow completes deterministically and exposes evidence, score, and recommendation rationale |
| Unit economics | Margin calculation is deterministic, tested, and includes all known variable costs; unknown costs are visibly marked |
| Approval governance | High-impact changes remain pending until owner approval; unauthorized actions fail closed |
| Auditability | Actor, action, target, timestamp, before/after or decision evidence are recorded for critical operations |
| Hybrid channel readiness | Storefront catalogue and manual marketplace references can be reconciled to canonical product records |
| Supplier readiness | Supplier qualification is evidence-based; no score or agent can auto-approve a supplier |
| Cost governance | Local tests and mock flows run without paid services; any proposed spend is separately disclosed and approved |

North Star candidate remains the fulfilled, non-refunded orders with positive contribution margin. It is a proposed metric until confirmed in the KPI documents.

## 6. Risk register — execution-critical

| Risk | Control / mitigation | Gate |
|---|---|---|
| Supplier does not permit direct fulfillment or marketplace rules conflict | Verify marketplace policy and written supplier terms before pilot | E |
| Low or negative contribution margin | Calculate all variable costs and stress-test returns/fees | A/E |
| Product quality, stock, or dispatch inconsistency | Supplier evidence, sample inspection if approved, backup supplier, manual confirmation | A/E |
| Marketplace and owned-store stock/pricing diverge | Canonical product data, manual reconciliation, approval and audit | D |
| LangGraph runtime exceeds free limits | Local spike and documented limits; no automatic paid upgrade | B |
| Authentication/authorization defect | Fail-closed design and negative tests | C |
| Agent performs external action without approval | Tool allowlist, disabled providers, explicit approval gate, audit log | C/E |
| Legal/consumer protection obligations unclear | Research and owner/legal review before transactions | E |

## 7. Owner decisions still required before pilot

- First marketplace and seller account.
- Initial product category, SKU(s), target customer, and price range.
- Named supplier(s), written fulfillment terms, backup coverage.
- Sample purchase and pilot budget, if any.
- Seller-of-record/legal entity and applicable legal/tax review.
- Payment and shipping method/provider.
- Final customer-facing delivery, cancellation, refund, and return terms.
- Exact activation/deployment window and Cloudflare production changes.

## 8. Required evidence and reporting

Every implementation task must report:
- Files changed and rationale.
- Commands and test suites run, with actual output.
- Acceptance criteria passed/failed/not tested.
- Runtime/resource measurements where relevant.
- Security and approval implications.
- Remaining assumptions, risks, and owner decisions.
- Confirmation that no production/external action or paid resource was used unless explicitly authorized.

Use small commits; do not force-push; do not add GitHub Actions/CI by default. Production deployment, remote D1 migrations, DNS changes, secret changes, provider activation, external communication, marketplace publication, purchases, payments, refunds, and production data changes remain separate approval gates.

## 9. Immediate next actions

1. Review and validate the repository documentation against actual code and latest commit.
2. Complete the architecture/runtime compatibility spike and fix the test-toolchain mismatch.
3. Produce a scoped MVP-1 backlog mapped to FRs, user flows, API contracts, and acceptance tests.
4. Start implementation only after the runtime spike and MVP backlog are evidence-backed.
5. Keep MVP-2 hybrid channel design in scope, but defer public activation until Gate D/E.

## Related documents

- [Decision Register](../00_FOUNDATION/DECISION_REGISTER.md)
- [MVP Definition](../02_PRODUCT_STRATEGY/MVP_DEFINITION.md)
- [MVP Roadmap](../21_ROADMAP/MVP_ROADMAP.md)
- [Implementation Sequence](../21_ROADMAP/IMPLEMENTATION_SEQUENCE.md)
- [Implementation Master Prompt](IMPLEMENTATION_MASTER_PROMPT.md)
- [Supplier Strategy](../01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md)
- [Marketplace Integration](../14_PROVIDER_INTEGRATION/MARKETPLACE_INTEGRATION.md)
