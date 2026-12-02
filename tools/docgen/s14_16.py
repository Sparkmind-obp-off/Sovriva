from lib import doc, tbl, ul, ol
from data import FRS, PERMISSIONS, ROLES

PI = "14_PROVIDER_INTEGRATION/"
AP = "15_API_CONTRACTS/"
SG = "16_SECURITY_GOVERNANCE/"
API_A, SEC, DGA, BEA = "API and Integration Architect", "Security Architect", "Data Governance Architect", "Backend Architect"

PROV_HEAD = ["Provider", "Website / API docs", "Capabilities", "Auth", "Pricing / free allowance", "Rate limits", "Commercial terms", "Indonesia access", "Cloudflare/Python/LangChain compat", "Failure behaviour", "Alternative", "Classification", "Verified on"]


def prov(name, url, cap, auth, price, cls, alt, compat="NOT VERIFIED (plain HTTPS via fetch expected to work)"):
    return [name, url, cap, auth, price, "NOT VERIFIED", "NOT VERIFIED", "NOT VERIFIED", compat, "Timeout + retry policy; fallback to mock/alternative", alt, cls, "2026-12-02 (desk review only)"]


def ep(method, path, authz, req, resp, idem="No", audit="No", rate="default"):
    return f"""#### `{method} {path}`
{tbl(["Aspect", "Value"], [["Authorization", authz], ["Idempotency", idem], ["Rate limit", rate], ["Audit", audit]])}

Request:
```json
{req}
```
Response:
```json
{resp}
```
"""


