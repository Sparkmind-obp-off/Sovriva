# Wireframe Specifications

| Field | Value |
|---|---|
| Document ID | ZOV-06-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Senior Product Designer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Text wireframes (layout regions top-to-bottom). Visual mockups are a later design task.

```
SCR-C05 Product detail (mobile 360px)
+--------------------------------+
| < Back      ZOVRENA     [cart] |
| [   gallery image 1/5      ]   |
| Title (2 lines max)            |
| Rp128.000   (variant: Hitam)   |
| [o Hitam] [o Putih]            |
| Stok tersedia - dicek 3 jam lalu|
| Est. ongkir Rp9.000-15.000     |
| Spesifikasi  v                 |
| Kebijakan retur  v             |
|--------------------------------|
| [  Tambah ke keranjang  ]      |  <- sticky
+--------------------------------+
```

### SCR-C01 Homepage
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Header (logo, search, cart) / Hero with value statement + trust strip (pengiriman, retur, dukungan) / Featured categories grid / Curated products row / 'Mengapa ZOVRENA' / Footer |
| Components | ProductCard, CategoryTile, TrustBadge |
| Data requirements | GET storefront/categories, products?featured=1 |
| Loading state | Skeleton cards |
| Empty state | 'Produk segera hadir' + support link (no products published) |
| Error state | Cached fallback message |
| Responsive behaviour | 1 col mobile, 2-4 col desktop |
| Accessibility | Hero text not in image; skip link |
| Permission | public |

### SCR-C02 Category listing
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Header / Category tree list with counts / Footer |
| Components | CategoryTile, Breadcrumb |
| Data requirements | GET storefront/categories |
| Loading state | Skeleton list |
| Empty state | 'Belum ada kategori' |
| Error state | Retry button |
| Responsive behaviour | List mobile, grid desktop |
| Accessibility | Headings hierarchy |
| Permission | public |

### SCR-C03 Search results
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Search bar (sticky) / Filter chips / Result grid / Pagination |
| Components | SearchInput, FilterChip, ProductCard |
| Data requirements | GET storefront/search |
| Loading state | Skeleton grid |
| Empty state | No result: suggestions + categories |
| Error state | Retry |
| Responsive behaviour | Filters in bottom sheet on mobile |
| Accessibility | Results count announced via aria-live |
| Permission | public |

### SCR-C04 Product listing
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Breadcrumb / Title + count / Sort + filter / Product grid / Load more |
| Components | ProductCard, SortSelect, PriceFilter |
| Data requirements | GET storefront/products?category= |
| Loading state | Skeleton |
| Empty state | 'Belum ada produk di kategori ini' |
| Error state | Retry |
| Responsive behaviour | 2 col mobile, 4 desktop |
| Accessibility | Card is single link; price read as 'Rp128.000' |
| Permission | public |

### SCR-C05 Product detail
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Gallery / Title, price, variant selector / Stock freshness state / Shipping estimate / Add to cart (sticky on mobile) / Specs / Return summary / Support CTA |
| Components | Gallery, VariantSelector, PriceTag, StockState, StickyCTA |
| Data requirements | GET storefront/products/{slug} |
| Loading state | Skeleton blocks |
| Empty state | 404 page with search |
| Error state | Stale offer: disabled CTA |
| Responsive behaviour | Sticky CTA bottom on mobile; 2-column desktop |
| Accessibility | Variant radios labeled; contrast AA |
| Permission | public |

### SCR-C06 Product image gallery
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Full-screen modal / Image / Thumbnails / Close |
| Components | GalleryModal |
| Data requirements | media list |
| Loading state | Blur placeholder |
| Empty state | Placeholder image |
| Error state | Broken image fallback |
| Responsive behaviour | Swipe mobile, arrows desktop |
| Accessibility | Focus trap, Esc closes, alt text |
| Permission | public |

### SCR-C07 Cart
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Item list (image, name, variant, qty stepper, price) / Price-change notices / Summary / Checkout button |
| Components | CartItem, QtyStepper, Notice, Summary |
| Data requirements | GET/PUT storefront/cart |
| Loading state | Skeleton |
| Empty state | 'Keranjang kosong' + browse CTA |
| Error state | Item unavailable notice |
| Responsive behaviour | Single column |
| Accessibility | Stepper buttons labeled |
| Permission | public (guest) / customer |

