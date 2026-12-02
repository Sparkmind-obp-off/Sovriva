# UI/UX Screen Specification

| Field | Value |
|---|---|
| Document ID | ZOV-06-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## A. Customer commerce experience

### SCR-C01 Homepage
| Aspect | Specification |
|---|---|
| Purpose | Establish trust and route to categories/products |
| Target user | Visitor |
| Primary action | Browse featured category |
| Secondary actions | Search, View policies |
| Permission | public |
| Related requirements | FR-028 |
| Related acceptance criteria | AC-033 |

### SCR-C02 Category listing
| Aspect | Specification |
|---|---|
| Purpose | Show category tree and entry points |
| Target user | Visitor |
| Primary action | Open category |
| Secondary actions | Filter, Sort |
| Permission | public |
| Related requirements | FR-028 |
| Related acceptance criteria | AC-033 |

### SCR-C03 Search results
| Aspect | Specification |
|---|---|
| Purpose | Show products matching a query |
| Target user | Visitor |
| Primary action | Open product |
| Secondary actions | Refine filters, Clear search |
| Permission | public |
| Related requirements | FR-029 |
| Related acceptance criteria | AC-034 |

### SCR-C04 Product listing
| Aspect | Specification |
|---|---|
| Purpose | Paginated product grid within a category |
| Target user | Visitor |
| Primary action | Open product |
| Secondary actions | Sort, Filter by price |
| Permission | public |
| Related requirements | FR-028 |
| Related acceptance criteria | AC-033 |

### SCR-C05 Product detail
| Aspect | Specification |
|---|---|
| Purpose | Support an informed purchase decision |
| Target user | Visitor |
| Primary action | Add to cart |
| Secondary actions | Choose variant, Ask a question, Read return policy |
| Permission | public |
| Related requirements | FR-030 |
| Related acceptance criteria | AC-035 |

### SCR-C06 Product image gallery
| Aspect | Specification |
|---|---|
| Purpose | Inspect product visuals |
| Target user | Visitor |
| Primary action | Swipe/zoom image |
| Secondary actions | Close gallery |
| Permission | public |
| Related requirements | FR-007, FR-030 |
| Related acceptance criteria | AC-011, AC-035 |

### SCR-C07 Cart
| Aspect | Specification |
|---|---|
| Purpose | Review items before checkout |
| Target user | Shopper |
| Primary action | Proceed to checkout |
| Secondary actions | Change quantity, Remove item |
| Permission | public (guest) / customer |
| Related requirements | FR-031 |
| Related acceptance criteria | AC-036 |

### SCR-C08 Checkout
| Aspect | Specification |
|---|---|
| Purpose | Collect address/contact and confirm total |
| Target user | Shopper |
| Primary action | Place order |
| Secondary actions | Edit cart, Apply address book (signed-in) |
| Permission | public (guest) / customer |
| Related requirements | FR-032 |
| Related acceptance criteria | AC-037, AC-038 |

### SCR-C09 Payment status
| Aspect | Specification |
|---|---|
| Purpose | Show payment instructions/state |
| Target user | Customer |
| Primary action | Complete payment (provider page) |
| Secondary actions | Refresh status, Contact support |
| Permission | order token or customer |
| Related requirements | FR-033 |
| Related acceptance criteria | AC-039 |

### SCR-C10 Order confirmation
| Aspect | Specification |
|---|---|
| Purpose | Confirm order and next steps |
| Target user | Customer |
| Primary action | Track order |
| Secondary actions | Continue shopping |
| Permission | order token or customer |
| Related requirements | FR-032 |
| Related acceptance criteria | AC-037, AC-038 |

### SCR-C11 Order tracking
| Aspect | Specification |
|---|---|
| Purpose | Show order timeline and shipment |
| Target user | Customer |
| Primary action | Open courier tracking |
| Secondary actions | Contact support, Request return |
| Permission | order token or customer |
| Related requirements | FR-034 |
| Related acceptance criteria | AC-040 |

### SCR-C12 Customer account
| Aspect | Specification |
|---|---|
| Purpose | Manage profile, addresses, data rights |
| Target user | Customer |
| Primary action | Save profile |
| Secondary actions | Request data deletion, Sign out |
| Permission | customer |
| Related requirements | FR-035 |
| Related acceptance criteria | AC-041 |

### SCR-C13 Purchase history
| Aspect | Specification |
|---|---|
| Purpose | List past orders and reorder |
| Target user | Customer |
| Primary action | Open order |
| Secondary actions | Buy again |
| Permission | customer |
| Related requirements | FR-035 |
| Related acceptance criteria | AC-041 |

### SCR-C14 Customer support
| Aspect | Specification |
|---|---|
| Purpose | Get help with an order or question |
| Target user | Customer, visitor |
| Primary action | Submit ticket |
| Secondary actions | Read FAQ, Open WhatsApp (if configured) |
| Permission | public / customer |
| Related requirements | FR-036 |
| Related acceptance criteria | AC-042 |

