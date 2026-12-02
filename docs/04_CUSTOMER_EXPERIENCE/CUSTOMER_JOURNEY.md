# Customer Journey (13 stages)

| Field | Value |
|---|---|
| Document ID | ZOV-04-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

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

| ID | Stage | User goal | User actions | System response | Touchpoints | Data | Pain points | Failure scenario | Recovery | Success criteria |
|---|---|---|---|---|---|---|---|---|---|---|
| CJ-01 | Awareness | Learns ZOVRENA exists | Sees content/marketplace listing | Brand content, listing | Social, marketplace | - | Unknown brand, low trust | No traffic | Organic content plan | Profile visit |
| CJ-02 | Discovery | Find relevant product | Browses category/search | Lists published products only | SCR-C01..C04 | Product, Category | Too many options elsewhere | Search returns nothing | Suggest categories (FR-029) | PDP open |
| CJ-03 | Consideration | Shortlist | Compares with marketplace | Shows total price, policy summary | SCR-C05 | Price, shipping estimate | Hidden costs | Shipping estimate unavailable | Show range + explanation | Add-to-cart |
| CJ-04 | Product evaluation | Assess quality and fit | Views gallery, specs, reviews (later) | Gallery, verified specs, stock freshness | SCR-C05, SCR-C06 | ProductMedia, Variant | Doubt about photos | Stale stock | Disable add-to-cart, show 'confirming availability' | Confident decision |
| CJ-05 | Purchase | Commit | Adds to cart | Validates stock and price | SCR-C07 | Cart | Price changed | Item unavailable | Notice + alternatives | Cart ready |
| CJ-06 | Checkout | Provide details quickly | Enters address/contact | Validates, computes total, creates order (idempotent) | SCR-C08 | Order, Customer, Address | Long forms | Duplicate submit | Idempotency-Key | Order created |
| CJ-07 | Payment | Pay safely | Pays via provider | Shows instructions; webhook updates status | SCR-C09 | PaymentReference | Payment confusion | Expired/failed payment | Retry/choose other method | Paid |
| CJ-08 | Fulfillment | Know it is being handled | Waits | Order forwarded to supplier; status updates | Email/WhatsApp (if configured) | Fulfillment | Silence | Supplier delay | Proactive delay notice | Shipped with AWB |
| CJ-09 | Delivery | Receive on time | Tracks | Tracking page | SCR-C11 | Fulfillment | No tracking | Lost/late | Exception triage (WF-08) | Delivered |
| CJ-10 | Post-purchase | Satisfaction | Uses product | Follow-up message, return info | SCR-C15 | Order | Defect | Return outside window | Human review, never auto-reject | No complaint |
| CJ-11 | Support | Get help | Opens ticket | Ticket ref + SLA; human reply (drafted by WF-05) | SCR-C14 | SupportTicket | Slow response | SLA breach | Escalation to admin | Resolved |
| CJ-12 | Repeat purchase | Buy again easily | Reorders | Purchase history, buy again | SCR-C13 | Order | Forgot store | - | Consent-based reminder | Second order |
| CJ-13 | Advocacy | Recommend | Shares/reviews | Review request (later) | Marketplace review, social | - | - | Negative review | Respond publicly with fix | Referral/review |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md](PURCHASE_JOURNEY.md)
- [04_CUSTOMER_EXPERIENCE/SERVICE_BLUEPRINT.md](SERVICE_BLUEPRINT.md)
- [06_UX_UI_DESIGN/USER_FLOW_CATALOG.md](../06_UX_UI_DESIGN/USER_FLOW_CATALOG.md)

## Related requirements

FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