### SCR-C08 Checkout
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Contact / Address (province-city-district) / Shipping option / Order review / Place order |
| Components | Form, AddressFields, RadioGroup, Summary |
| Data requirements | POST storefront/checkout |
| Loading state | Button spinner, disabled during submit |
| Empty state | - |
| Error state | Field errors + top summary |
| Responsive behaviour | Single column |
| Accessibility | Labels, error association, autocomplete attributes |
| Permission | public (guest) / customer |

### SCR-C09 Payment status
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Order number / Amount / Payment instructions or provider redirect / Status badge / Refresh |
| Components | StatusBadge, CopyField, Timer |
| Data requirements | GET storefront/orders/{id}/payment |
| Loading state | Polling indicator |
| Empty state | - |
| Error state | Expired/failed with retry |
| Responsive behaviour | Single column |
| Accessibility | Status changes announced aria-live |
| Permission | order token or customer |

### SCR-C10 Order confirmation
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Success message / Order summary / Next steps / Track + create account CTA |
| Components | SuccessPanel, Summary |
| Data requirements | GET storefront/orders/{id} |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Order not found |
| Responsive behaviour | Single column |
| Accessibility | Focus moves to heading |
| Permission | order token or customer |

### SCR-C11 Order tracking
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Timeline (paid, processed, shipped, delivered) / Courier + AWB copy / Support + return CTA |
| Components | Timeline, CopyField |
| Data requirements | GET storefront/orders/{id}/tracking |
| Loading state | Skeleton |
| Empty state | 'Menunggu pengiriman' |
| Error state | Tracking unavailable |
| Responsive behaviour | Single column |
| Accessibility | Ordered list semantics |
| Permission | order token or customer |

### SCR-C12 Customer account
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Profile / Addresses / Consent settings / Data deletion request / Sign out |
| Components | Form, AddressCard, Toggle |
| Data requirements | GET storefront/me |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Save error |
| Responsive behaviour | Single column |
| Accessibility | Toggle has text state |
| Permission | customer |

### SCR-C13 Purchase history
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Order list (date, total, status) / Buy again |
| Components | OrderRow |
| Data requirements | GET storefront/me/orders |
| Loading state | Skeleton |
| Empty state | 'Belum ada pesanan' |
| Error state | Retry |
| Responsive behaviour | Cards mobile, table desktop |
| Accessibility | Table headers |
| Permission | customer |

### SCR-C14 Customer support
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | FAQ accordion / Ticket form (order optional) / Contact channels / Ticket confirmation |
| Components | Accordion, Form |
| Data requirements | POST storefront/support-tickets |
| Loading state | Submit spinner |
| Empty state | - |
| Error state | Field errors |
| Responsive behaviour | Single column |
| Accessibility | Accordion buttons aria-expanded |
| Permission | public / customer |

### SCR-C15 Returns and refund information
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Policy text / Eligibility checker / Return request form |
| Components | PolicyText, Form |
| Data requirements | POST storefront/return-requests |
| Loading state | Spinner |
| Empty state | - |
| Error state | Outside window: accepted + review notice |
| Responsive behaviour | Single column |
| Accessibility | Plain language |
| Permission | public (policy) / customer (request) |

### SCR-O01 Login
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Centered card / Clerk sign-in component / Environment badge (DEV/STAGING/PROD) |
| Components | AuthCard, EnvBadge |
| Data requirements | Clerk |
| Loading state | Clerk loader |
| Empty state | - |
| Error state | Auth error message |
| Responsive behaviour | Same |
| Accessibility | Clerk component a11y verified in spike |
| Permission | public |

### SCR-O02 Onboarding
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Stepper (5 steps) / Step content / Back-Next |
| Components | Stepper, Form |
| Data requirements | POST workspaces, PATCH settings |
| Loading state | Step spinner |
| Empty state | - |
| Error state | Inline errors |
| Responsive behaviour | Single column |
| Accessibility | Step status announced |
| Permission | authenticated, no workspace |

### SCR-O03 Workspace setup
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Workspace form / Defaults / Invite section |
| Components | Form |
| Data requirements | PATCH settings, POST members |
| Loading state | Spinner |
| Empty state | - |
| Error state | Errors |
| Responsive behaviour | Single column |
| Accessibility | - |
| Permission | owner |

### SCR-O04 Executive dashboard
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | KPI row (PFO, margin, refund rate, on-time) / Pending approvals list / Alerts (stale offers, exceptions, provider budget) / Agent success |
| Components | KpiCard, ApprovalList, AlertList, Sparkline |
| Data requirements | GET analytics/summary, approvals?status=pending |
| Loading state | Skeleton KPIs |
| Empty state | 'Belum ada data pesanan' explanation |
| Error state | Partial failure per widget |
| Responsive behaviour | 4 col desktop, 1 col mobile |
| Accessibility | KPI values with text, not color only |
| Permission | owner, admin, analyst |

