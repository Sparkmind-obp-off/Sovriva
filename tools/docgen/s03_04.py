from lib import doc, tbl, ul, ol
from data import CJ, OJ

M = "03_MARKET_RESEARCH/"
C = "04_CUSTOMER_EXPERIENCE/"
STRAT, UXR, CX, PM = "Commerce Business Strategist", "UX Researcher", "Customer Experience Strategist", "Product Manager"

EVID = "Evidence labels used: **[FACT]** confirmed by cited source, **[SIGNAL]** observed but unquantified, **[ESTIMATE]** third-party estimate, **[HYPOTHESIS]** untested, **[RECOMMENDATION]** our proposal."


def build():
    doc(M + "RESEARCH_METHODOLOGY.md", "Research Methodology", UXR, f"""
{EVID}

## Principles
{ol(["Official and primary sources first (BPS, Kemendag/JDIH, Bank Indonesia, official company pages); credible industry reports second; community discussions only as signals.", "Every claim records URL, publisher, publication date (if any), access date, claim supported, confidence and limitation (SOURCE_AND_EVIDENCE_REGISTER).", "Search snippets are never treated as confirmed; the source page must be opened.", "No fabricated market sizes, sales volumes, competitor revenue or supplier availability. Unknown is written as unknown.", "Paid research tools/actors are not used without owner approval (Rp0-first)."])}

## Methods planned
{tbl(["Method", "Purpose", "Cost", "Status"], [
    ["Desk research of official statistics", "Macro context", "Free", "Started (SRC-010, SRC-011)"],
    ["Marketplace observation (manual)", "Price bands, listing density, sold-count signals", "Free (manual time)", "Not started"],
    ["Competitor store audits", "UX and policy benchmark", "Free", "Not started"],
    ["Customer interviews (5-8)", "Validate personas and pain points", "Free / small incentive (approval)", "Not started"],
    ["Supplier desk review", "Availability and terms (no contact)", "Free", "Not started"],
    ["Smoke test (pre-order/waitlist page)", "Demand signal", "Free infra; ads would need approval", "Not started"],
])}

## Confidence scale
High = official statistic or primary document read in full; Medium = credible report/secondary summary of primary data; Low = snippet, community post, or single observation.
""", sources=["SRC-010", "SRC-011"], related=["00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md"])

    doc(M + "MARKET_OVERVIEW.md", "Market Overview", STRAT, f"""
{EVID}

{tbl(["Claim", "Label", "Source", "Confidence", "Limitation"], [
    ["Indonesia's digital economy GMV reached about US$90B in 2024 (+13% YoY), largest in Southeast Asia", "[ESTIMATE]", "SRC-010", "Medium", "Report estimate by Google/Temasek/Bain, not official statistics"],
    ["Indonesia e-commerce GMV about US$65B in 2024 (+11%)", "[ESTIMATE]", "SRC-010", "Medium", "Same as above; includes all categories and platforms"],
    ["Video commerce is intensifying competition in Indonesian e-commerce", "[SIGNAL]", "SRC-010", "Medium", "Qualitative statement"],
    ["BPS publishes annual e-commerce business statistics (latest: Statistik E-Commerce 2024, released 2025-11-28)", "[FACT]", "SRC-011", "High", "Numbers not yet extracted from PDF"],
    ["2024 e-commerce transaction value Rp1,288.93T (+17.08%) per BPS survey", "[UNVERIFIED]", "SRC-020", "Low", "Seen only in a search snippet of a Kemendag document; must be confirmed in BPS PDF"],
])}

## Implications [RECOMMENDATION]
- The macro market is large; the constraint for ZOVRENA is **not market size but differentiation and margin** inside crowded marketplaces.
- Video/social commerce matters for awareness; a content plan is required even for marketplace-first selling.
""", sources=["SRC-010", "SRC-011", "SRC-020"], related=["03_MARKET_RESEARCH/INDONESIA_ECOMMERCE_LANDSCAPE.md"], questions=["Extract official BPS 2024 figures (transaction value, number of e-commerce businesses, top categories) from the PDF."])

    doc(M + "INDONESIA_ECOMMERCE_LANDSCAPE.md", "Indonesia E-commerce Landscape", STRAT, f"""
{EVID}

## Channels [SIGNAL]
Major marketplaces observed in public information: Shopee, Tokopedia (combined with TikTok Shop operations), Lazada, Blibli, Bukalapak. Market shares are **not stated** here because no verified primary source was read.

## Payments [FACT]
Midtrans lists bank virtual accounts (IDR 4.000), QRIS (0.7%), e-wallets (GoPay/ShopeePay 2%, DANA/OVO 1.5%), cards (2.9% + IDR 2.000), minimarket (IDR 5.000), paylater (1.7-2%) (SRC-012, accessed {"2026-12-02"}). Indicates customer payment expectations: VA, QRIS and e-wallets are mainstream.

## Regulation (partial, not legal advice)
{tbl(["Topic", "Instrument", "Relevance", "Status"], [
    ["Electronic-system trade (PMSE) licensing, advertising, supervision; cross-border minimum price; social-commerce rules", "Permendag 31/2023 (SRC-014)", "Seller obligations; argues against cross-border dropship", "PARTIALLY VERIFIED - clauses not reviewed"],
    ["Personal data protection", "UU 27/2022 PDP (SRC-015)", "Customer data handling, consent, breach notification, data subject rights", "PARTIALLY VERIFIED"],
    ["Consumer protection", "UU 8/1999 Perlindungan Konsumen", "Product information, returns, liability", "NOT VERIFIED in this phase"],
    ["Product certification (SNI, BPOM, halal)", "Various", "Category exclusions in pilot", "NOT VERIFIED"],
])}
A qualified Indonesian legal review is required before Pilot (GO_LIVE_READINESS).

## Logistics [SIGNAL]
Common couriers (JNE, J&T, SiCepat, AnterAja, Pos Indonesia, plus marketplace logistics). Rates and SLAs not verified.
""", sources=["SRC-012", "SRC-014", "SRC-015"], related=["14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md", "16_SECURITY_GOVERNANCE/DATA_PRIVACY.md"], questions=["Legal review provider (paid?)", "Does ZOVRENA need PMSE-specific licensing beyond NIB for an owned store?"])

    doc(M + "CUSTOMER_DEMAND_RESEARCH.md", "Customer Demand Research Plan", UXR, f"""
## Status: not executed. No validated demand data exists yet.

## Research questions
{ol(["Which everyday product needs are poorly served by current marketplace sellers (quality, info, after-sales)?", "What price bands are customers comfortable buying from a new brand?", "Which trust signals matter most (reviews, return policy, real photos, response time)?", "Preferred payment and delivery options?", "What drives repeat purchase in the candidate categories?"])}

## Instruments
{tbl(["Instrument", "Sample", "Output"], [
    ["Semi-structured interviews (ID language)", "5-8 recent online shoppers", "Pain-point map, persona validation"],
    ["Review mining of competitor listings (manual)", "50-100 reviews per candidate SKU", "Complaint taxonomy (quality, size, delay, missing items)"],
    ["Search/marketplace observation", "Top 20 listings per keyword", "Price band, listing density, sold-count signal"],
])}

## Output template (per candidate)
`keyword | observed price band | listing density | sold-count signal (as displayed, date) | top 3 complaints | confidence | source URLs`
""", related=["03_MARKET_RESEARCH/RESEARCH_METHODOLOGY.md", "04_CUSTOMER_EXPERIENCE/CUSTOMER_PERSONAS.md"])

    doc(M + "CATEGORY_OPPORTUNITY_ANALYSIS.md", "Category Opportunity Analysis", STRAT, f"""
## Status
Framework ready; scores below are **placeholders (not evidence)** and must be filled by research. They exist to show the format only.

{tbl(["Category (hypothesis)", "Demand", "Margin", "Competition", "Fulfillment fit", "Return risk", "Regulatory", "Brand fit", "Total /100", "Evidence status"], [
    ["Home & kitchen organization", "?", "?", "?", "?", "?", "?", "?", "-", "No evidence"],
    ["Bottles / tumblers / lunch boxes", "?", "?", "?", "?", "?", "Food-contact claims need care", "?", "-", "No evidence"],
    ["Desk & phone accessories (non-electrical)", "?", "?", "?", "?", "?", "?", "?", "-", "No evidence"],
    ["Household cleaning tools", "?", "?", "?", "?", "?", "?", "?", "-", "No evidence"],
    ["Bags & everyday carry", "?", "?", "?", "?", "Medium (style)", "?", "?", "-", "No evidence"],
])}
Weights: CATEGORY_STRATEGY.md. Excluded for pilot: food, cosmetics, supplements, medical, electrical requiring SNI, apparel with size risk.
""", related=["02_PRODUCT_STRATEGY/CATEGORY_STRATEGY.md", "03_MARKET_RESEARCH/PRODUCT_OPPORTUNITY_FRAMEWORK.md"], questions=["Run marketplace observation for each hypothesis category."])

    doc(M + "COMPETITOR_ANALYSIS.md", "Competitor Analysis", STRAT, f"""
## Competitor types
{tbl(["Type", "Examples (public, not endorsed)", "Strength", "Weakness to exploit [HYPOTHESIS]"], [
    ["Marketplace generalist sellers", "Thousands of shops on Shopee/Tokopedia/TikTok Shop/Lazada", "Price, reach, logistics", "Inconsistent quality info, slow support"],
    ["Marketplace official/brand stores", "Brand 'Mall'/'Official Store' shops", "Trust, authenticity", "Single-brand, higher price"],
    ["Curated D2C/lifestyle stores", "Local curated home/lifestyle brands (to be identified)", "Brand, content", "Narrow category, inventory-heavy"],
    ["Social commerce sellers", "Live/video sellers", "Engagement, impulse", "After-sales and consistency"],
])}

No competitor revenue or market share is stated - none was verified.

## Analysis to perform
For 5 selected competitors per chosen category: catalog size, price band, shipping/return policy, response-time promise, PDP information quality, review themes, content approach. Template in COMPETITOR_BENCHMARK.md.
""", related=["03_MARKET_RESEARCH/COMPETITOR_BENCHMARK.md", "01_BRAND_BUSINESS/BRAND_POSITIONING.md"])

    doc(M + "COMPETITOR_BENCHMARK.md", "Competitor Benchmark Template", UXR, f"""
## Benchmark dimensions and scoring (1-5)
{tbl(["Dimension", "What to observe", "Score guide"], [
    ["PDP information quality", "Specs, real photos, size/material, shipping estimate", "5 = complete & verified-looking"],
    ["Price transparency", "Total incl. shipping visible before checkout", "5 = shown on PDP"],
    ["Return policy clarity", "Window, conditions, process", "5 = clear & accessible"],
    ["Support responsiveness", "Stated response time; chat test (no purchase)", "5 = < 1 h stated"],
    ["Checkout friction (owned stores)", "Steps, forced account, payment options", "5 = guest, <= 3 steps"],
    ["Trust signals", "Reviews, business identity, contact info", "5 = verifiable identity"],
])}

## Results table
{tbl(["Competitor", "Channel", "Category", "Scores", "Notable practice", "Observed on (date)", "URL"], [["(to be filled)", "", "", "", "", "", ""]])}
""", related=["03_MARKET_RESEARCH/COMPETITOR_ANALYSIS.md", "06_UX_UI_DESIGN/UX_STRATEGY.md"])

    doc(M + "PRODUCT_OPPORTUNITY_FRAMEWORK.md", "Product Opportunity Framework (SKU level)", STRAT, f"""
This framework is implemented as the deterministic scoring rubric in WF-01 (FR-010).

## Score (0-100)
{tbl(["Criterion", "Weight", "Input", "Deterministic rule (proposal)"], [
    ["Demand signal", "25", "Evidence items of type demand_signal", "0 if < 2 independent sources; scaled by source count and recency (<= 90 days)"],
    ["Margin potential", "25", "WF-03 contribution % at target price", "0 if < floor; linear to 40%"],
    ["Competition", "15", "Listing density, price dispersion", "Higher dispersion + moderate density scores higher"],
    ["Shipping risk", "10", "Weight, fragility flags", "Penalty for > 2 kg or fragile"],
    ["Return risk", "10", "Size-sensitivity, complaint themes", "Penalty per risk flag"],
    ["Compliance", "15", "Certification/restricted flags", "Any blocking flag => total score capped at 0 and status needs_compliance_review"],
])}

## Recommendation thresholds
- >= 70: recommend approve (still requires human approval)
- 50-69: recommend more evidence
- < 50 or blocking flag: recommend reject

The LLM (if enabled) writes only the narrative explanation; it cannot change scores.
""", related=["12_LANGGRAPH/NODE_CATALOG.md", "05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md"], reqs=["FR-010"])

    doc(M + "SUPPLIER_MARKET_RESEARCH.md", "Supplier Market Research Plan", STRAT, f"""
## Status: not executed; no suppliers contacted (prohibited in this phase).

## Desk research steps
{ol(["For each shortlisted SKU, identify >= 3 potential local suppliers from public listings/directories.", "Record public facts only: location, store age, rating, response rate (as displayed), dropship availability, shipping origin.", "Classify as candidate; contact only after owner approval (EXTERNAL_ACTION_POLICY).", "Qualification via WF-02 and the scorecard in SUPPLIER_STRATEGY.md."])}

## Data captured (maps to `suppliers` and `supplier_offers`)
name, website_url, country_code=ID, fulfillment_model, supplier_cost_minor, shipping_cost_minor, stock_quantity (as displayed), lead_time_days, source_url, checked_at.
""", related=["01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md", "10_DATA_ARCHITECTURE/DATA_DICTIONARY.md"], reqs=["FR-011", "FR-013"])

    doc(M + "MARKET_ENTRY_STRATEGY.md", "Market Entry Strategy", STRAT, f"""
## Recommended entry [RECOMMENDATION]
{ol(["**Validate** 1-2 categories via desk research and interviews (Rp0).", "**Qualify** suppliers and order samples (requires sample budget approval).", "**List** 10-20 SKUs on one marketplace first (fees verified) and on zovrena.biz.id.", "**Learn** for 6-8 weeks: PFO, refund rate, complaint themes.", "**Decide** keep/fix/kill per SKU; expand only proven categories."])}

## Geographic focus
Ship nationwide via couriers, but prefer suppliers in Java to reduce lead time to the largest population centres [HYPOTHESIS].

## Acquisition (Rp0-first)
Organic marketplace SEO, short video content, owned-store SEO, WhatsApp follow-up with consent. Paid ads only with explicit approval and budget.
""", related=["21_ROADMAP/PRODUCT_ROADMAP.md", "01_BRAND_BUSINESS/BUSINESS_MODEL.md"])

    # ---------------- 04 CUSTOMER EXPERIENCE ----------------
    personas = [
        ("P-C1 'Rina', practical home manager", "28-40, urban/suburban Java, buys household items monthly via marketplace + e-wallet", "Reliable quality, clear info, fast delivery", "Fake photos, items not as described, slow refunds", "HYPOTHESIS"),
        ("P-C2 'Dimas', young professional", "22-30, mobile-first, QRIS/e-wallet, influenced by short videos", "Good-looking useful items, fair price, quick checkout", "Hidden shipping costs, long delivery", "HYPOTHESIS"),
        ("P-C3 'Bu Sari', cautious first-time buyer from a new store", "35-55, prefers VA/minimarket payment or COD on marketplace", "Trust, human contact, simple steps", "Fear of fraud, complex checkout", "HYPOTHESIS"),
    ]
    doc(C + "CUSTOMER_PERSONAS.md", "Customer Personas (Hypotheses)", UXR, f"""
> All personas are **hypotheses** until interviews (CUSTOMER_DEMAND_RESEARCH) confirm or replace them.

{tbl(["Persona", "Profile", "Goals", "Frustrations", "Status"], personas)}

## Validation criteria
A persona is 'validated' when >= 3 of 5-8 interviewees match its goals and frustrations and its behaviour appears in pilot analytics.
""", related=["04_CUSTOMER_EXPERIENCE/CUSTOMER_SEGMENTATION.md", "03_MARKET_RESEARCH/CUSTOMER_DEMAND_RESEARCH.md"])

    doc(C + "USER_PERSONAS.md", "Internal User Personas (Operators)", UXR, tbl(["Persona", "Role", "Goals", "Key screens", "Risks"], [
        ["P-O1 Owner", "owner", "Decide what to sell, protect money and brand, see health quickly", "SCR-O04, SCR-O17, SCR-O21, SCR-O24", "Approval bottleneck; decision fatigue"],
        ["P-O2 Ops admin", "admin", "Keep catalog, suppliers, orders in order; manage team", "SCR-O05, SCR-O10, SCR-O18, SCR-O22", "Over-permission"],
        ["P-O3 Operator / researcher", "operator", "Find good products, qualify suppliers, prepare listings", "SCR-O08, SCR-O09, SCR-O12, SCR-O13", "Trusting agent output blindly"],
        ["P-O4 Analyst", "analyst", "Read-only insight into performance", "SCR-O20, SCR-O04", "Data exposure (PII)"],
    ]) + "\n\nIn the pilot one person may hold several roles; the system still records which role authorized each action.", related=["16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md", "06_UX_UI_DESIGN/UI_UX_SPECIFICATION.md"])

    doc(C + "CUSTOMER_SEGMENTATION.md", "Customer Segmentation", STRAT, tbl(["Segment", "Basis", "Size evidence", "Priority (proposal)", "Validation"], [
        ["S1 Value-conscious household buyers", "Need-based (household)", "None verified", "Primary", "Interviews + pilot conversion"],
        ["S2 Mobile-first young professionals", "Behavioural (social/video discovery)", "None verified", "Secondary", "Content engagement, QRIS share"],
        ["S3 Trust-sensitive cautious buyers", "Attitudinal", "None verified", "Serve via clear policy", "Support contacts, payment mix"],
        ["S4 Gift buyers", "Occasion", "None verified", "Later", "Seasonal tests"],
    ]), related=["04_CUSTOMER_EXPERIENCE/CUSTOMER_PERSONAS.md"])

    # Journeys
    cj_rows = [
        ("CJ-01", CJ[0], "Learns ZOVRENA exists", "Sees content/marketplace listing", "Brand content, listing", "Social, marketplace", "-", "Unknown brand, low trust", "No traffic", "Organic content plan", "Profile visit"),
        ("CJ-02", CJ[1], "Find relevant product", "Browses category/search", "Lists published products only", "SCR-C01..C04", "Product, Category", "Too many options elsewhere", "Search returns nothing", "Suggest categories (FR-029)", "PDP open"),
        ("CJ-03", CJ[2], "Shortlist", "Compares with marketplace", "Shows total price, policy summary", "SCR-C05", "Price, shipping estimate", "Hidden costs", "Shipping estimate unavailable", "Show range + explanation", "Add-to-cart"),
        ("CJ-04", CJ[3], "Assess quality and fit", "Views gallery, specs, reviews (later)", "Gallery, verified specs, stock freshness", "SCR-C05, SCR-C06", "ProductMedia, Variant", "Doubt about photos", "Stale stock", "Disable add-to-cart, show 'confirming availability'", "Confident decision"),
        ("CJ-05", CJ[4], "Commit", "Adds to cart", "Validates stock and price", "SCR-C07", "Cart", "Price changed", "Item unavailable", "Notice + alternatives", "Cart ready"),
        ("CJ-06", CJ[5], "Provide details quickly", "Enters address/contact", "Validates, computes total, creates order (idempotent)", "SCR-C08", "Order, Customer, Address", "Long forms", "Duplicate submit", "Idempotency-Key", "Order created"),
        ("CJ-07", CJ[6], "Pay safely", "Pays via provider", "Shows instructions; webhook updates status", "SCR-C09", "PaymentReference", "Payment confusion", "Expired/failed payment", "Retry/choose other method", "Paid"),
        ("CJ-08", CJ[7], "Know it is being handled", "Waits", "Order forwarded to supplier; status updates", "Email/WhatsApp (if configured)", "Fulfillment", "Silence", "Supplier delay", "Proactive delay notice", "Shipped with AWB"),
        ("CJ-09", CJ[8], "Receive on time", "Tracks", "Tracking page", "SCR-C11", "Fulfillment", "No tracking", "Lost/late", "Exception triage (WF-08)", "Delivered"),
        ("CJ-10", CJ[9], "Satisfaction", "Uses product", "Follow-up message, return info", "SCR-C15", "Order", "Defect", "Return outside window", "Human review, never auto-reject", "No complaint"),
        ("CJ-11", CJ[10], "Get help", "Opens ticket", "Ticket ref + SLA; human reply (drafted by WF-05)", "SCR-C14", "SupportTicket", "Slow response", "SLA breach", "Escalation to admin", "Resolved"),
        ("CJ-12", CJ[11], "Buy again easily", "Reorders", "Purchase history, buy again", "SCR-C13", "Order", "Forgot store", "-", "Consent-based reminder", "Second order"),
        ("CJ-13", CJ[12], "Recommend", "Shares/reviews", "Review request (later)", "Marketplace review, social", "-", "-", "Negative review", "Respond publicly with fix", "Referral/review"),
    ]
    head = ["ID", "Stage", "User goal", "User actions", "System response", "Touchpoints", "Data", "Pain points", "Failure scenario", "Recovery", "Success criteria"]
    doc(C + "CUSTOMER_JOURNEY.md", "Customer Journey (13 stages)", CX, f"""
```mermaid
journey
  title ZOVRENA customer journey (hypothesis)
  section Discover
    Awareness: 2: Customer
    Discovery: 3: Customer
    Consideration: 3: Customer
    Product evaluation: 4: Customer
  section Buy
    Purchase: 4: Customer
    Checkout: 3: Customer
    Payment: 3: Customer
  section Receive
    Fulfillment: 3: Customer, Supplier
    Delivery: 3: Customer, Courier
  section After
    Post-purchase: 4: Customer
    Support: 3: Customer, Operator
    Repeat purchase: 4: Customer
    Advocacy: 4: Customer
```
Scores are expected-experience hypotheses (1-5).

{tbl(head, cj_rows)}
""", related=["04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md", "04_CUSTOMER_EXPERIENCE/SERVICE_BLUEPRINT.md", "06_UX_UI_DESIGN/USER_FLOW_CATALOG.md"], reqs=["FR-028", "FR-029", "FR-030", "FR-031", "FR-032", "FR-033", "FR-034", "FR-035", "FR-036", "FR-037"])

    oj_rows = [
        ("OJ-01", OJ[0], "Access ops securely", "Signs in", "Clerk sign-in; server verifies token; loads membership", "SCR-O01", "User", "Token expiry mid-task", "401", "Re-auth, preserve form draft locally", "Dashboard shown"),
        ("OJ-02", OJ[1], "Create tenant", "Completes onboarding", "Creates workspace + owner membership + audit", "SCR-O02, SCR-O03", "Workspace", "-", "Slug taken", "Suggest alternative", "Workspace active"),
        ("OJ-03", OJ[2], "Set policies", "Sets margin floor, freshness, SLA, providers", "Validates, stores settings, audit", "SCR-O24, SCR-O21", "Workspace, Provider", "Unclear defaults", "Invalid value", "Inline validation", "Policies saved"),
        ("OJ-04", OJ[3], "Find candidates", "Submits research request", "Creates WF-01 run (mock providers by default)", "SCR-O08", "ProductResearch, AgentRun", "Waiting", "Provider disabled/budget", "Run halts with clear reason", "Run completes"),
        ("OJ-05", OJ[4], "Judge candidate", "Reviews evidence/score", "Shows rubric breakdown, evidence provenance", "SCR-O09, SCR-O16", "ResearchEvidence", "Too much text", "Low evidence", "Recommend more evidence", "Decision-ready"),
        ("OJ-06", OJ[5], "Trust supplier", "Completes checklist", "WF-02 summary + score; approval request", "SCR-O11, SCR-O12", "Supplier, SupplierQualification", "Missing documents", "Mandatory item missing", "Stays under_review", "Supplier approved"),
        ("OJ-07", OJ[6], "Ensure profit", "Runs margin calculation", "Deterministic margin; stale-input flag", "SCR-O13", "Price, Cost", "Unknown fees", "Stale offer", "Block approval", "Margin >= floor"),
        ("OJ-08", OJ[7], "Decide", "Approves/rejects with note", "Resumes WF-01 thread; audit", "SCR-O17, SCR-O14", "Approval", "Queue backlog", "Already decided", "409, refresh", "Product approved"),
        ("OJ-09", OJ[8], "Publish", "Requests publication", "Readiness gate; owner approval; status published", "SCR-O06, SCR-O14", "Product", "Many checks", "Not ready", "List failing checks", "Visible in storefront"),
        ("OJ-10", OJ[9], "Keep orders moving", "Monitors orders", "Filters, transitions with reasons", "SCR-O18", "Order", "Manual forwarding", "Payment mismatch", "Hold + investigate", "Orders shipped"),
        ("OJ-11", OJ[10], "Catch delays", "Watches fulfillments", "Exception flags (WF-08)", "SCR-O19", "Fulfillment", "No tracking from supplier", "Late > 48 h", "Escalate + notify customer", "Delivered"),
        ("OJ-12", OJ[11], "Resolve tickets", "Edits drafted reply, sends", "WF-05 draft; human send", "SCR-O18", "SupportTicket", "Repetitive questions", "Draft wrong", "Human edits; flag eval", "Ticket resolved"),
        ("OJ-13", OJ[12], "Understand performance", "Reads dashboard/analytics", "PFO, margin, funnel", "SCR-O04, SCR-O20", "derived", "No data yet", "-", "Explanatory empty state", "Decision made"),
    ]
    doc(C + "USER_JOURNEY.md", "Internal Operator Journey (13 stages)", CX, f"""
```mermaid
flowchart LR
  A[OJ-01 Login] --> B[OJ-02 Workspace] --> C[OJ-03 Config] --> D[OJ-04 Discovery] --> E[OJ-05 Evaluation]
  E --> F[OJ-06 Supplier qualification] --> G[OJ-07 Margin] --> H{{OJ-08 Approval}}
  H -->|approve| I[OJ-09 Publication] --> J[OJ-10 Orders] --> K[OJ-11 Fulfillment] --> L[OJ-12 Support] --> M[OJ-13 Analytics] --> D
  H -->|reject| D
```

{tbl(head, oj_rows)}
""", related=["04_CUSTOMER_EXPERIENCE/CUSTOMER_JOURNEY.md", "06_UX_UI_DESIGN/USER_FLOW_CATALOG.md"], reqs=["FR-001", "FR-002", "FR-008", "FR-012", "FR-014", "FR-016", "FR-017", "FR-025", "FR-026", "FR-038", "FR-023"])

    doc(C + "CUSTOMER_LIFECYCLE.md", "Customer Lifecycle", CX, f"""
```mermaid
stateDiagram-v2
  [*] --> Visitor
  Visitor --> Shopper: adds to cart
  Shopper --> FirstTimeCustomer: first paid order
  FirstTimeCustomer --> RepeatCustomer: second paid order within 90 days
  RepeatCustomer --> Loyal: 3+ orders / 180 days
  FirstTimeCustomer --> AtRisk: no order 90 days
  RepeatCustomer --> AtRisk: no order 120 days
  AtRisk --> RepeatCustomer: reactivated
  AtRisk --> Lapsed: no order 180 days
```
{tbl(["Stage", "Objective", "Action (consent-based)"], [
    ["Visitor", "Convert", "Clear PDP, trust signals"],
    ["FirstTimeCustomer", "Delight, prevent refund", "Proactive shipping updates, usage tips"],
    ["RepeatCustomer", "Increase frequency", "Relevant restock reminders (consented)"],
    ["AtRisk", "Reactivate", "One respectful reminder; no spam"],
])}
Thresholds are proposals; derived from Order data (no separate lifecycle table needed in MVP).
""", related=["04_CUSTOMER_EXPERIENCE/RETENTION_STRATEGY.md", "19_ANALYTICS_METRICS/CUSTOMER_METRICS.md"])

    doc(C + "ONBOARDING_STRATEGY.md", "Onboarding Strategy", CX, f"""
## Customer onboarding
Guest checkout by default (no forced account). Account creation offered after the first order to track orders and reorder. Consent for marketing messages is separate and unticked by default (UU PDP, SRC-015).

## Operator onboarding
First owner: guided 5-step setup (workspace, policies, invite team, provider status review, first research request). Invited members: role explanation, approval responsibilities, data-handling rules.
""", sources=["SRC-015"], related=["04_CUSTOMER_EXPERIENCE/ONBOARDING_FLOWS.md"], reqs=["FR-002", "FR-003", "FR-035"])

    doc(C + "ONBOARDING_FLOWS.md", "Onboarding Flows", CX, f"""
## Owner onboarding (SCR-O02/O03)
```mermaid
sequenceDiagram
  actor Owner
  participant UI as Ops UI
  participant API as zovrena-api Worker
  participant DB as D1
  Owner->>UI: Sign in (Clerk)
  UI->>API: GET /api/v1/me (Bearer)
  API-->>UI: 200 {{memberships: []}}
  UI->>Owner: Step 1 Workspace name/slug
  Owner->>UI: Submit
  UI->>API: POST /api/v1/workspaces (Idempotency-Key)
  API->>DB: INSERT workspace, owner membership, audit_event (batch)
  API-->>UI: 201 workspace
  UI->>Owner: Step 2 Policies (margin floor, freshness 72h, SLA)
  UI->>API: PATCH settings
  UI->>Owner: Step 3 Invite members (optional)
  UI->>Owner: Step 4 Provider status (all mock/off)
  UI->>Owner: Step 5 Start first research
```

## Customer post-purchase account creation (SCR-C10 -> SCR-C12)
Order confirmation -> 'Simpan pesanan ke akun' -> Clerk sign-up (email/phone) -> server links customer record by verified email/phone match + order token -> purchase history available.

Failure handling: slug conflict -> suggestion; network error -> retry keeps the same Idempotency-Key; abandoned onboarding -> resumes at last completed step.
""", related=["04_CUSTOMER_EXPERIENCE/ONBOARDING_STRATEGY.md", "15_API_CONTRACTS/ADMIN_API.md"], reqs=["FR-002", "FR-035"])

    doc(C + "PURCHASE_JOURNEY.md", "Purchase Journey (detailed)", CX, f"""
```mermaid
sequenceDiagram
  actor C as Customer
  participant S as Storefront
  participant API as Worker API
  participant PG as Payment provider (disabled until approved)
  C->>S: Add variant to cart
  S->>API: PUT /storefront/cart/items/{{variant_id}}
  API-->>S: cart with fresh price/stock
  C->>S: Checkout (address, contact)
  S->>API: POST /storefront/checkout (Idempotency-Key)
  API->>API: revalidate price, stock freshness, compute shipping
  API-->>S: 201 order pending_payment
  alt provider enabled (owner-approved)
    S->>PG: redirect / show VA or QRIS
    PG-->>API: webhook (signed)
    API->>API: verify signature, idempotent update
    API-->>S: status paid
  else mock mode
    S-->>C: "Pembayaran belum aktif" notice
  end
```
Key rules: price is re-validated at checkout; order never marked paid by client call; webhook is the only path to `paid`.
""", related=["15_API_CONTRACTS/ORDER_API.md", "14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md"], reqs=["FR-031", "FR-032", "FR-033"])

    doc(C + "POST_PURCHASE_EXPERIENCE.md", "Post-Purchase Experience", CX, tbl(["Moment", "Message/feature", "Channel", "Trigger"], [
        ["Order paid", "Confirmation + expected ship date", "Email / WhatsApp (if configured)", "payment webhook paid"],
        ["Shipped", "Courier + tracking link", "Email / WhatsApp", "tracking number entered"],
        ["Delay", "Apology + new ETA + action", "Email / WhatsApp", "WF-08 late flag"],
        ["Delivered + 2 days", "Usage tips, how to request return", "Email", "delivered status"],
        ["Return window closing", "None (avoid spam)", "-", "-"],
        ["Delivered + 14 days", "Review request (later)", "Email", "delivered, no complaint"],
    ]) + "\n\nAll outbound messages are template-based; notification providers are disabled until approved (14_PROVIDER_INTEGRATION/NOTIFICATION_INTEGRATION.md).", related=["14_PROVIDER_INTEGRATION/NOTIFICATION_INTEGRATION.md"], reqs=["FR-034", "FR-037"])

    doc(C + "RETENTION_STRATEGY.md", "Retention Strategy", CX, ul([
        "Retention is earned by delivery reliability and quality first (North Star guardrails), not by discounts.",
        "Consent-based restock reminders for consumables (when categories include them).",
        "Easy reorder from purchase history (FR-035).",
        "Fast, human support; publicly resolve negative reviews.",
        "Measure 90-day repeat rate per cohort and per category (19_ANALYTICS_METRICS/CUSTOMER_METRICS.md).",
        "No loyalty/points engine in MVP (out of scope).",
    ]), related=["04_CUSTOMER_EXPERIENCE/CUSTOMER_LIFECYCLE.md"])

    doc(C + "CUSTOMER_SUPPORT_JOURNEY.md", "Customer Support Journey", CX, f"""
```mermaid
flowchart TD
  A[Customer submits ticket SCR-C14] --> B[Ticket created, ref + SLA shown]
  B --> C{{Linked to order?}}
  C -->|yes| D[Load order + fulfillment context]
  C -->|no| E[General question]
  D --> F[WF-05 drafts reply - optional]
  E --> F
  F --> G[Operator edits and sends]
  G --> H{{Resolved?}}
  H -->|no, refund/return| I[Return request + approval FR-037]
  H -->|no, other| J[Escalate to admin]
  H -->|yes| K[Close + satisfaction check]
```
SLA proposal: first response within 1 business day; escalation after 2 business days.
""", related=["20_OPERATIONS/CUSTOMER_SUPPORT_OPERATIONS.md"], reqs=["FR-036", "FR-037", "FR-038"])

    doc(C + "TRUST_AND_SAFETY_EXPERIENCE.md", "Trust and Safety Experience", CX, tbl(["Trust need", "Design response", "Requirement"], [
        ["Is this a real business?", "Business identity, address/contact, policies in footer; VORLANT relationship once legal entity confirmed", "Legal pages (FR-027)"],
        ["Will I get what I see?", "Verified specs, real photos where possible, no fake reviews", "FR-030"],
        ["Is payment safe?", "Only licensed gateway; never collect card data ourselves", "FR-033"],
        ["Is my data safe?", "Privacy notice, minimal data, deletion request", "FR-035, DATA_PRIVACY"],
        ["What if something goes wrong?", "Clear return/refund policy, ticket reference", "FR-036, FR-037"],
        ["Is AI deceiving me?", "Agent-drafted support/copy is human-approved; no bots pretending to be humans in live chat", "AI_SAFETY_AND_GUARDRAILS"],
    ]), related=["16_SECURITY_GOVERNANCE/DATA_PRIVACY.md", "16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md"])

    doc(C + "SERVICE_BLUEPRINT.md", "Service Blueprint", CX, tbl(["Layer", "Discover", "Buy", "Pay", "Fulfil", "Deliver", "Support"], [
        ["Customer actions", "Browse/search", "Cart, checkout", "Pay VA/QRIS/e-wallet", "Waits", "Tracks, receives", "Asks, returns"],
        ["Frontstage", "Storefront pages", "Checkout form", "Payment status page", "Status notices", "Tracking page", "Support form, policy page"],
        ["Backstage (people)", "Operator curates catalog", "-", "Admin reviews anomalies", "Operator forwards order to supplier", "Operator enters AWB, handles exceptions", "Operator replies; owner approves refunds"],
        ["Backstage (agents)", "WF-01 research, WF-04 copy", "-", "-", "-", "WF-08 exception triage", "WF-05 reply drafts"],
        ["Support systems", "D1 catalog, R2 media", "D1 cart/order", "Payment provider webhook", "Supplier channel (manual)", "Courier tracking (manual/link)", "D1 tickets, approvals"],
        ["Evidence/metrics", "PDP views", "Checkout rate", "Paid rate", "Ship time", "On-time %", "Resolution time, refund rate"],
    ]), related=["04_CUSTOMER_EXPERIENCE/CUSTOMER_JOURNEY.md", "20_OPERATIONS/COMMERCE_OPERATIONS.md"])
