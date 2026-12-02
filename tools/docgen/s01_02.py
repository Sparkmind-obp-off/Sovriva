from lib import doc, tbl, ul, ol
from data import BUSINESS_OBJECTIVES

B = "01_BRAND_BUSINESS/"
P = "02_PRODUCT_STRATEGY/"
CPO, STRAT, PM, WRITER = "Chief Product Officer", "Commerce Business Strategist", "Product Manager", "Technical Writer"

MODELS = [
    ("Supplier-fulfilled (local supplier ships under ZOVRENA order)", "Very low", "Medium", "Low-Medium (10-25% est.)", "High", "Supplier-controlled; returns negotiated", "Low (no inspection)", "Medium", "High", "Good: dense local supplier base in Java; COD/e-wallet norms"),
    ("Dropshipping (marketplace/agent supplier, incl. cross-border)", "Very low", "Medium", "Low (5-20% est.)", "Very high", "Long lead times for cross-border; returns hard", "Very low", "Low-Medium", "High", "Weak for cross-border: Permendag 31/2023 restrictions (SRC-014, partially verified); local dropship OK"),
    ("Inventory-based (buy and hold stock)", "High", "High", "High (25-50% est.)", "Low", "Full control; storage + packing needed", "High", "High", "Medium (capital-bound)", "Good but conflicts with Rp0-first"),
    ("Hybrid (supplier-fulfilled first, small buffer stock for proven SKUs)", "Low then Medium", "Medium-High", "Medium-High", "Medium", "Mixed", "Medium (proven SKUs inspected)", "Medium-High", "High", "Good; capital only after evidence"),
    ("Marketplace-first distribution (Shopee/Tokopedia-TikTok/Lazada)", "Low", "Medium", "Reduced by commission/fees", "Platform dependency", "Platform logistics/returns rules", "-", "Platform-standard", "High traffic", "Very strong: where Indonesian demand already is (SRC-010)"),
    ("Owned storefront (zovrena.biz.id)", "Low (Rp0 infra on Cloudflare free)", "Medium", "Higher (no commission)", "None", "Own policy", "-", "Brand-controlled", "Limited by traffic acquisition", "Weak alone: no traffic; strong for trust/repeat"),
]

COMPARE_HEAD = ["Model", "Capital", "Ops complexity", "Margin potential", "Supplier dependency", "Shipping & returns", "Quality control", "Customer experience", "Scalability", "Indonesia suitability"]