### SCR-C15 Returns and refund information
| Aspect | Specification |
|---|---|
| Purpose | Explain policy and accept return requests |
| Target user | Customer |
| Primary action | Request return |
| Secondary actions | Read policy |
| Permission | public (policy) / customer (request) |
| Related requirements | FR-037 |
| Related acceptance criteria | AC-043 |

## B. Internal commerce operations

### SCR-O01 Login
| Aspect | Specification |
|---|---|
| Purpose | Authenticate an operator |
| Target user | All operators |
| Primary action | Sign in with Clerk |
| Secondary actions | Forgot password (Clerk), Switch account |
| Permission | public |
| Related requirements | FR-001 |
| Related acceptance criteria | AC-001, AC-002 |

### SCR-O02 Onboarding
| Aspect | Specification |
|---|---|
| Purpose | Guide the first owner through brand, policies and first workspace |
| Target user | Owner |
| Primary action | Complete setup |
| Secondary actions | Skip optional steps, Save draft |
| Permission | authenticated, no workspace |
| Related requirements | FR-002 |
| Related acceptance criteria | AC-003 |

### SCR-O03 Workspace setup
| Aspect | Specification |
|---|---|
| Purpose | Configure workspace identity and defaults |
| Target user | Owner |
| Primary action | Save workspace |
| Secondary actions | Invite members |
| Permission | owner |
| Related requirements | FR-002 |
| Related acceptance criteria | AC-003 |

### SCR-O04 Executive dashboard
| Aspect | Specification |
|---|---|
| Purpose | Show business health and pending decisions |
| Target user | Owner, admin |
| Primary action | Open approval queue |
| Secondary actions | Change date range, Drill into metric |
| Permission | owner, admin, analyst |
| Related requirements | FR-023 |
| Related acceptance criteria | AC-028 |

### SCR-O05 Product catalog
| Aspect | Specification |
|---|---|
| Purpose | Browse and filter all products by lifecycle state |
| Target user | Operator |
| Primary action | Create product |
| Secondary actions | Bulk pause, Export CSV |
| Permission | operator+ (read: analyst) |
| Related requirements | FR-006 |
| Related acceptance criteria | AC-009, AC-010 |

### SCR-O06 Product detail management
| Aspect | Specification |
|---|---|
| Purpose | Edit product, variants, media, content drafts |
| Target user | Operator |
| Primary action | Save changes |
| Secondary actions | Request publication, Generate content draft, Upload media |
| Permission | operator+ |
| Related requirements | FR-006, FR-007, FR-039 |
| Related acceptance criteria | AC-009, AC-010, AC-011, AC-045 |

### SCR-O07 Category management
| Aspect | Specification |
|---|---|
| Purpose | Maintain category tree |
| Target user | Admin, operator |
| Primary action | Create category |
| Secondary actions | Reorder, Deactivate |
| Permission | operator+ |
| Related requirements | FR-005 |
| Related acceptance criteria | AC-008 |

### SCR-O08 Product research
| Aspect | Specification |
|---|---|
| Purpose | Start and list research requests |
| Target user | Operator, analyst |
| Primary action | New research request |
| Secondary actions | Filter runs, Re-run with new constraints |
| Permission | operator+ (create), analyst (read) |
| Related requirements | FR-008 |
| Related acceptance criteria | AC-012 |

### SCR-O09 Product opportunity detail
| Aspect | Specification |
|---|---|
| Purpose | Review evidence, score and recommendation |
| Target user | Operator, owner |
| Primary action | Send for approval |
| Secondary actions | Reject, Request more evidence |
| Permission | operator+ |
| Related requirements | FR-009, FR-010 |
| Related acceptance criteria | AC-013, AC-014 |

### SCR-O10 Supplier directory
| Aspect | Specification |
|---|---|
| Purpose | List suppliers by status and score |
| Target user | Operator |
| Primary action | Add supplier |
| Secondary actions | Filter, Pause supplier |
| Permission | operator+ |
| Related requirements | FR-011 |
| Related acceptance criteria | AC-015 |

### SCR-O11 Supplier profile
| Aspect | Specification |
|---|---|
| Purpose | Supplier details, offers, performance history |
| Target user | Operator |
| Primary action | Add/refresh offer |
| Secondary actions | Edit, Start qualification |
| Permission | operator+ |
| Related requirements | FR-011, FR-013 |
| Related acceptance criteria | AC-015, AC-017 |

### SCR-O12 Supplier qualification
| Aspect | Specification |
|---|---|
| Purpose | Complete checklist and submit for decision |
| Target user | Operator, owner |
| Primary action | Submit for approval |
| Secondary actions | Attach evidence, Save progress |
| Permission | operator+ (submit), owner/admin (decide) |
| Related requirements | FR-012 |
| Related acceptance criteria | AC-016 |