### SCR-O05 Product catalog
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Filters (status, category, supplier, stale) / Data table / Bulk actions / Create |
| Components | DataTable, FilterBar, StatusBadge |
| Data requirements | GET products |
| Loading state | Table skeleton |
| Empty state | Empty + 'Mulai riset produk' CTA |
| Error state | Retry |
| Responsive behaviour | Horizontal scroll on tablet |
| Accessibility | Sortable headers aria-sort |
| Permission | operator+ (read: analyst) |

### SCR-O06 Product detail management
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Header (status, actions) / Tabs: Detail, Variants, Media, Suppliers & offers, Content draft, History |
| Components | Tabs, Form, MediaUploader, AiDraftPanel, AuditTimeline |
| Data requirements | GET/PATCH products/{id}, media |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Save conflict (409) banner |
| Responsive behaviour | Tabs collapse to select on mobile |
| Accessibility | Tab keyboard navigation |
| Permission | operator+ |

### SCR-O07 Category management
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Tree view / Detail panel |
| Components | TreeView, Form |
| Data requirements | GET/POST/PATCH categories |
| Loading state | Skeleton |
| Empty state | Empty + create |
| Error state | In-use delete refusal |
| Responsive behaviour | Stacked on mobile |
| Accessibility | Tree keyboard pattern |
| Permission | operator+ |

### SCR-O08 Product research
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | New request form (keyword/category, price band, constraints, budget) / Runs table |
| Components | Form, DataTable, BudgetField |
| Data requirements | POST research/requests, GET research/requests |
| Loading state | Spinner |
| Empty state | Empty + example request |
| Error state | Provider disabled notice |
| Responsive behaviour | Stacked |
| Accessibility | - |
| Permission | operator+ (create), analyst (read) |

### SCR-O09 Product opportunity detail
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Score header (0-100, recommendation) / Rubric breakdown table / Evidence list with provenance / Margin summary / Actions |
| Components | ScoreGauge (with number), RubricTable, EvidenceItem, MarginSummary |
| Data requirements | GET research/{id}, evidence |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Evidence fetch error |
| Responsive behaviour | Stacked |
| Accessibility | Gauge has numeric text |
| Permission | operator+ |

### SCR-O10 Supplier directory
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Filters / Supplier table (status, score, lead time, last checked) |
| Components | DataTable |
| Data requirements | GET suppliers |
| Loading state | Skeleton |
| Empty state | Empty + add |
| Error state | Retry |
| Responsive behaviour | Scroll |
| Accessibility | - |
| Permission | operator+ |

### SCR-O11 Supplier profile
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Header / Tabs: Profile, Offers (freshness badges), Qualification, Performance, History |
| Components | Tabs, OfferTable, FreshnessBadge |
| Data requirements | GET suppliers/{id}, offers |
| Loading state | Skeleton |
| Empty state | No offers |
| Error state | Retry |
| Responsive behaviour | Tabs->select |
| Accessibility | - |
| Permission | operator+ |

### SCR-O12 Supplier qualification
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Checklist (mandatory marked) / Evidence attachments / WF-02 summary (AI draft label) / Score / Submit |
| Components | Checklist, AiDraftPanel, ScoreBadge |
| Data requirements | POST qualifications |
| Loading state | Spinner |
| Empty state | - |
| Error state | Missing items list |
| Responsive behaviour | Stacked |
| Accessibility | Checklist uses fieldset/legend |
| Permission | operator+ (submit), owner/admin (decide) |

### SCR-O13 Margin calculator
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Inputs (price, costs, fees, return reserve) / Results (total cost, contribution, margin %, floor check) / Scenario save / Propose price change |
| Components | MoneyInput, ResultPanel |
| Data requirements | POST pricing/margin-calculations |
| Loading state | Inline |
| Empty state | - |
| Error state | Validation errors |
| Responsive behaviour | Stacked |
| Accessibility | Results in live region |
| Permission | operator+ |

### SCR-O14 Product approval
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Readiness checklist (green/red with reasons) / Summary / Approve-Reject with mandatory note |
| Components | ReadinessList, DecisionForm |
| Data requirements | GET products/{id}, POST approvals/{id}/decision |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Not-ready reasons |
| Responsive behaviour | Stacked |
| Accessibility | Status icons + text |
| Permission | owner, admin |