def build():
    # ---------------- 01 BRAND & BUSINESS ----------------
    doc(B + "BRAND_IDENTITY.md", "Brand Identity", STRAT, f"""
## Locked identity
{tbl(["Attribute", "Value", "Status"], [
    ["Official brand", "ZOVRENA", "LOCKED (owner, 2026-12-02)"],
    ["Parent brand", "VORLANT", "LOCKED"],
    ["Brand role", "Physical-products, multi-category commerce business", "LOCKED"],
    ["Primary domain", "zovrena.biz.id", "LOCKED (owner-reported availability, SRC-019)"],
    ["Primary market", "Indonesia", "LOCKED"],
    ["Retired name", "SOVRIVA (do not use)", "LOCKED"],
    ["Tagline", "Not decided", "OPEN"],
    ["Logo / visual identity", "Not decided; see 06_UX_UI_DESIGN/DESIGN_DIRECTION.md for proposal", "OPEN"],
])}

## What ZOVRENA is and is not
- **Is:** a commerce business that sells physical products to Indonesian consumers through owned and marketplace channels, run with internal agentic software.
- **Is not:** a SaaS product, a marketplace for third-party sellers, or a pure dropshipping storefront. The software is internal operating infrastructure (existing `docs/BRAND_IDENTITY.md`).

## Naming-check evidence (honest status)
The owner reports a domain check and PDKI/WIPO searches with no conflict (SRC-019). This is **not legal clearance**. Required to close: dated screenshots, search terms, Nice classes searched (likely 35 retail services plus goods classes per category), and a decision on whether to file with DJKI (owner decision, paid; not authorized).

## Brand attributes (proposal)
{tbl(["Attribute", "Meaning in practice", "Anti-pattern"], [
    ["Dapat dipercaya (trustworthy)", "Real photos, honest stock, clear return policy, visible support", "Fake scarcity, fake reviews"],
    ["Terkurasi (curated)", "Fewer, evidence-selected products with stated reasons", "Endless unvetted catalog"],
    ["Jelas (clear)", "Total price incl. shipping shown before checkout", "Hidden fees"],
    ["Bertanggung jawab (accountable)", "Human-approved decisions; complaints answered", "Blaming supplier/courier"],
])}
""", sources=["SRC-016", "SRC-019"], related=["01_BRAND_BUSINESS/BRAND_ARCHITECTURE.md", "01_BRAND_BUSINESS/BRAND_POSITIONING.md", "22_DECISION_RECORDS/ADR-001-brand-identity.md"],
        questions=["Tagline and logo direction?", "Will trademark filing at DJKI be pursued, and in which classes (paid, owner decision)?", "Has zovrena.biz.id actually been registered, and in whose name?"])

    doc(B + "BRAND_POSITIONING.md", "Brand Positioning", STRAT, f"""
## Positioning statement (hypothesis)
For Indonesian online shoppers who are tired of inconsistent quality and unclear sellers on large marketplaces, **ZOVRENA** is a curated multi-category store that sells a small number of verified everyday products with transparent total prices and accountable after-sales service. Unlike anonymous marketplace sellers, ZOVRENA states why each product was selected and who answers when something goes wrong.

## Positioning pillars
{tbl(["Pillar", "Proof required before claiming it", "Status"], [
    ["Curated selection", "Each published product has an approved research record (FR-016)", "Design ready; no products yet"],
    ["Honest information", "PDP shows real photos, fresh stock state, total price (FR-030)", "Design ready"],
    ["Accountable service", "Published support SLA and return policy (FR-036, FR-037)", "Policy not written"],
    ["Fair price", "Price within competitive band from evidence (WF-01)", "Unvalidated"],
])}

## What we will not claim
- Lowest price (unverifiable and margin-destroying).
- Official distributor status for any brand unless contractually true.
- Certifications (SNI, BPOM, halal) unless the supplier provides verifiable documents.

## Competitive frame
Primary alternatives are marketplace sellers on Shopee, Tokopedia/TikTok Shop and Lazada (see 03_MARKET_RESEARCH/COMPETITOR_ANALYSIS.md). ZOVRENA will likely **also** sell on those marketplaces, so positioning must work inside a marketplace listing, not only on the owned storefront.
""", sources=["SRC-010"], related=["01_BRAND_BUSINESS/BRAND_IDENTITY.md", "02_PRODUCT_STRATEGY/PRODUCT_DIFFERENTIATION.md", "03_MARKET_RESEARCH/COMPETITOR_ANALYSIS.md"],
        reqs=["FR-016", "FR-030", "FR-036", "FR-037"], questions=["Which target segment is validated first (see CUSTOMER_SEGMENTATION)?"])

    doc(B + "BRAND_ARCHITECTURE.md", "Brand Architecture", STRAT, f"""
## Structure
```mermaid
graph TD
  V[VORLANT - parent brand / holding identity] --> Z[ZOVRENA - physical multi-category commerce]
  Z --> S[ZOVRENA Store - zovrena.biz.id]
  Z --> M[ZOVRENA marketplace shops - proposed]
  Z --> O[ZOVRENA Ops - internal software, not sold]
```

## Rules
{ol([
    "Customer-facing touchpoints use **ZOVRENA** only; VORLANT appears in legal footer ('ZOVRENA adalah bagian dari VORLANT') once the legal entity relationship is confirmed.",
    "Internal software is named 'ZOVRENA Ops' in UI; it is not marketed externally (ADR-002).",
    "Product categories never become sub-brands in MVP; category names are descriptive (e.g. 'Rumah & Dapur').",
    "Supplier brands may appear on product pages only as factual product attributes.",
])}

## Endorsement level
Endorsed brand model: VORLANT is a light endorser, not a master brand. Rationale: VORLANT may host other ventures; ZOVRENA's risk (product complaints) should not propagate upward.
""", related=["01_BRAND_BUSINESS/BRAND_IDENTITY.md", "22_DECISION_RECORDS/ADR-001-brand-identity.md"],
        questions=["Is VORLANT a registered legal entity (PT/CV) that will be the seller of record?"])

    doc(B + "BRAND_VOICE_AND_TONE.md", "Brand Voice and Tone", WRITER, f"""
## Voice
Primary language **Bahasa Indonesia** (customer-facing), English allowed for internal ops UI labels where the team prefers. Voice: ramah, lugas, jujur. Use "Anda" in policies/transactions and "kamu" only if a later brand test supports it (open question).

## Tone by context
{tbl(["Context", "Tone", "Example (ID)"], [
    ["Product description", "Informative, concrete", "Botol stainless 750 ml, tahan panas 12 jam (berdasarkan uji supplier)."],
    ["Checkout", "Calm, precise", "Total yang Anda bayar: Rp128.000 termasuk ongkir."],
    ["Delay notice", "Apologetic, specific, action-oriented", "Pesanan Anda terlambat 2 hari dari estimasi. Kami sudah menghubungi kurir dan akan mengabari paling lambat besok pukul 12.00."],
    ["Error", "Plain, no blame", "Pembayaran belum kami terima. Silakan coba lagi atau pilih metode lain."],
    ["Support reply", "Empathetic, owns the problem", "Maaf atas kendalanya. Kami tangani sekarang."],
])}

## Rules
- No unverifiable superlatives ("terbaik", "nomor 1") unless evidenced.
- No fake urgency (countdowns not tied to real stock/promo end).
- Agent-drafted copy follows these rules and is human-approved (WF-04, WF-05).
""", related=["06_UX_UI_DESIGN/CONTENT_AND_MICROCOPY.md", "16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md"],
        reqs=["FR-038", "FR-039"], questions=["'Anda' vs 'kamu' for storefront copy?"])

    doc(B + "BUSINESS_VISION.md", "Business Vision", CPO, f"""
## Vision
Become a trusted Indonesian curated commerce brand that consistently delivers good everyday products with honest information, operated by a small accountable team amplified by bounded AI agents.

## Business objectives (traceability roots)
{tbl(["ID", "Objective", "Measure of success"], BUSINESS_OBJECTIVES)}

## 3-horizon view (proposal)
{tbl(["Horizon", "Focus", "Exit criteria"], [
    ["H0 Documentation & validation (now)", "Blueprint, runtime spike, category research", "Owner approves blueprint; spike passes"],
    ["H1 Pilot", "1-2 categories, <= 20 SKUs, supplier-fulfilled, marketplace + owned storefront", "PFO > 0 for 4 consecutive weeks; refund+return <= 5%"],
    ["H2 Scale", "More categories, buffer stock for proven SKUs, repeat programs", "Positive contribution after acquisition cost"],
])}
""", related=["02_PRODUCT_STRATEGY/NORTH_STAR.md", "01_BRAND_BUSINESS/BUSINESS_MODEL.md", "21_ROADMAP/PRODUCT_ROADMAP.md"])

    doc(B + "BUSINESS_MODEL.md", "Business Model and Model Comparison", STRAT, f"""
## Business model canvas (summary)
{tbl(["Block", "Content"], [
    ["Customer segments", "Indonesian online shoppers (hypothesis segments in 04_CUSTOMER_EXPERIENCE/CUSTOMER_SEGMENTATION.md)"],
    ["Value proposition", "Curated, verified products; transparent total price; accountable after-sales"],
    ["Channels", "Marketplace shops (proposed), owned storefront zovrena.biz.id, social content"],
    ["Customer relationships", "Self-service + human support; post-purchase follow-up"],
    ["Revenue streams", "Product margin (see REVENUE_MODEL.md)"],
    ["Key resources", "Supplier relationships, evidence/research records, brand trust, ops software"],
    ["Key activities", "Product research, supplier qualification, listing, order ops, support"],
    ["Key partners", "Suppliers, couriers, payment gateway, marketplaces"],
    ["Cost structure", "COGS, shipping subsidy, platform/payment fees, returns, ads (if approved), tooling (Rp0-first)"],
])}

## Fulfillment & distribution model comparison
Estimates are **qualitative hypotheses**, not measured data. Margin ranges are illustrative assumptions to be replaced by margin analyses (WF-03).

{tbl(COMPARE_HEAD, MODELS)}

## Recommendation (proposal, requires owner approval - ADR-002)
**Start: local supplier-fulfilled commerce, marketplace-first distribution, with the owned storefront as trust/repeat channel; evolve to hybrid only for SKUs with proven demand.**

Trade-offs accepted:
- Lower margin and supplier dependency in exchange for Rp0 capital and fast learning.
- Weak quality control mitigated by mandatory sample purchase before publication (requires owner approval of the sample spend - this is a paid action).
- Marketplace fees reduce margin; accepted because traffic acquisition on an owned store is unproven and paid ads are prohibited without approval.

Rejected for start: cross-border dropship (regulatory risk SRC-014, long delivery, returns), inventory-first (violates Rp0-first).
""", sources=["SRC-010", "SRC-014"], related=["01_BRAND_BUSINESS/FULFILLMENT_STRATEGY.md", "01_BRAND_BUSINESS/REVENUE_MODEL.md", "22_DECISION_RECORDS/ADR-002-commerce-first.md"],
        questions=["Is a small sample-purchase budget approved per candidate product?", "Which marketplace(s) first?"])

    doc(B + "REVENUE_MODEL.md", "Revenue Model and Unit Economics", STRAT, f"""
## Revenue
Single stream in MVP: product sales margin. No subscriptions, ads revenue, or SaaS licensing (ADR-002).

## Unit economics formula (implemented deterministically - `src/zovrena/commerce/margin.py`)
```
contribution = selling_price - (supplier_cost + shipping_cost + platform_fee + payment_fee + other_cost)
contribution_margin_% = contribution / selling_price * 100
```
Proposed extension (not implemented): `return_reserve = selling_price * expected_return_rate`, `packaging`, `shipping_subsidy`, marketplace fees as basis points.

## Worked example (illustrative numbers, not research results)
{tbl(["Line", "Owned storefront (QRIS)", "Marketplace (assumed 8% total fees)"], [
    ["Selling price", "Rp100.000", "Rp100.000"],
    ["Supplier cost", "Rp55.000", "Rp55.000"],
    ["Shipping subsidy", "Rp5.000", "Rp5.000"],
    ["Platform fee", "Rp0", "Rp8.000 (assumption - verify per marketplace)"],
    ["Payment fee", "Rp700 (QRIS 0.7%, Midtrans list price SRC-012)", "included above"],
    ["Return reserve (3%)", "Rp3.000", "Rp3.000"],
    ["Contribution", "Rp36.300 (36.3%)", "Rp29.000 (29.0%)"],
])}

## Pricing policy (proposal)
- Margin floor: 20% contribution after return reserve (configurable FR-027).
- Price changes require approval (FR-015).
- Never price below landed cost; promotions require approval and must keep contribution >= 0.
""", sources=["SRC-012", "SRC-016"], related=["02_PRODUCT_STRATEGY/NORTH_STAR.md", "05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md"], reqs=["FR-014", "FR-015", "FR-027"],
        questions=["Actual marketplace fee schedules for the chosen marketplace (must be verified from official seller centre)."])

    doc(B + "COMMERCE_OPERATING_MODEL.md", "Commerce Operating Model", STRAT, f"""
## Operating loop
```mermaid
flowchart LR
  R[Research products] --> Q[Qualify suppliers] --> M[Margin analysis] --> A{{Human approval}}
  A -->|approved| L[List / publish] --> O[Orders] --> F[Supplier fulfils] --> D[Delivery] --> S[Support & returns] --> X[Analytics] --> R
  A -->|rejected| R
```

## Responsibilities (RACI-lite)
{tbl(["Activity", "Owner", "Admin", "Operator", "Agent"], [
    ["Category strategy", "A/R", "C", "C", "Suggests (WF-01)"],
    ["Product research", "A", "C", "R", "Collects/scores (WF-01)"],
    ["Supplier qualification decision", "A", "R", "R (prepares)", "Summarizes (WF-02)"],
    ["Pricing", "A/R", "C", "R (proposes)", "Calculates (WF-03 deterministic)"],
    ["Publication", "A", "R", "R (requests)", "Drafts copy (WF-04)"],
    ["Order handling", "I", "A", "R", "Flags exceptions (WF-08)"],
    ["Refunds", "A/R", "C", "R (prepares)", "None"],
    ["Customer support", "I", "A", "R", "Drafts replies (WF-05)"],
])}
A = accountable, R = responsible, C = consulted, I = informed.

## Cadence (proposal)
Daily: approval queue, stale offers, order exceptions. Weekly: PFO review, supplier scorecard, research pipeline. Monthly: category review and cost report.
""", related=["20_OPERATIONS/COMMERCE_OPERATIONS.md", "20_OPERATIONS/OWNER_CONTROL_PLAYBOOK.md"])

    doc(B + "FULFILLMENT_STRATEGY.md", "Fulfillment Strategy", STRAT, f"""
## Recommended start: local supplier-fulfilled
Order flow: customer pays -> ZOVRENA forwards order to supplier (manual in pilot) -> supplier packs with ZOVRENA packing slip (no supplier invoice/price inside) -> courier -> tracking number entered (FR-026).

## Requirements on suppliers
{tbl(["Requirement", "Why", "Verification"], [
    ["Ships within 1-2 business days", "Delivery SLA", "Test order + history"],
    ["Provides tracking number same day", "Order tracking", "Qualification checklist"],
    ["Neutral packaging / ZOVRENA slip", "Brand experience", "Sample order photo"],
    ["Accepts defective-item returns", "Refund policy", "Written terms (screenshot/doc)"],
    ["Stable stock reporting", "Avoid overselling", "Offer freshness (FR-013)"],
])}

## Evolution triggers to hybrid
SKU sells >= N units/week for 4 weeks (N set by owner), supplier defect rate > threshold, or delivery reliability < 90% -> evaluate buffer stock (requires capital approval).

## Courier strategy
Pilot uses supplier's courier or marketplace logistics. Direct courier API integration is deferred (14_PROVIDER_INTEGRATION/SHIPPING_INTEGRATION.md).

## Risks
Overselling, late shipping, damaged goods, supplier sending its own branded invoice, COD refusal (if COD offered via marketplace).
""", related=["01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md", "20_OPERATIONS/FULFILLMENT_OPERATIONS.md"], reqs=["FR-013", "FR-026"],
        questions=["Value of N for hybrid trigger?", "Will COD be offered (only via marketplace in pilot)?"])

    doc(B + "SUPPLIER_STRATEGY.md", "Supplier Strategy", STRAT, f"""
## Sourcing channels (to be researched, not contacted in this phase)
{tbl(["Channel", "Pros", "Cons", "Status"], [
    ["Local wholesalers/producers on marketplaces (dropship-enabled sellers)", "Easy discovery, existing logistics", "Margin thin, quality varies", "Research candidate"],
    ["Local producers / UMKM direct", "Differentiation, better margin", "Slower onboarding, manual processes", "Research candidate"],
    ["Distributors of established brands", "Quality assured", "Authorization needed, low margin", "Later"],
    ["Cross-border suppliers", "Price", "Regulation (SRC-014), lead time, returns", "Not recommended for start"],
])}

## Qualification scorecard (implemented in WF-02, decided by human)
{tbl(["Criterion", "Weight", "Evidence"], [
    ["Identity & legitimacy (NIB/store age/reviews)", "15", "Public profile, documents"],
    ["Product quality (sample)", "25", "Sample inspection photos"],
    ["Shipping speed & tracking", "20", "Test order"],
    ["Return/defect terms", "15", "Written terms"],
    ["Price stability", "10", "Offer history"],
    ["Communication responsiveness", "10", "Response time log"],
    ["Packaging", "5", "Sample photos"],
])}
Score >= 70 and no mandatory item missing -> eligible for approval. The score never auto-approves.

## Diversification rule
Every published SKU should have at least one backup supplier identified within 30 days of publication (proposal).
""", related=["01_BRAND_BUSINESS/FULFILLMENT_STRATEGY.md", "03_MARKET_RESEARCH/SUPPLIER_MARKET_RESEARCH.md", "20_OPERATIONS/SUPPLIER_OPERATIONS.md"], reqs=["FR-011", "FR-012", "FR-013"], sources=["SRC-014"])

    doc(B + "BUSINESS_RISK_REGISTER.md", "Business Risk Register", STRAT, tbl(["ID", "Risk", "Likelihood", "Impact", "Mitigation", "Owner"], [
        ["BR-01", "No product/category reaches profitable demand", "Medium", "High", "Evidence-led research; small pilots; kill criteria", "Owner"],
        ["BR-02", "Supplier quality failure damages trust", "High", "High", "Sample inspection; qualification; backup supplier", "Operator"],
        ["BR-03", "Supplier stock/price changes cause overselling or losses", "High", "Medium", "Freshness window; approval blocked on stale data", "Operator"],
        ["BR-04", "Marketplace policy/fee changes erode margin", "Medium", "Medium", "Multi-channel; fee parameters in settings", "Owner"],
        ["BR-05", "Regulatory non-compliance (PMSE licensing, consumer protection, PDP, product certification)", "Medium", "High", "Legal review before launch; compliance flags per product", "Owner"],
        ["BR-06", "Brand/trademark conflict discovered later", "Low-Medium", "High", "Formal screening/filing decision", "Owner"],
        ["BR-07", "Low owned-store traffic", "High", "Medium", "Marketplace-first; organic content", "Owner"],
        ["BR-08", "Payment fraud / chargebacks", "Low-Medium", "Medium", "Gateway fraud tools; manual review for high value", "Admin"],
        ["BR-09", "Returns/refund costs exceed reserve", "Medium", "Medium", "Return reserve in margin; category selection avoids fragile/size-sensitive items early", "Owner"],
        ["BR-10", "Over-reliance on AI recommendations", "Medium", "High", "Mandatory human approval; deterministic scoring; evidence provenance", "Owner"],
    ]), related=["07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md", "21_ROADMAP/RISKS_AND_BLOCKERS.md"])

    doc(B + "BUSINESS_ASSUMPTIONS.md", "Business Assumptions", STRAT, tbl(["ID", "Assumption", "Type", "How to validate", "Status"], [
        ["BA-01", "Indonesian consumers buy everyday physical goods online at scale", "Confirmed fact (macro)", "SRC-010 e-commerce GMV US$65B 2024 (estimate by report authors)", "Supported"],
        ["BA-02", "Local suppliers will fulfil under ZOVRENA orders with neutral packaging", "Hypothesis", "Contact 5+ suppliers (requires owner approval to contact)", "Unvalidated"],
        ["BA-03", "A curated, trust-led positioning can win against marketplace sellers", "Hypothesis", "Conversion and repeat rate in pilot vs marketplace baseline", "Unvalidated"],
        ["BA-04", "20%+ contribution margin achievable after fees and returns", "Hypothesis", "Margin analyses on real offers (WF-03)", "Unvalidated"],
        ["BA-05", "Cloudflare free tier is sufficient for pilot traffic", "Estimate", "Limits SRC-004/005/006 vs expected traffic (<100k req/day)", "Plausible"],
        ["BA-06", "Bounded agents reduce research time", "Hypothesis", "Measure manual baseline vs WF-01", "Unvalidated"],
        ["BA-07", "Owner has or will establish a legal entity able to sell and accept payments", "Assumption", "Owner confirmation; payment gateway KYC", "Unknown"],
    ]), sources=["SRC-004", "SRC-005", "SRC-006", "SRC-010"], related=["00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md"])

    # ---------------- 02 PRODUCT STRATEGY ----------------
    doc(P + "NORTH_STAR.md", "North Star Metric", CPO, f"""
## North Star Metric (proposal)
**Weekly Profitable Fulfilled Orders (PFO)**: the number of orders in a week that were (1) delivered, (2) not refunded/returned within the return window, and (3) had positive contribution margin after supplier cost, shipping, platform fees, payment fees and return reserve.

## Why this metric
{tbl(["Candidate", "Rejected/accepted reason"], [
    ["GMV / revenue", "Rejected as primary: rewards unprofitable or refunded sales"],
    ["Orders placed", "Rejected: ignores fulfillment failure"],
    ["Contribution margin (Rp)", "Strong but can be driven by few large orders; used as input metric"],
    ["Repeat purchase rate", "Lagging; needs months of data; input metric"],
    ["**PFO**", "Accepted: combines demand, fulfillment reliability, customer satisfaction (no refund) and profitability"],
])}

## Input metrics tree
```mermaid
graph TD
  PFO[Weekly PFO] --> D[Paid orders]
  PFO --> R[Fulfillment reliability: delivered / paid]
  PFO --> Q[Quality: 1 - refund/return rate]
  PFO --> P[Share of orders with positive contribution]
  D --> T[Traffic x conversion]
  D --> RP[Repeat purchase]
  P --> CM[Contribution margin per order]
```

## Definition details
- Unit: orders, ISO week (Monday 00:00 Asia/Jakarta).
- PFO is finalized after the return window closes (e.g. 7 days after delivery); a provisional PFO is shown before that.
- Guardrails: refund+return rate, on-time delivery, customer complaints, cash contribution.
""", related=["02_PRODUCT_STRATEGY/SUCCESS_METRICS.md", "19_ANALYTICS_METRICS/BUSINESS_KPI_FRAMEWORK.md"], reqs=["FR-023", "FR-024"],
        questions=["Return window length (7 days proposed)?"])

    doc(P + "PRODUCT_VISION.md", "Product Vision", CPO, f"""
## Two products, one system
1. **ZOVRENA Store** (customer-facing): a fast, trustworthy, mobile-first store in Bahasa Indonesia.
2. **ZOVRENA Ops** (internal): the commerce operating console where humans decide and bounded agents prepare evidence, drafts and calculations.

## Vision statement
Every product a customer sees has a recorded reason to exist, a verified supplier, a known margin and an accountable human approver.

## Problems solved
{tbl(["Who", "Problem", "How ZOVRENA addresses it"], [
    ["Customer", "Unclear seller reliability and inconsistent quality", "Curated, verified products; clear policies; real support"],
    ["Customer", "Surprise costs, unknown delivery", "Total price incl. shipping; tracking"],
    ["Owner", "Research and supplier vetting is slow and ad hoc", "WF-01/WF-02 evidence collection + deterministic scoring"],
    ["Owner", "Hard to know true profit per order", "Deterministic margin per SKU/order; PFO"],
    ["Owner", "Fear of AI acting unsupervised", "Mandatory approvals, kill switches, audit log"],
])}
""", related=["02_PRODUCT_STRATEGY/PRODUCT_STRATEGY.md", "02_PRODUCT_STRATEGY/NORTH_STAR.md"])

    doc(P + "PRODUCT_STRATEGY.md", "Product Strategy", CPO, f"""
## Strategic bets
{ol([
    "**Ops before storefront.** The first software milestone is internal research-to-approval (MVP-1), because the business cannot list products before it can select them responsibly.",
    "**Marketplace-first selling, owned storefront second (MVP-2).** The owned storefront is built when there are approved products to sell.",
    "**Deterministic core, AI at the edges.** Pricing, permissions, inventory and state transitions are code; LLMs summarize and draft.",
    "**Mock-first integrations.** Every provider ships with a deterministic mock; live use requires approval.",
])}

## Releases
{tbl(["Release", "Scope", "Gate"], [
    ["MVP-1 Ops core", "Auth, workspace, catalog, suppliers, research WF-01 (mock), margin, approvals, audit, provider registry", "All MVP-1 Must FRs pass acceptance tests"],
    ["MVP-2 Storefront read", "Public catalog, PDP, gallery, search, cart (no live payment)", "Approved products exist"],
    ["Pilot", "Checkout, payment provider (approved), orders, fulfillment, support, returns", "Legal + payment + supplier readiness (GO_LIVE_READINESS)"],
])}
""", related=["02_PRODUCT_STRATEGY/MVP_DEFINITION.md", "21_ROADMAP/PRODUCT_ROADMAP.md"])

    doc(P + "PRODUCT_PRINCIPLES.md", "Product Principles", CPO, ol([
        "**Humans decide sensitive actions.** Agents recommend; owners/admins approve (ADR-008).",
        "**Evidence over opinion.** Every recommendation links to sources with access dates and confidence.",
        "**Deterministic where correctness matters.** Money, permissions, inventory and state machines are never delegated to an LLM.",
        "**Fail closed.** Missing auth, stale data or unknown provider state blocks the action instead of guessing.",
        "**Rp0 first.** Free tiers and mocks by default; any spend needs explicit owner approval (ADR-009).",
        "**Honest UI.** Show stale/unknown states explicitly; never fake stock, urgency or reviews.",
        "**Mobile-first, Bahasa Indonesia first** for customers.",
        "**Small, auditable increments.** Every state change has an audit event and correlation id.",
    ]), related=["11_AGENTIC_AI/AGENTIC_PRINCIPLES.md", "07_SYSTEM_ARCHITECTURE/ARCHITECTURE_PRINCIPLES.md"])

    doc(P + "PRODUCT_SCOPE.md", "Product Scope", PM, f"""
## In scope (MVP-1 to Pilot)
{ul(["Operator auth, roles, workspace", "Catalog, categories, variants, media", "Supplier directory, qualification, offers with freshness", "Product research workflow with human approval", "Deterministic margin calculator and price-change approval", "Agent run monitor, approval queue, audit log, provider registry", "Public storefront (browse, search, PDP, cart)", "Checkout, payment status, orders, fulfillment tracking, support tickets, return requests (Pilot)"])}

## Explicitly out of scope (until a new decision)
{ul(["Selling software/SaaS to third parties", "Multi-vendor marketplace (third-party sellers)", "Automated supplier purchasing or order placement", "Automated refunds or payment capture without approval", "Automated marketplace listing publication", "Paid advertising automation", "Native mobile apps", "Loyalty points, coupons engine, affiliate program", "Cross-border selling", "Image/video generation in production (documented only, disabled)"])}
""", related=["02_PRODUCT_STRATEGY/MVP_DEFINITION.md", "05_PRODUCT_REQUIREMENTS/FEATURE_PRIORITIZATION.md"])

    doc(P + "PRODUCT_LIFECYCLE.md", "Product (SKU) Lifecycle", PM, f"""
## Catalog state machine (aligned with `products.status` CHECK in migration 0001)
```mermaid
stateDiagram-v2
  [*] --> candidate
  candidate --> researching: research request (FR-008)
  researching --> review: recommendation ready
  researching --> rejected: insufficient evidence
  review --> approved: human approval (FR-016)
  review --> rejected: human rejection
  approved --> published: readiness gate + approval (FR-017)
  published --> paused: stale offer / supplier issue / manual
  paused --> published: re-approval
  published --> rejected: retire
  rejected --> candidate: re-open (owner)
```

## Transition rules
{tbl(["From -> To", "Who", "Preconditions"], [
    ["candidate -> researching", "operator+", "Research request created"],
    ["researching -> review", "system (WF-01)", "Score + recommendation + evidence count >= 3"],
    ["review -> approved", "owner/admin", "Approval decision with note"],
    ["approved -> published", "owner/admin", "FR-017 readiness checks all green"],
    ["published -> paused", "operator+ or system (WF-06)", "Reason code required"],
    ["paused -> published", "owner/admin", "Fresh offer; readiness re-check"],
])}
Kill criteria (proposal): paused SKU with < 1 PFO in 4 weeks after publication -> retire review.
""", related=["05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md", "10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md"], reqs=["FR-006", "FR-016", "FR-017"])

    doc(P + "PRODUCT_PORTFOLIO_STRATEGY.md", "Product Portfolio Strategy", CPO, f"""
## Portfolio shape for pilot (proposal)
- 1-2 categories, 10-20 SKUs total, max 3 suppliers.
- Mix: 60% 'core' (repeatable everyday need), 30% 'test' (new hypotheses), 10% 'hero' (content-friendly differentiator).
- Price band Rp50.000-Rp300.000 initially (balances shipping cost share and fraud/return exposure) - hypothesis.

## Portfolio review
Monthly: classify SKUs as Keep / Fix / Kill by PFO contribution, refund rate, supplier reliability.

## Avoid in pilot (risk-based)
Regulated or certification-heavy goods (food, cosmetics, supplements, medical devices, electrical items requiring SNI), fragile goods, size-sensitive apparel, counterfeit-prone branded goods.
""", related=["02_PRODUCT_STRATEGY/CATEGORY_STRATEGY.md", "03_MARKET_RESEARCH/CATEGORY_OPPORTUNITY_ANALYSIS.md"], questions=["Confirm pilot price band and SKU cap."])

    doc(P + "CATEGORY_STRATEGY.md", "Category Strategy", CPO, f"""
## Status
**Categories are NOT selected.** This document defines how they will be selected (ADR-002 keeps category selection evidence-led).

## Category selection criteria
{tbl(["Criterion", "Weight", "Measurement"], [
    ["Demand signal", "25", "Search/marketplace sold-count observations, trend direction (evidence with source/date)"],
    ["Margin potential", "20", "Median contribution from >= 3 supplier offers (WF-03)"],
    ["Competition intensity", "15", "Number of comparable listings, price dispersion"],
    ["Fulfillment fit", "15", "Weight/volume, fragility, supplier availability in Java"],
    ["Return risk", "10", "Size/fit sensitivity, defect likelihood"],
    ["Regulatory burden", "10", "Certification requirements (SNI/BPOM/halal), restricted items"],
    ["Brand fit", "5", "Consistency with curated, trustworthy positioning"],
])}
Categories scoring >= 65 proceed to SKU-level research.

## Candidate long-list for research (hypotheses only, no evidence yet)
Home & kitchen organization, personal everyday accessories (bags, bottles, tumblers), phone/desk accessories (non-electrical), household cleaning tools, stationery/work-from-home items. Each must pass the criteria above.
""", related=["03_MARKET_RESEARCH/CATEGORY_OPPORTUNITY_ANALYSIS.md", "03_MARKET_RESEARCH/PRODUCT_OPPORTUNITY_FRAMEWORK.md"], questions=["Owner preference or exclusion list for categories?"])

    doc(P + "PRODUCT_DIFFERENTIATION.md", "Product Differentiation", CPO, tbl(["Dimension", "Marketplace seller baseline (observed pattern, unquantified)", "ZOVRENA approach", "Proof mechanism"], [
        ["Selection", "Very broad, unvetted", "Small curated catalog with stated reason", "Research record per SKU"],
        ["Information", "Copied supplier photos, vague specs", "Verified specs, real photos where possible", "Evidence + sample photos"],
        ["Price transparency", "Low price, extra fees at checkout", "Total price incl. shipping early", "PDP shipping estimate"],
        ["Stock honesty", "Listings stay live when out of stock", "Freshness window, auto-pause", "WF-06"],
        ["After-sales", "Slow or no response", "Published SLA, human support", "Support metrics"],
        ["Accountability", "Anonymous", "Named brand, policies, audit trail", "Approval records"],
    ]), related=["01_BRAND_BUSINESS/BRAND_POSITIONING.md"])

    doc(P + "SUCCESS_METRICS.md", "Success Metrics", PM, tbl(["Level", "Metric", "Target (proposal)", "Defined in"], [
        ["North Star", "Weekly PFO", "> 0 for 4 consecutive weeks in pilot; then growth", "NORTH_STAR.md"],
        ["Business", "Contribution margin %", ">= 20% after return reserve", "19_ANALYTICS_METRICS/COMMERCE_METRICS.md"],
        ["Business", "Refund + return rate", "<= 5%", "COMMERCE_METRICS.md"],
        ["Customer", "On-time delivery", ">= 90%", "SUPPLIER_METRICS.md"],
        ["Customer", "90-day repeat purchase rate", "Baseline in pilot", "CUSTOMER_METRICS.md"],
        ["Operations", "Median approval decision time", "<= 24 h", "AGENT_METRICS.md"],
        ["Operations", "Stale offers in published catalog", "0", "PRODUCT_METRICS.md"],
        ["Agentic", "Research run success rate", ">= 90% (mock), measured separately for live", "AGENT_METRICS.md"],
        ["Cost", "Unapproved spend", "Rp0", "AGENT_METRICS.md / provider cost"],
    ]), related=["02_PRODUCT_STRATEGY/NORTH_STAR.md", "19_ANALYTICS_METRICS/BUSINESS_KPI_FRAMEWORK.md"])

    doc(P + "PRODUCT_PRIORITIZATION.md", "Product Prioritization Method", PM, f"""
## Method
1. Hard gates: legal/safety, Rp0 policy, human-approval policy. Anything failing is out.
2. MoSCoW per release (05_PRODUCT_REQUIREMENTS/FEATURE_PRIORITIZATION.md).
3. Within a MoSCoW bucket, RICE-lite: (Reach x Impact x Confidence) / Effort, scored 1-5 each.

## Sequencing rationale
Identity & authorization -> data model -> research/approval loop -> storefront read -> transactions. Each step depends on the previous for safety (cannot sell what cannot be approved; cannot approve without identity).
""", related=["05_PRODUCT_REQUIREMENTS/FEATURE_PRIORITIZATION.md", "21_ROADMAP/IMPLEMENTATION_SEQUENCE.md"])

    doc(P + "MVP_DEFINITION.md", "MVP Definition", PM, f"""
## MVP-1 (Ops core) - definition of 'minimum viable'
An owner can sign in, create the workspace, add suppliers and offers, run a mock product research workflow, see a deterministic score and margin, approve or reject the recommendation, and see every action in the audit log - with all providers off and Rp0 spend.

## MVP-1 Must requirements
FR-001, FR-003, FR-004, FR-005, FR-006, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-040.

## MVP-2 (Storefront read)
FR-007, FR-028, FR-029, FR-030, FR-031, FR-039.

## Pilot (transactions)
FR-024, FR-025, FR-026, FR-032 .. FR-038 plus legal/payment readiness.

## Explicitly outside MVP
See PRODUCT_SCOPE.md 'out of scope'.
""", related=["05_PRODUCT_REQUIREMENTS/MVP_REQUIREMENTS.md", "21_ROADMAP/MVP_ROADMAP.md"], reqs=["FR-001", "FR-040"])
