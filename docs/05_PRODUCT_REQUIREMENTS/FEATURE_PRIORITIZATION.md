# Feature Prioritization (MoSCoW)

| Field | Value |
|---|---|
| Document ID | ZOV-05-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| FR | Title | MoSCoW | Release | Rationale |
|---|---|---|---|---|
| FR-001 | Operator authentication | Must | MVP-1 | Only known people may reach commerce operations. |
| FR-002 | Workspace onboarding and setup | Should | MVP-1 | A tenant boundary must exist before any data is created. |
| FR-003 | Membership and role management | Must | MVP-1 | Least-privilege staffing. |
| FR-004 | Server-side authorization | Must | MVP-1 | Prevent privilege escalation and tenant leakage. |
| FR-005 | Category management | Must | MVP-1 | Catalog navigation and category strategy. |
| FR-006 | Product catalog lifecycle | Must | MVP-1 | Single controlled catalog source of truth. |
| FR-007 | Product media storage | Should | MVP-2 | Customers evaluate products visually. |
| FR-008 | Product research request | Must | MVP-1 | Structured, repeatable product discovery. |
| FR-009 | Evidence collection with provenance | Must | MVP-1 | Recommendations must be traceable to sources. |
| FR-010 | Product evaluation scoring | Must | MVP-1 | Comparable, explainable decisions. |
| FR-011 | Supplier directory | Must | MVP-1 | Know who fulfils what. |
| FR-012 | Supplier qualification | Must | MVP-1 | Avoid unreliable suppliers. |
| FR-013 | Supplier offers and freshness | Must | MVP-1 | Prices and stock change; stale data causes losses. |
| FR-014 | Deterministic margin calculation | Must | MVP-1 | Pricing decisions need exact numbers. |
| FR-015 | Price change approval | Must | MVP-1 | Price changes are sensitive business actions. |
| FR-016 | Product approval | Must | MVP-1 | Agents recommend, humans decide. |
| FR-017 | Publication readiness gate | Must | MVP-1 | Never publish an unready product. |
| FR-018 | Agent run monitoring | Must | MVP-1 | Operators supervise agents. |
| FR-019 | Agent run detail, cancel and resume | Must | MVP-1 | Debuggability and control. |
| FR-020 | Human approval queue | Must | MVP-1 | One place for accountable decisions. |
| FR-021 | Provider registry and kill switch | Must | MVP-1 | Rp0-first and safety. |
| FR-022 | Audit log | Must | MVP-1 | Accountability and incident forensics. |
| FR-023 | Executive dashboard | Should | MVP-1 | Owner sees business health at a glance. |
| FR-024 | Analytics and funnel reports | Could | Pilot | Evidence-led iteration. |
| FR-025 | Order operations | Should | Pilot | Operate pilot orders. |
| FR-026 | Fulfillment monitoring | Should | Pilot | Fulfillment reliability is a North Star input. |
| FR-027 | Workspace settings | Should | MVP-1 | Policy is data, not code. |
| FR-028 | Storefront browsing | Must | MVP-2 | Customers discover products. |
| FR-029 | Product search | Should | MVP-2 | Findability. |
| FR-030 | Product detail and gallery | Must | MVP-2 | Informed purchase decision. |
| FR-031 | Cart | Should | MVP-2 | Multi-item purchase. |
| FR-032 | Checkout and order creation | Must | Pilot | Convert intent into an order. |
| FR-033 | Payment status | Must | Pilot | Trustworthy payment state. |
| FR-034 | Order tracking | Should | Pilot | Reduce 'where is my order' contacts. |
| FR-035 | Customer account and purchase history | Should | Pilot | Repeat purchase and data rights. |
| FR-036 | Customer support request | Should | Pilot | Accessible support builds trust. |
| FR-037 | Returns and refund request | Should | Pilot | Clear, fair post-purchase handling. |
| FR-038 | Support reply drafting | Could | Pilot | Faster support without losing accountability. |
| FR-039 | Catalog content drafting | Could | MVP-2 | Consistent listings with less effort. |
| FR-040 | Cost and quota governance | Must | MVP-1 | Rp0-first enforcement. |

**Won't have (this cycle):** loyalty, coupons engine, affiliate, native apps, ads automation, automated supplier purchasing, automated marketplace publishing, cross-border.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [02_PRODUCT_STRATEGY/PRODUCT_PRIORITIZATION.md](../02_PRODUCT_STRATEGY/PRODUCT_PRIORITIZATION.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