def build():
    # ---------------- 14 PROVIDERS ----------------
    doc(PI + "PROVIDER_INTEGRATION_OVERVIEW.md", "Provider Integration Overview", API_A, f"""
All external providers sit behind ports (ProviderAdapter for research capabilities - existing; ModelPort, PaymentPort, NotificationPort, ShippingPort - proposed). Default: **disabled / mock**. Activation follows existing rollout gates in `docs/PROVIDER_POLICY.md` (Gate 0 mocks -> Gate 4 write-capable with action approvals).

{tbl(["Category", "Port", "MVP status"], [
    ["Research search", "ProviderAdapter(WEB_SEARCH)", "MOCK ONLY (code exists)"],
    ["Web extraction", "ProviderAdapter(WEB_EXTRACTION)", "MOCK ONLY"],
    ["Browser automation", "ProviderAdapter(BROWSER_AUTOMATION)", "DISABLED"],
    ["AI models", "ModelPort", "MOCK ONLY (template)"],
    ["Payments", "PaymentPort", "DISABLED until Pilot approval"],
    ["Shipping", "ShippingPort", "Manual (no API)"],
    ["Marketplace", "-", "Manual (no API)"],
    ["Notifications", "NotificationPort", "DISABLED"],
    ["Image/video generation", "-", "DISABLED (documented only)"],
])}
""", sources=["SRC-016"], related=["14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md", "22_DECISION_RECORDS/ADR-012-provider-abstraction.md"], reqs=["FR-021", "FR-040"])

    rows = [
        prov("Tavily", "https://tavily.com / https://docs.tavily.com", "Web search for AI", "API key", "NOT VERIFIED", "NOT VERIFIED; DISABLED", "SerpApi / manual"),
        prov("SerpApi", "https://serpapi.com", "Search engine results JSON", "API key", "NOT VERIFIED", "NOT VERIFIED; DISABLED", "Tavily / manual"),
        prov("Firecrawl", "https://firecrawl.dev", "Crawl/extract to markdown", "API key", "NOT VERIFIED", "NOT VERIFIED; DISABLED", "Cloudflare Browser Run (verify) / manual"),
        prov("TinyFish", "https://tinyfish.ai (verify)", "Browser agent automation", "API key", "NOT VERIFIED", "NOT VERIFIED; DISABLED", "Manual"),
        prov("Cloudflare Workers AI", "https://developers.cloudflare.com/workers-ai/", "LLM inference via env.AI binding", "Binding", "Free allocation NOT VERIFIED", "PARTIALLY VERIFIED (binding usable from Python per SRC-003); DISABLED", "Template fallback", "PARTIALLY VERIFIED: langchain-cloudflare ChatCloudflareWorkersAI example (SRC-003)"),
        prov("Midtrans", "https://midtrans.com/id/biaya / https://docs.midtrans.com", "Payments: VA, QRIS, e-wallet, cards", "Server key (Basic)", "Per-transaction: VA Rp4.000, QRIS 0.7%, e-wallet 1.5-2%, cards 2.9%+Rp2.000 (SRC-012)", "PAID (per transaction); DISABLED", "Xendit, DOKU"),
        prov("Xendit", "https://www.xendit.co/id/", "Payments", "API key", "NOT VERIFIED (only secondary sources)", "NOT VERIFIED; DISABLED", "Midtrans"),
        prov("Clerk", "https://clerk.com", "Identity", "Publishable + secret key, JWT key", "Free tier NOT VERIFIED in this phase", "Selected; NOT VERIFIED pricing", "Other OIDC"),
    ]
    doc(PI + "PROVIDER_REGISTRY.md", "Provider Registry", API_A, "No pricing, free quota, rate limit or Indonesia accessibility is assumed from marketing pages. Every 'NOT VERIFIED' must be checked on the official pricing/terms page before activation.\n\n" + tbl(PROV_HEAD, rows),
        sources=["SRC-003", "SRC-012", "SRC-013", "SRC-017"], related=["14_PROVIDER_INTEGRATION/PROVIDER_COMPATIBILITY_MATRIX.md", "14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md"])

    doc(PI + "PROVIDER_INTERFACE_CONTRACTS.md", "Provider Interface Contracts", API_A, f"""
## Existing (VERIFIED in `src/zovrena/providers/contracts.py`)
```python
class Capability(StrEnum): WEB_SEARCH, WEB_EXTRACTION, BROWSER_AUTOMATION
class ProviderMode(StrEnum): MOCK, LIVE
@dataclass(frozen=True) class ProviderPolicy:  # enabled=False, mode=MOCK, timeout 1-60, retries 0-3, daily_request_limit>=0
@dataclass(frozen=True) class ProviderResult: provider_id, capability, items, source_count, mode
class ProviderAdapter(Protocol): async def execute(self, query: str) -> ProviderResult
```

## Proposed extensions
```python
@dataclass(frozen=True)
class ProviderCall:
    correlation_id: str; workspace_id: str; run_id: str | None
    query: str; max_results: int = 10; max_bytes: int = 200_000

@dataclass(frozen=True)
class NormalizedItem:
    source_url: str; title: str; excerpt: str; retrieved_at: str; raw_hash: str

class PaymentPort(Protocol):
    async def create_payment(self, order_id: str, amount_minor: int, method: str, idempotency_key: str) -> PaymentIntent: ...
    async def verify_webhook(self, headers: Mapping[str,str], body: bytes) -> PaymentEvent: ...
    async def refund(self, payment_ref: str, amount_minor: int, approval_id: str) -> RefundResult: ...  # requires approval_id

class NotificationPort(Protocol):
    async def send(self, template_id: str, to: str, variables: dict, consent_ref: str) -> None: ...
```
Every adapter: explicit timeout, bounded response size, retry budget, redacted errors, usage metering, kill-switch check before each call.
""", sources=["SRC-016"], related=["13_LANGCHAIN/PROVIDER_ADAPTERS.md"], reqs=["FR-021", "FR-033"])

    doc(PI + "AI_MODEL_PROVIDERS.md", "AI Model Providers", API_A, tbl(["Option", "Integration", "Cost", "Status", "Notes"], [
        ["Template/fixture (default)", "Deterministic", "Rp0", "Active in design", "Always available fallback"],
        ["Cloudflare Workers AI", "env.AI binding; langchain-cloudflare", "Free allocation NOT VERIFIED", "PARTIALLY VERIFIED compat; DISABLED", "No external API key; data stays on Cloudflare"],
        ["OpenAI / Anthropic / Google", "HTTPS API", "PAID", "NOT VERIFIED; DISABLED", "Owner approval + DPA review needed"],
    ]), sources=["SRC-003"], related=["13_LANGCHAIN/MODEL_INTEGRATION.md"])

    doc(PI + "RESEARCH_DATA_PROVIDERS.md", "Research Data Providers", API_A, "Tavily, SerpApi (search), Firecrawl (extraction) - all DISABLED, NOT VERIFIED pricing/terms. Manual evidence entry by operators is a first-class alternative (evidence form with URL + excerpt). Scraping must respect site terms and robots; no authenticated/private content without rights (existing PROVIDER_POLICY).", related=["14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md"])
    doc(PI + "PRODUCT_DATA_PROVIDERS.md", "Product Data Providers", API_A, "No product-data API provider selected. Marketplace product data is collected manually or via approved research providers, respecting marketplace terms. Official marketplace partner/open-platform APIs are NOT VERIFIED for ZOVRENA eligibility.", related=["14_PROVIDER_INTEGRATION/MARKETPLACE_INTEGRATION.md"])
    doc(PI + "SUPPLIER_DATA_PROVIDERS.md", "Supplier Data Providers", API_A, "No supplier data provider selected. Supplier facts are entered by operators with evidence attachments. Any supplier portal automation (TinyFish) requires per-task owner authorization and must stop before commitments.", related=["01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md"])
    doc(PI + "IMAGE_GENERATION_PROVIDERS.md", "Image Generation Providers", API_A, "DISABLED. Policy: product images must represent the real product; generated images may only be used for non-product decorative/brand assets and must be labelled internally. No provider selected; any use requires owner approval and license review.", related=["01_BRAND_BUSINESS/BRAND_VOICE_AND_TONE.md"])
    doc(PI + "VIDEO_GENERATION_PROVIDERS.md", "Video Generation Providers", API_A, "DISABLED. Video content for marketing (SRC-010 notes growth of video commerce) is produced manually in pilot. Generated video must not misrepresent products. No provider selected.", sources=["SRC-010"], related=["03_MARKET_RESEARCH/MARKET_ENTRY_STRATEGY.md"])

    doc(PI + "PAYMENT_INTEGRATION.md", "Payment Integration", API_A, f"""
## Status: DISABLED until Pilot approval (legal entity, KYC, owner approval).

## Candidate: Midtrans (fees VERIFIED from official page SRC-012; tax treatment and contract terms NOT VERIFIED)
{tbl(["Method", "Listed fee"], [["Bank VA", "IDR 4.000 / transaction"], ["QRIS", "0.7%"], ["GoPay / ShopeePay", "2%"], ["DANA / OVO", "1.5%"], ["Cards", "2.9% + IDR 2.000"], ["Minimarket", "IDR 5.000"], ["Akulaku / Kredivo", "1.7% / 2%"]])}

## Flow
Create payment (server-side, idempotency key = order id) -> customer pays on provider page/instructions -> provider webhook -> verify signature (provider-specific) -> idempotent status update -> audit. Refunds: only via approval (BR-R09).

## Data rule
Never store card data; store provider reference, status, amount, raw event hash only.
""", sources=["SRC-012"], related=["15_API_CONTRACTS/ORDER_API.md", "04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md"], reqs=["FR-033"], questions=["Which payment provider and which methods for Pilot?", "Seller of record legal entity for KYC?"])

    doc(PI + "SHIPPING_INTEGRATION.md", "Shipping Integration", API_A, "Pilot: manual - supplier provides courier + AWB; operator enters it (FR-026); tracking link built from courier URL template. Shipping cost at checkout: flat zones or supplier-provided estimates configured in settings (no rate API). Aggregator/courier APIs: NOT VERIFIED, deferred.", related=["01_BRAND_BUSINESS/FULFILLMENT_STRATEGY.md"], reqs=["FR-026", "FR-032"])
    doc(PI + "MARKETPLACE_INTEGRATION.md", "Marketplace Integration", API_A, "No marketplace API integration in MVP. Listings and orders on marketplaces are managed manually in seller centres; ZOVRENA Ops stores marketplace listing references manually (optional field, proposed). Automated marketplace publication is explicitly prohibited without approval (EXTERNAL_ACTION_POLICY).", related=["16_SECURITY_GOVERNANCE/EXTERNAL_ACTION_POLICY.md"])
    doc(PI + "NOTIFICATION_INTEGRATION.md", "Notification Integration", API_A, "DISABLED. Candidates: transactional email provider with free tier (NOT VERIFIED), WhatsApp Business Platform (paid per conversation - NOT VERIFIED). Rules: template-based, consent-based for marketing, transactional messages allowed per order relationship, all sends audited.", related=["04_CUSTOMER_EXPERIENCE/POST_PURCHASE_EXPERIENCE.md"])

    doc(PI + "PROVIDER_SECURITY.md", "Provider Security", SEC, ul(["Secrets only via `wrangler secret put` by owner; names listed in SECRETS_AND_BINDINGS.", "Outbound allowlist of provider hostnames in adapters.", "Response size caps; content treated as untrusted.", "Webhook signature verification + replay protection.", "Data minimization: never send customer PII to research/LLM providers.", "Kill switch checked before each call."]), related=["16_SECURITY_GOVERNANCE/SECRET_MANAGEMENT.md"])

    doc(PI + "PROVIDER_COST_POLICY.md", "Provider Cost Policy", API_A, ol(["Default: no paid provider enabled; Rp0.", "Activation request must state: provider, capability, verified pricing URL + date, expected monthly volume, monthly cap, kill criteria.", "Owner approval recorded (approval_requests resource_type=provider_policy).", "daily_request_limit enforced; unknown pricing = treated as paid.", "Monthly cost review; auto-disable when cap reached."]), related=["11_AGENTIC_AI/AGENT_COST_GOVERNANCE.md", "22_DECISION_RECORDS/ADR-009-rp0-first.md"], reqs=["FR-021", "FR-040"])

    doc(PI + "PROVIDER_FALLBACK.md", "Provider Fallback", API_A, tbl(["Capability", "Primary (if enabled)", "Fallback 1", "Fallback 2"], [
        ["web_search", "Tavily", "SerpApi", "Manual evidence / mock"],
        ["web_extraction", "Firecrawl", "Plain fetch of public page (if allowed)", "Manual"],
        ["llm", "Workers AI", "Template", "Skip narrative"],
        ["payments", "Midtrans", "Marketplace checkout only", "-"],
        ["notifications", "Email provider", "Manual WhatsApp by operator", "-"],
    ]), related=["14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md"])

    doc(PI + "PROVIDER_COMPATIBILITY_MATRIX.md", "Provider Compatibility Matrix", API_A, tbl(["Provider", "Cloudflare Workers (fetch)", "Python Workers", "LangChain integration", "Classification"], [
        ["Tavily", "Expected (HTTPS)", "NOT VERIFIED", "Exists upstream (not used)", "NOT VERIFIED / DISABLED"],
        ["SerpApi", "Expected", "NOT VERIFIED", "Exists upstream (not used)", "NOT VERIFIED / DISABLED"],
        ["Firecrawl", "Expected", "NOT VERIFIED", "Exists upstream (not used)", "NOT VERIFIED / DISABLED"],
        ["TinyFish", "Expected", "NOT VERIFIED", "Unknown", "NOT VERIFIED / DISABLED"],
        ["Workers AI", "Native binding", "PARTIALLY VERIFIED (SRC-003)", "langchain-cloudflare (SRC-007)", "PARTIALLY VERIFIED / DISABLED"],
        ["Midtrans", "Expected", "NOT VERIFIED", "n/a", "PAID / DISABLED"],
        ["Clerk", "JWT verify via Web Crypto expected", "NOT VERIFIED", "n/a", "NOT VERIFIED"],
    ]), sources=["SRC-003", "SRC-007"], related=["13_LANGCHAIN/COMPATIBILITY_MATRIX.md"])

    # ---------------- 15 API ----------------
    doc(AP + "API_OVERVIEW.md", "API Overview", API_A, f"""
> **None of these endpoints exist yet** except `GET /health` and `GET /api/v1/meta` (VERIFIED in src/entry.py).

Base: `https://<worker-host>/api/v1`. JSON UTF-8. Envelope: `{{"data": ..., "meta": {{"correlation_id": "...", "next_cursor": "..."}}}}`. Errors: API_ERROR_MODEL. Pagination: cursor (`?cursor=&limit=25`, max 100). Timestamps ISO-8601 UTC. Money `{{"amount_minor": 12800000, "currency": "IDR"}}`.

Route groups: `/storefront/*` (public/customer), ops resources (authenticated), `/webhooks/*` (signature-verified), `/admin/*` (owner/admin).

{tbl(["Contract", "Document"], [["Products", "PRODUCT_API.md"], ["Categories", "CATEGORY_API.md"], ["Suppliers", "SUPPLIER_API.md"], ["Research", "RESEARCH_API.md"], ["Pricing", "PRICING_API.md"], ["Orders & storefront", "ORDER_API.md"], ["Agent runs", "AGENT_RUN_API.md"], ["Approvals", "APPROVAL_API.md"], ["Providers", "PROVIDER_API.md"], ["Admin, workspaces, audit, analytics", "ADMIN_API.md"]])}
""", sources=["SRC-016"], related=["15_API_CONTRACTS/OPENAPI_STRATEGY.md"], reqs=[f[0] for f in FRS])

    doc(AP + "API_VERSIONING.md", "API Versioning", API_A, ul(["URL major version `/api/v1` (existing meta endpoint reports api_version v1).", "Additive changes within v1; breaking changes -> v2 with 90-day overlap.", "Deprecation via `Deprecation` and `Sunset` headers.", "OpenAPI document versioned in repo."]), related=["15_API_CONTRACTS/OPENAPI_STRATEGY.md"])

    doc(AP + "API_AUTHENTICATION.md", "API Authentication", SEC, tbl(["Route group", "Mechanism", "Failure"], [
        ["/api/v1/* (ops)", "Clerk session token: `Authorization: Bearer` or `__session` cookie (existing extract_session_token)", "401 auth.session_required / auth.session_invalid"],
        ["/api/v1/storefront/* reads", "None", "-"],
        ["/api/v1/storefront/* customer writes", "Optional Clerk token or guest cart cookie + CSRF check; order access by signed order token", "401/403"],
        ["/api/v1/webhooks/{provider}", "Provider signature", "401 webhook.signature_invalid"],
        ["/health, /api/v1/meta", "None", "-"],
    ]), related=["08_BACKEND_ARCHITECTURE/AUTHENTICATION.md"], reqs=["FR-001", "FR-033"])

    doc(AP + "API_ERROR_MODEL.md", "API Error Model", API_A, f"""
```json
{{"error": {{"code": "product.invalid_transition", "message": "Status produk tidak dapat diubah dari candidate ke published.",
  "details": {{"from": "candidate", "to": "published"}},
  "errors": [{{"field": "status", "code": "invalid_transition"}}],
  "correlation_id": "01JF3K..."}}}}
```
{tbl(["HTTP", "Code examples"], [
    ["400", "request.malformed"], ["401", "auth.session_required, auth.session_invalid, webhook.signature_invalid"],
    ["403", "authz.forbidden"], ["404", "resource.not_found (also used across tenants)"],
    ["409", "product.invalid_transition, approval.already_decided, agent_run.not_resumable, resource.conflict"],
    ["413", "media.too_large"], ["422", "validation.failed, product.not_ready, idempotency.key_reuse, category.in_use"],
    ["429", "rate_limited"], ["500", "internal"], ["503", "quota.exceeded, provider.unavailable"],
])}
The existing 404 body `{{"error": "not_found"}}` in entry.py should migrate to this model (implementation phase).
""", related=["08_BACKEND_ARCHITECTURE/ERROR_HANDLING.md"])

    doc(AP + "PRODUCT_API.md", "Product API", API_A,
        ep("GET", "/api/v1/products?status=&category_id=&stale=&cursor=", "product.read", "{}", '{"data":[{"id":"prd_01J...","title":"Botol Stainless 750 ml","slug":"botol-stainless-750","status":"review","category_id":"cat_01J...","updated_at":"2026-12-02T08:00:00Z"}],"meta":{"next_cursor":null}}') +
        ep("POST", "/api/v1/products", "product.write", '{"title":"Botol Stainless 750 ml","category_id":"cat_01J...","description":""}', '{"data":{"id":"prd_01J...","status":"candidate"}}', "Required", "Yes") +
        ep("PATCH", "/api/v1/products/{product_id}", "product.write (status changes per state machine)", '{"title":"...","status":"paused","reason_code":"supplier_issue"}', '{"data":{"id":"prd_01J...","status":"paused"}}', "Optional (If-Match updated_at)", "Yes") +
        ep("POST", "/api/v1/products/{product_id}/media", "product.write", "multipart/form-data: file, alt_text, position", '{"data":{"media_id":"med_01J...","r2_key":"ws/.../med_01J....webp"}}', "Required", "Yes", "10/min") +
        ep("POST", "/api/v1/products/{product_id}/publish-requests", "product.publish.request", '{"note":"Siap dijual"}', '{"data":{"approval_id":"apr_01J...","checks":[{"name":"supplier_approved","ok":true}]}}', "Required", "Yes") +
        ep("POST", "/api/v1/products/{product_id}/content-drafts", "product.write", '{"tone":"default"}', '{"data":{"run_id":"run_01J...","status":"running"}}', "Required", "Yes"),
        related=["05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md"], reqs=["FR-006", "FR-007", "FR-017", "FR-039"])

    doc(AP + "CATEGORY_API.md", "Category API", API_A,
        ep("GET", "/api/v1/categories", "product.read", "{}", '{"data":[{"id":"cat_01J...","name":"Rumah & Dapur","slug":"rumah-dapur","parent_id":null,"status":"active"}]}') +
        ep("POST", "/api/v1/categories", "category.write", '{"name":"Rumah & Dapur","slug":"rumah-dapur","parent_id":null}', '{"data":{"id":"cat_01J..."}}', "Required", "Yes") +
        ep("PATCH", "/api/v1/categories/{category_id}", "category.write", '{"status":"inactive"}', '{"data":{"id":"cat_01J...","status":"inactive"}}', "Optional", "Yes") +
        ep("GET", "/api/v1/storefront/categories", "public", "{}", '{"data":[{"name":"Rumah & Dapur","slug":"rumah-dapur","product_count":12}]}', rate="cached 60s"),
        related=["05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md"], reqs=["FR-005", "FR-028"])

    doc(AP + "SUPPLIER_API.md", "Supplier API", API_A,
        ep("GET", "/api/v1/suppliers?status=", "product.read", "{}", '{"data":[{"id":"sup_01J...","name":"Supplier Contoh A","status":"under_review","score":72}]}') +
        ep("POST", "/api/v1/suppliers", "supplier.write", '{"name":"Supplier Contoh A","country_code":"ID","website_url":"https://example.com","fulfillment_model":"supplier_direct"}', '{"data":{"id":"sup_01J...","status":"draft"}}', "Required", "Yes") +
        ep("PATCH", "/api/v1/suppliers/{supplier_id}", "supplier.write", '{"status":"paused"}', '{"data":{"id":"sup_01J...","status":"paused"}}', "Optional", "Yes") +
        ep("POST", "/api/v1/suppliers/{supplier_id}/qualifications", "supplier.write", '{"checklist":{"identity":true,"sample_quality":true,"shipping_test":false,"return_terms":true},"evidence_ids":["evd_..."]}', '{"data":{"qualification_id":"sql_01J...","score":68,"missing":["shipping_test"],"status":"under_review"}}', "Required", "Yes") +
        ep("GET", "/api/v1/suppliers/{supplier_id}/qualifications", "product.read", "{}", '{"data":[{"qualification_id":"sql_01J...","score":68,"status":"under_review"}]}') +
        ep("GET", "/api/v1/suppliers/{supplier_id}/offers", "product.read", "{}", '{"data":[{"id":"off_01J...","product_id":"prd_01J...","supplier_cost":{"amount_minor":5500000,"currency":"IDR"},"checked_at":"2026-12-02T01:00:00Z","stale":false}]}') +
        ep("POST", "/api/v1/suppliers/{supplier_id}/offers", "supplier.write", '{"product_id":"prd_01J...","supplier_cost_minor":5500000,"shipping_cost_minor":500000,"stock_quantity":40,"lead_time_days":2,"source_url":"https://example.com/p/1"}', '{"data":{"id":"off_01J...","status":"draft"}}', "Required", "Yes"),
        related=["10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md"], reqs=["FR-011", "FR-012", "FR-013"])

    doc(AP + "RESEARCH_API.md", "Research API", API_A,
        ep("POST", "/api/v1/research/requests", "research.create", '{"keyword":"botol stainless","category_id":"cat_01J...","price_min_minor":5000000,"price_max_minor":15000000,"constraints":["non-fragile"],"budget":{"max_provider_calls":20}}', '{"data":{"research_id":"rsr_01J...","run_id":"run_01J...","status":"queued"}}', "Required", "Yes", "5/min") +
        ep("GET", "/api/v1/research/requests", "research.read", "{}", '{"data":[{"research_id":"rsr_01J...","status":"waiting_approval","score":74}]}') +
        ep("GET", "/api/v1/research/{research_id}", "research.read", "{}", '{"data":{"research_id":"rsr_01J...","score":74,"breakdown":{"demand":20,"margin":18,"competition":10,"shipping":8,"returns":8,"compliance":10},"recommendation":"approve","narrative":"...","margin":{"contribution_minor":3630000,"margin_bps":3630,"stale_inputs":false}}}') +
        ep("GET", "/api/v1/research/{research_id}/evidence", "research.read", "{}", '{"data":[{"id":"evd_01J...","provider_id":"mock","source_url":"https://example.com/listing/1","retrieved_at":"2026-12-02T02:00:00Z","evidence_type":"price_point","confidence":"medium","accepted":true}]}'),
        related=["12_LANGGRAPH/GRAPH_DESIGN.md"], reqs=["FR-008", "FR-009", "FR-010"])

    doc(AP + "PRICING_API.md", "Pricing API", API_A,
        ep("POST", "/api/v1/pricing/margin-calculations", "pricing.calculate", '{"selling_price_minor":10000000,"supplier_cost_minor":6000000,"shipping_cost_minor":500000,"platform_fee_minor":500000,"payment_fee_minor":200000,"other_cost_minor":0}', '{"data":{"total_cost_minor":7200000,"contribution_minor":2800000,"margin_bps":2800,"floor_bps":2000,"meets_floor":true,"stale_inputs":false}}', "No (pure)", "No") +
        ep("POST", "/api/v1/pricing/price-changes", "pricing.change.request", '{"variant_id":"var_01J...","new_price_minor":11900000,"reason":"supplier cost increase"}', '{"data":{"approval_id":"apr_01J...","old_price_minor":10900000,"new_price_minor":11900000,"margin_bps_old":2410,"margin_bps_new":3050}}', "Required", "Yes"),
        related=["08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md"], reqs=["FR-014", "FR-015"])

    doc(AP + "ORDER_API.md", "Order and Storefront API", API_A,
        ep("GET", "/api/v1/storefront/products?category=&sort=&cursor=", "public", "{}", '{"data":[{"slug":"botol-stainless-750","title":"Botol Stainless 750 ml","price":{"amount_minor":12800000,"currency":"IDR"},"image":"/media/...","availability":"in_stock"}]}', rate="cached") +
        ep("GET", "/api/v1/storefront/products/{slug}", "public", "{}", '{"data":{"title":"...","variants":[{"id":"var_01J...","options":{"warna":"Hitam"},"price":{"amount_minor":12800000},"availability":"in_stock","checked_at":"2026-12-02T01:00:00Z"}],"media":[],"return_policy_summary":"7 hari untuk barang cacat"}}') +
        ep("GET", "/api/v1/storefront/search?q=", "public", "{}", '{"data":[],"meta":{"suggested_categories":["rumah-dapur"]}}', rate="30/min/IP") +
        ep("PUT", "/api/v1/storefront/cart/items/{variant_id}", "public (cart cookie) + CSRF", '{"quantity":2}', '{"data":{"items":[{"variant_id":"var_01J...","quantity":2,"unit_price_minor":12800000,"price_changed":false}],"subtotal_minor":25600000}}', "Natural (PUT)", "No", "60/min/IP") +
        ep("POST", "/api/v1/storefront/checkout", "public + CSRF", '{"contact":{"name":"Rina","phone":"+6281234567890","email":"rina@example.com"},"address":{"line1":"Jl. Contoh 1","district":"...","city":"Bandung","province":"Jawa Barat","postal_code":"40111"},"shipping_option":"regular","marketing_consent":false}', '{"data":{"order_id":"ord_01J...","order_number":"ZOV-2026-000123","status":"pending_payment","total_minor":27100000,"order_token":"<signed>","payment_mode":"mock"}}', "Required", "Yes", "10/min/IP") +
        ep("GET", "/api/v1/storefront/orders/{order_id}/payment", "order token or owning customer", "{}", '{"data":{"status":"pending","provider":null,"expires_at":null}}') +
        ep("POST", "/api/v1/webhooks/payments/{provider_id}", "provider signature", "(provider-specific payload)", '{"ok":true}', "By provider event id", "Yes") +
        ep("GET", "/api/v1/storefront/orders/{order_id}/tracking", "order token or owning customer", "{}", '{"data":{"timeline":[{"status":"paid","at":"..."}],"courier":"JNE","tracking_number":"..."}}') +
        ep("GET", "/api/v1/storefront/me/orders", "customer", "{}", '{"data":[{"order_number":"ZOV-2026-000123","total_minor":27100000,"status":"delivered"}]}') +
        ep("POST", "/api/v1/storefront/support-tickets", "public + CSRF", '{"order_number":"ZOV-2026-000123","subject":"Barang belum sampai","message":"...","contact":"rina@example.com"}', '{"data":{"ticket_ref":"TKT-000045","expected_response":"1 hari kerja"}}', "Required", "Yes", "5/min/IP") +
        ep("POST", "/api/v1/storefront/return-requests", "order token or customer", '{"order_id":"ord_01J...","reason_code":"defective","note":"..."}', '{"data":{"return_ref":"RTN-000012","status":"pending_review","outside_window":false}}', "Required", "Yes") +
        ep("GET", "/api/v1/orders?status=", "order.read", "{}", '{"data":[{"id":"ord_01J...","status":"paid","total_minor":27100000}]}') +
        ep("POST", "/api/v1/orders/{order_id}/transitions", "order.transition", '{"to":"processing","reason":"forwarded to supplier"}', '{"data":{"id":"ord_01J...","status":"processing"}}', "Required", "Yes") +
        ep("PATCH", "/api/v1/fulfillments/{fulfillment_id}", "order.transition", '{"courier":"JNE","tracking_number":"JNE123","status":"shipped"}', '{"data":{"id":"ful_01J...","status":"shipped"}}', "Optional", "Yes"),
        related=["04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md", "14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md"], reqs=["FR-025", "FR-026", "FR-028", "FR-029", "FR-030", "FR-031", "FR-032", "FR-033", "FR-034", "FR-035", "FR-036", "FR-037"])

    doc(AP + "AGENT_RUN_API.md", "Agent Run API", API_A,
        ep("GET", "/api/v1/agent-runs?workflow_id=&status=", "agent_run.read", "{}", '{"data":[{"id":"run_01J...","workflow_id":"WF-01","status":"waiting_approval","started_by":"user_...","usage":{"provider_calls":0,"llm_tokens":0,"est_cost_minor":0}}]}') +
        ep("GET", "/api/v1/agent-runs/{run_id}", "agent_run.read", "{}", '{"data":{"id":"run_01J...","thread_id":"run_01J...","nodes":[{"name":"validate_input","status":"done","ms":3}],"pending_interrupt":{"approval_id":"apr_01J..."},"state_redacted":{}}}') +
        ep("POST", "/api/v1/agent-runs/{run_id}/advance", "agent_run.read (starter) / system", "{}", '{"data":{"status":"running","next_node":"collect_evidence"}}', "Natural (checkpoint-based)", "No", "1 concurrent per run") +
        ep("POST", "/api/v1/agent-runs/{run_id}/cancel", "agent_run.cancel", '{"reason":"wrong keyword"}', '{"data":{"status":"cancelled"}}', "Natural", "Yes"),
        related=["11_AGENTIC_AI/AGENT_LIFECYCLE.md"], reqs=["FR-018", "FR-019"])

    doc(AP + "APPROVAL_API.md", "Approval API", API_A,
        ep("GET", "/api/v1/approvals?status=pending&type=", "approval read (owner/admin)", "{}", '{"data":[{"id":"apr_01J...","resource_type":"research_recommendation","resource_id":"rsr_01J...","requested_by":"user_...","age_hours":5,"overdue":false}]}') +
        ep("GET", "/api/v1/approvals/{approval_id}", "owner/admin", "{}", '{"data":{"id":"apr_01J...","diff":{},"evidence_summary":{},"risk":"medium"}}') +
        ep("POST", "/api/v1/approvals/{approval_id}/decision", "approval.decide (financial types owner-only)", '{"decision":"approved","note":"Margin dan supplier memenuhi syarat"}', '{"data":{"id":"apr_01J...","status":"approved","resumed_run_id":"run_01J..."}}', "Required", "Yes"),
        related=["12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md"], reqs=["FR-015", "FR-016", "FR-020", "FR-037"])

    doc(AP + "PROVIDER_API.md", "Provider API", API_A,
        ep("GET", "/api/v1/providers", "provider.read", "{}", '{"data":[{"provider_id":"tavily","capability":"web_search","enabled":false,"mode":"mock","reason":"disabled_by_default","daily_request_limit":0}]}') +
        ep("GET", "/api/v1/providers/usage?day=", "provider.read", "{}", '{"data":[{"provider_id":"tavily","calls":0,"est_cost_minor":0,"pricing_status":"unknown"}]}') +
        ep("POST", "/api/v1/providers/{provider_id}/activation-requests", "owner", '{"mode":"live","daily_request_limit":50,"pricing_url":"https://...","pricing_checked_on":"2026-12-02","monthly_cap_minor":0}', '{"data":{"approval_id":"apr_01J..."}}', "Required", "Yes") +
        ep("POST", "/api/v1/providers/{provider_id}/kill", "provider.kill", '{"reason":"unexpected cost"}', '{"data":{"provider_id":"tavily","enabled":false}}', "Natural", "Yes"),
        related=["14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md"], reqs=["FR-021", "FR-040"])

    doc(AP + "ADMIN_API.md", "Admin, Workspace, Audit and Analytics API", API_A,
        ep("GET", "/api/v1/me", "authenticated", "{}", '{"data":{"user_id":"user_...","memberships":[{"workspace_id":"ws_01J...","role":"owner"}]}}') +
        ep("POST", "/api/v1/workspaces", "authenticated without workspace", '{"name":"ZOVRENA","slug":"zovrena","timezone":"Asia/Jakarta","currency":"IDR"}', '{"data":{"id":"ws_01J...","role":"owner"}}', "Required", "Yes") +
        ep("PATCH", "/api/v1/workspaces/{workspace_id}/settings", "workspace.settings.write", '{"margin_floor_bps":2000,"freshness_hours":72,"approval_sla_hours":48}', '{"data":{"margin_floor_bps":2000}}', "Optional", "Yes") +
        ep("GET", "/api/v1/admin/members", "members.manage", "{}", '{"data":[{"user_id":"user_...","role":"operator","status":"active"}]}') +
        ep("POST", "/api/v1/admin/members", "members.manage", '{"email":"operator@example.com","role":"operator"}', '{"data":{"status":"invited"}}', "Required", "Yes") +
        ep("PATCH", "/api/v1/admin/members/{user_id}", "members.manage (owner role: owner only)", '{"role":"admin"}', '{"data":{"role":"admin"}}', "Optional", "Yes") +
        ep("GET", "/api/v1/admin/audit-events?actor=&action=&correlation_id=&from=&to=", "audit.read", "{}", '{"data":[{"id":"aud_01J...","actor_id":"user_...","action":"product.status_changed","resource_type":"product","resource_id":"prd_01J...","correlation_id":"01JF...","created_at":"..."}]}') +
        ep("GET", "/api/v1/analytics/summary?from=&to=", "analytics.read", "{}", '{"data":{"pfo_week":0,"pfo_provisional":0,"contribution_margin_bps":null,"refund_rate_bps":null,"pending_approvals":2,"stale_offers":1}}') +
        ep("GET", "/api/v1/analytics/funnel?from=&to=", "analytics.read", "{}", '{"data":{"visits":0,"pdp_views":0,"add_to_cart":0,"checkout_started":0,"paid":0,"delivered":0}}'),
        related=["19_ANALYTICS_METRICS/DASHBOARD_REQUIREMENTS.md"], reqs=["FR-001", "FR-002", "FR-003", "FR-022", "FR-023", "FR-024", "FR-027"])

    doc(AP + "OPENAPI_STRATEGY.md", "OpenAPI Strategy", API_A, ol(["Author `openapi/zovrena-v1.yaml` (OpenAPI 3.1) from these contracts at implementation start (design-first).", "Contract tests validate handler responses against the schema.", "Generate TypeScript client for the Ops SPA.", "Document error codes as an enum.", "Spec reviewed in PRs; no generation from runtime introspection required (keeps bundle small)."]), related=["09_FRONTEND_ARCHITECTURE/API_CLIENT_STRATEGY.md", "18_TESTING_QUALITY/API_TESTING.md"])

    # ---------------- 16 SECURITY ----------------
    doc(SG + "SECURITY_ARCHITECTURE.md", "Security Architecture", SEC, f"""
```mermaid
flowchart LR
  U[Browser] -->|TLS| CF[Cloudflare edge: WAF/rate rules where available]
  CF --> W[Worker: authn -> authz -> validation -> service]
  W --> D1[(D1)]
  W --> R2[(R2)]
  W -->|signed| WH[Webhooks in]
  W -->|allowlisted, timeouts| EXT[Providers out]
  S[Secrets store - wrangler secret] -.bindings.-> W
```
Layers: edge (TLS, DDoS), identity (Clerk), authorization (membership + matrix), data (tenant FKs, encryption of PII fields), AI guardrails, human approvals, audit, secret management, incident response. Builds on existing `docs/SECURITY_AND_APPROVALS.md`.
""", related=["16_SECURITY_GOVERNANCE/THREAT_MODEL.md"])

    doc(SG + "THREAT_MODEL.md", "Threat Model (STRIDE)", SEC, tbl(["ID", "Threat", "STRIDE", "Asset", "Mitigation", "Residual"], [
        ["TM-01", "Forged/expired session token", "S", "Ops API", "Signature/iss/exp/azp verification; fail closed", "Low"],
        ["TM-02", "Cross-tenant data access (IDOR)", "I/E", "All data", "Membership check, composite FKs, 404 across tenants", "Low"],
        ["TM-03", "Privilege escalation via role change", "E", "Members", "Owner-only owner grant; audit", "Low"],
        ["TM-04", "Webhook spoofing/replay", "S/T", "Payments", "Signature + event-id dedupe", "Low"],
        ["TM-05", "Prompt injection through provider content", "T/E", "Agent decisions", "Content-as-data, schema outputs, deterministic routing, no tool exec from content", "Medium"],
        ["TM-06", "Secret leakage in logs/repo", "I", "Credentials", "Redaction, gitignore, secret store", "Low"],
        ["TM-07", "Price manipulation by operator", "T", "Revenue", "Owner approval, audit, diff view", "Low"],
        ["TM-08", "Agent cost runaway", "D (financial)", "Budget", "Budgets, daily limits, kill switch", "Low"],
        ["TM-09", "Checkout spam / fake orders", "D", "Ops capacity", "Rate limits, CAPTCHA option (Turnstile - free, verify)", "Medium"],
        ["TM-10", "XSS via product/provider content", "T", "Customers/operators", "Output encoding, CSP, sanitization", "Low"],
        ["TM-11", "Repudiation of approvals", "R", "Governance", "Immutable audit with actor, note, timestamp", "Low"],
        ["TM-12", "D1 quota exhaustion (DoS)", "D", "Availability", "Caching, rate limits, monitoring", "Medium"],
    ]), related=["16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md", "18_TESTING_QUALITY/SECURITY_TESTING.md"])

    doc(SG + "AUTHENTICATION_AND_AUTHORIZATION.md", "Authentication and Authorization", SEC, "Authentication: 08_BACKEND_ARCHITECTURE/AUTHENTICATION.md (Clerk, fail-closed boundary existing). Authorization: membership-based RBAC (ROLE_PERMISSION_MATRIX.md) + resource rules + approval policy. Clerk proves identity only; it never grants owner/admin automatically (existing CLERK_INTEGRATION.md).", sources=["SRC-016"], related=["08_BACKEND_ARCHITECTURE/AUTHORIZATION.md"], reqs=["FR-001", "FR-003", "FR-004"])

    doc(SG + "ROLE_PERMISSION_MATRIX.md", "Role Permission Matrix", SEC, tbl(["Permission"] + ROLES, PERMISSIONS) + "\n\n`Y*` = admin may decide only non-financial approvals and never approvals they requested. Roles match the existing `workspace_members.role` CHECK (owner, admin, operator, analyst, customer).", related=["08_BACKEND_ARCHITECTURE/AUTHORIZATION.md", "10_DATA_ARCHITECTURE/DATA_ACCESS_CONTROL.md"], reqs=["FR-003", "FR-004"])

    doc(SG + "TENANT_ISOLATION.md", "Tenant Isolation", SEC, ul(["Every business table has workspace_id; composite FKs (workspace_id, id) prevent cross-workspace references (VERIFIED in 0001 + test_offer_cannot_cross_workspace_boundaries).", "Repositories require workspace_id parameter; no query without it (lint/test).", "Workspace resolved from verified membership, not client header.", "R2 keys prefixed by workspace.", "Agent runs and checkpoints scoped via agent_runs.workspace_id.", "Single-workspace in practice for ZOVRENA, but isolation kept for safety and future stores."]), sources=["SRC-016"], related=["10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md"], reqs=["FR-004"])

    doc(SG + "SECRET_MANAGEMENT.md", "Secret Management", SEC, tbl(["Secret", "Purpose", "Where", "Owner action"], [
        ["CLERK_SECRET_KEY", "Clerk backend API (only if needed)", "wrangler secret", "Set per env"],
        ["CLERK_JWT_KEY", "JWT verification public key (not secret but kept with config)", "secret or var", "Set"],
        ["CLERK_AUTHORIZED_PARTIES", "Allowed origins", "var", "Set"],
        ["ORDER_TOKEN_SECRET", "HMAC for guest order tokens", "wrangler secret", "Generate 32+ bytes"],
        ["PII_ENCRYPTION_KEY", "AES-GCM key for *_enc fields", "wrangler secret", "Generate; rotation plan"],
        ["TAVILY_API_KEY, FIRECRAWL_API_KEY, SERPAPI_API_KEY, TINYFISH_API_KEY", "Providers (disabled)", "wrangler secret", "Only after activation approval"],
        ["PAYMENT_SERVER_KEY, PAYMENT_WEBHOOK_SECRET", "Payments (Pilot)", "wrangler secret", "After approval"],
    ]) + "\n\nLocal: `.dev.vars` (gitignored - VERIFIED). `.env.example` contains only empty placeholders (VERIFIED). Rotation on any suspected exposure.", sources=["SRC-016"], related=["17_INFRASTRUCTURE_DEPLOYMENT/SECRETS_AND_BINDINGS.md"])

    doc(SG + "DATA_PRIVACY.md", "Data Privacy (UU PDP)", DGA, f"""
Not legal advice; legal review required before Pilot.

{tbl(["Principle", "Implementation"], [
    ["Lawful basis & purpose", "Order fulfilment (contract) for contact/address; separate consent for marketing"],
    ["Minimization", "Collect name, phone, email, address only; no ID numbers"],
    ["Transparency", "Privacy notice (Bahasa Indonesia) at checkout and footer"],
    ["Data subject rights", "Access, correction, deletion request via account/support (FR-035); response SLA per law (to be confirmed)"],
    ["Security", "Encryption of phone/address fields, access masking, audit of reveals"],
    ["Breach notification", "Incident process includes regulatory/customer notification timelines (secondary sources cite 3x24 h - verify)"],
    ["Processors", "Cloudflare, Clerk, payment gateway: review DPAs/terms before Pilot"],
    ["Cross-border transfer", "Cloudflare global network: assess transfer requirements in legal review"],
    ["No PII to LLM/research providers", "Enforced in WF-05 by redaction (only order status/items, first name)"],
])}
""", sources=["SRC-015"], related=["10_DATA_ARCHITECTURE/DATA_RETENTION.md", "16_SECURITY_GOVERNANCE/INCIDENT_RESPONSE.md"], reqs=["FR-035"], questions=["Is a Data Protection Officer required for ZOVRENA's processing scale?"])

    doc(SG + "AUDIT_LOGGING.md", "Audit Logging", SEC, ul(["Table audit_events (VERIFIED schema): id, workspace_id, actor_id, action, resource_type, resource_id, correlation_id, details_json, created_at.", "Append-only by application (no UPDATE/DELETE paths); retention per DATA_RETENTION.", "details_json holds before/after summaries with redaction.", "Actor formats: `user:<clerk_id>`, `agent:<WF>:<run_id>` (on behalf of starter), `system:<job>`.", "Denials recorded (rate-limited per actor to avoid flooding).", "Audit written in the same D1 batch as the change."]), sources=["SRC-016"], related=["15_API_CONTRACTS/ADMIN_API.md"], reqs=["FR-022"])

    doc(SG + "AI_SAFETY_AND_GUARDRAILS.md", "AI Safety and Guardrails", SEC, tbl(["Risk", "Guardrail"], [
        ["Prompt injection", "Untrusted content delimited and labelled; never alters routing/tools; heuristics flag suspicious content"],
        ["Hallucinated facts", "Claims must map to evidence (WF-04 claim_check); numbers only from deterministic nodes"],
        ["Unauthorized actions", "Agents have no write tools for prices/orders/payments/messages; approvals required"],
        ["Deceptive customer interaction", "No AI impersonating humans in live channels; drafts human-sent"],
        ["Bias/unfair content", "Brand voice rules; review of drafts"],
        ["Data leakage", "No PII/secrets in prompts; provider data retention terms reviewed before activation"],
        ["Cost abuse", "Budgets, kill switch"],
    ]), related=["11_AGENTIC_AI/AGENTIC_PRINCIPLES.md", "12_LANGGRAPH/LANGGRAPH_SECURITY.md"])

    doc(SG + "HUMAN_APPROVAL_POLICY.md", "Human Approval Policy", SEC, tbl(["Action", "Approver", "Evidence required", "Mechanism"], [
        ["Production deployment", "Owner", "Release checklist", "Manual (owner runs wrangler)"],
        ["Database migration (staging/prod)", "Owner", "Migration diff + backup", "Manual"],
        ["Destructive data operation", "Owner", "Scope + backup", "Manual + audit"],
        ["Paid resource / plan upgrade", "Owner", "Pricing URL + cap", "Approval record"],
        ["Provider activation", "Owner", "PROVIDER_COST_POLICY items", "approval_requests (provider_policy)"],
        ["External communication (suppliers, customers bulk, marketplaces)", "Owner/admin", "Message content", "Approval or manual send"],
        ["Marketplace publication", "Owner", "Readiness checklist", "Manual in seller centre"],
        ["Product publication (own store)", "Owner/admin", "FR-017 checks", "approval_requests (publication)"],
        ["Price changes", "Owner", "Diff + margin", "approval_requests (price_change)"],
        ["Financial transactions: refunds, payment captures, supplier purchases", "Owner", "Order + reason", "approval_requests (refund) / manual"],
    ]) + "\n\nExisting `docs/SECURITY_AND_APPROVALS.md` list is fully covered.", sources=["SRC-016"], related=["22_DECISION_RECORDS/ADR-008-human-approval.md", "12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md"], reqs=["FR-015", "FR-016", "FR-017", "FR-020", "FR-021", "FR-037"])

    doc(SG + "EXTERNAL_ACTION_POLICY.md", "External Action Policy", SEC, ol(["Agents perform no external writes (messages, purchases, listings, form submissions).", "Browser automation (if ever enabled) runs read-only tasks unless a specific action is approved, and must stop before payment/commitment screens.", "Supplier contact is human-performed after owner approval during pilot.", "All external actions are audited with actor and approval id.", "Emergency: kill switch disables all providers; 'agents off' disables all workflows."]), related=["16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md"])

    doc(SG + "INCIDENT_RESPONSE.md", "Incident Response", SEC, tbl(["Phase", "Actions"], [
        ["Detect", "Error spikes, quota alerts, customer reports, audit anomalies"],
        ["Triage (severity S1-S3)", "S1: data breach, payment errors, site down; S2: degraded ordering; S3: minor"],
        ["Contain", "Kill switch providers, disable writes (maintenance flag), rollback Worker version, rotate secrets"],
        ["Eradicate & recover", "Fix, redeploy (owner), restore from backup if needed"],
        ["Notify", "Customers/regulator per UU PDP for personal-data breaches (timeline per legal review)"],
        ["Post-incident", "Blameless review within 5 days; actions tracked"],
    ]), sources=["SRC-015"], related=["20_OPERATIONS/INCIDENT_OPERATIONS.md"])

    doc(SG + "PRODUCTION_CHANGE_POLICY.md", "Production Change Policy", SEC, ol(["No GitHub Actions / CI/CD (owner constraint).", "All production changes are executed manually by the owner (or by an agent only with explicit per-change approval in conversation).", "Before deploy: tests green locally, release checklist, backup for migrations.", "Deploy to staging first; owner verifies; then production.", "Record deployment version id and commit SHA in a deployment log (docs or audit).", "Rollback plan written before deploy (ROLLBACK_STRATEGY)."]), related=["17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md"])