### SCR-O13 Margin calculator
| Aspect | Specification |
|---|---|
| Purpose | Compute contribution margin and propose price |
| Target user | Operator, owner |
| Primary action | Calculate |
| Secondary actions | Save scenario, Propose price change |
| Permission | operator+ |
| Related requirements | FR-014, FR-015 |
| Related acceptance criteria | AC-018, AC-019 |

### SCR-O14 Product approval
| Aspect | Specification |
|---|---|
| Purpose | Final readiness checklist and approval for a product |
| Target user | Owner, admin |
| Primary action | Approve / Reject |
| Secondary actions | Request changes |
| Permission | owner, admin |
| Related requirements | FR-016, FR-017 |
| Related acceptance criteria | AC-020, AC-021, AC-022 |

### SCR-O15 Agent run monitor
| Aspect | Specification |
|---|---|
| Purpose | Supervise agent workflow runs |
| Target user | Operator, admin |
| Primary action | Open run |
| Secondary actions | Filter by workflow/status, Cancel run |
| Permission | operator+ (read), admin (cancel any) |
| Related requirements | FR-018, FR-040 |
| Related acceptance criteria | AC-023, AC-046 |

### SCR-O16 Agent run detail
| Aspect | Specification |
|---|---|
| Purpose | Inspect node timeline, state, evidence and errors |
| Target user | Operator, admin |
| Primary action | Go to pending approval |
| Secondary actions | Cancel, Copy correlation id |
| Permission | operator+ |
| Related requirements | FR-019 |
| Related acceptance criteria | AC-024 |

### SCR-O17 Human approval queue
| Aspect | Specification |
|---|---|
| Purpose | Decide pending sensitive actions |
| Target user | Owner, admin |
| Primary action | Approve / Reject with note |
| Secondary actions | Filter, Delegate (future) |
| Permission | owner, admin (by approval type) |
| Related requirements | FR-015, FR-016, FR-020 |
| Related acceptance criteria | AC-019, AC-020, AC-021, AC-025 |

### SCR-O18 Order operations
| Aspect | Specification |
|---|---|
| Purpose | Manage pilot orders and support tickets |
| Target user | Operator |
| Primary action | Update order status |
| Secondary actions | Request cancellation, Draft support reply |
| Permission | operator+ |
| Related requirements | FR-025, FR-038 |
| Related acceptance criteria | AC-030, AC-044 |

### SCR-O19 Fulfillment monitoring
| Aspect | Specification |
|---|---|
| Purpose | Track shipments and exceptions |
| Target user | Operator |
| Primary action | Update tracking |
| Secondary actions | Escalate exception |
| Permission | operator+ |
| Related requirements | FR-026 |
| Related acceptance criteria | AC-031 |

### SCR-O20 Analytics
| Aspect | Specification |
|---|---|
| Purpose | Funnel, profitability, supplier reliability |
| Target user | Owner, analyst |
| Primary action | Change report |
| Secondary actions | Export CSV |
| Permission | owner, admin, analyst |
| Related requirements | FR-024 |
| Related acceptance criteria | AC-029 |

### SCR-O21 Provider configuration
| Aspect | Specification |
|---|---|
| Purpose | View provider policies, usage, request activation, kill switch |
| Target user | Owner |
| Primary action | Request activation |
| Secondary actions | Kill switch, Edit limits (owner) |
| Permission | owner (write), admin (read) |
| Related requirements | FR-021, FR-040 |
| Related acceptance criteria | AC-026, AC-046 |

### SCR-O22 Role and permission management
| Aspect | Specification |
|---|---|
| Purpose | Members and roles |
| Target user | Owner, admin |
| Primary action | Invite member |
| Secondary actions | Change role, Suspend |
| Permission | owner, admin |
| Related requirements | FR-003 |
| Related acceptance criteria | AC-004, AC-005 |

### SCR-O23 Audit log
| Aspect | Specification |
|---|---|
| Purpose | Search immutable audit events |
| Target user | Owner, admin |
| Primary action | Search |
| Secondary actions | Export, Open correlated run |
| Permission | owner, admin |
| Related requirements | FR-022 |
| Related acceptance criteria | AC-027 |

### SCR-O24 Settings
| Aspect | Specification |
|---|---|
| Purpose | Workspace policies (margin floor, freshness, SLA, legal pages) |
| Target user | Owner |
| Primary action | Save settings |
| Secondary actions | Reset to defaults |
| Permission | owner (write), admin (read) |
| Related requirements | FR-027 |
| Related acceptance criteria | AC-032 |

Layout, components, data, states, responsive and accessibility details per screen: WIREFRAME_SPECIFICATIONS.md.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/WIREFRAME_SPECIFICATIONS.md](WIREFRAME_SPECIFICATIONS.md)
- [05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