### SCR-O15 Agent run monitor
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Filters (workflow, status, date) / Runs table (status, duration, cost est., interrupts) |
| Components | DataTable, StatusBadge |
| Data requirements | GET agent-runs |
| Loading state | Skeleton |
| Empty state | Empty |
| Error state | Retry |
| Responsive behaviour | Scroll |
| Accessibility | - |
| Permission | operator+ (read), admin (cancel any) |

### SCR-O16 Agent run detail
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Header (status, thread_id, correlation_id) / Node timeline / State snapshot (redacted JSON) / Evidence / Errors / Usage |
| Components | Timeline, JsonViewer, UsagePanel |
| Data requirements | GET agent-runs/{id} |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Load error |
| Responsive behaviour | Stacked |
| Accessibility | JSON viewer keyboard accessible |
| Permission | operator+ |

### SCR-O17 Human approval queue
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Filter tabs by type / Queue list (age, risk, requester) / Detail drawer with diff + evidence / Decision form |
| Components | QueueList, DiffView, DecisionForm |
| Data requirements | GET approvals, POST decision |
| Loading state | Skeleton |
| Empty state | 'Tidak ada persetujuan tertunda' |
| Error state | 409 already decided |
| Responsive behaviour | Drawer full-screen on mobile |
| Accessibility | Drawer focus management |
| Permission | owner, admin (by approval type) |

### SCR-O18 Order operations
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Order table / Order detail drawer (items, payment ref, fulfillment, tickets) / Transition form / Support reply editor with AI draft |
| Components | DataTable, Drawer, AiDraftPanel |
| Data requirements | GET orders, POST transitions, draft-replies |
| Loading state | Skeleton |
| Empty state | Empty |
| Error state | Transition 409 |
| Responsive behaviour | Scroll |
| Accessibility | - |
| Permission | operator+ |

### SCR-O19 Fulfillment monitoring
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Exception filters / Fulfillment table (ETA, status, exception) / Update tracking form |
| Components | DataTable, Form |
| Data requirements | GET/PATCH fulfillments |
| Loading state | Skeleton |
| Empty state | Empty |
| Error state | Retry |
| Responsive behaviour | Scroll |
| Accessibility | - |
| Permission | operator+ |

### SCR-O20 Analytics
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Report selector / Date range / Charts with data tables / Export |
| Components | Chart (with table alternative), DateRange |
| Data requirements | GET analytics/* |
| Loading state | Skeleton |
| Empty state | No data explanation |
| Error state | Retry |
| Responsive behaviour | Stacked |
| Accessibility | Every chart has tabular alternative |
| Permission | owner, admin, analyst |

### SCR-O21 Provider configuration
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Provider table (capability, enabled, mode, limits, usage, cost class) / Activation request / Kill switch (confirm) |
| Components | DataTable, ConfirmDialog |
| Data requirements | GET providers, usage; POST activation/kill |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Errors |
| Responsive behaviour | Scroll |
| Accessibility | Kill switch requires typed confirmation |
| Permission | owner (write), admin (read) |

### SCR-O22 Role and permission management
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Members table / Invite form / Role change / Suspend |
| Components | DataTable, Form, ConfirmDialog |
| Data requirements | GET/POST/PATCH admin/members |
| Loading state | Skeleton |
| Empty state | Only owner |
| Error state | 403 for disallowed role grant |
| Responsive behaviour | Scroll |
| Accessibility | - |
| Permission | owner, admin |

### SCR-O23 Audit log
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Search filters (actor, action, resource, correlation, date) / Event table / Event detail |
| Components | DataTable, JsonViewer |
| Data requirements | GET admin/audit-events |
| Loading state | Skeleton |
| Empty state | No events |
| Error state | Retry |
| Responsive behaviour | Scroll |
| Accessibility | - |
| Permission | owner, admin |

### SCR-O24 Settings
| Aspect | Specification |
|---|---|
| Information hierarchy / layout regions | Sections: Commerce policy, Freshness, Approvals SLA, Legal pages, Notifications |
| Components | Form |
| Data requirements | GET/PATCH settings |
| Loading state | Skeleton |
| Empty state | - |
| Error state | Validation |
| Responsive behaviour | Stacked |
| Accessibility | - |
| Permission | owner (write), admin (read) |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/UI_UX_SPECIFICATION.md](UI_UX_SPECIFICATION.md)
- [06_UX_UI_DESIGN/COMPONENT_LIBRARY.md](COMPONENT_LIBRARY.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
