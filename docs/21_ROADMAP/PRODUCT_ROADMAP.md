# Product Roadmap

| Field | Value |
|---|---|
| Document ID | ZOV-21-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Phase | Focus | Deliverable | Status | Depends on |
|---|---|---|---|---|
| P0 Discovery | Repo audit, market desk research, owner constraints | Documentation v1.0 (this) | Done (this phase) | - |
| P1 Definition | PRD, requirements, personas (hypothesis) | 05_PRODUCT_REQUIREMENTS | Done as draft; owner review pending | P0 |
| P2 Design | UX/UI specs, design system proposal | 06_UX_UI_DESIGN | Done as draft | P1 |
| P3 Architecture validation | Runtime spike (LangGraph, D1 saver, Clerk verifier, CPU) | Spike report + ADR updates | NOT STARTED - blocking | Owner approval of blueprint |
| P4 Foundation implementation | Router, auth, authz, D1 repos, audit, idempotency, migration 0002 | MVP-1 foundation | Not started | P3 |
| P5 MVP implementation | MVP-1 Ops core, then MVP-2 storefront read | MVP-1, MVP-2 | Not started | P4 |
| P6 Integration | Approved providers (one at a time), payment sandbox | Adapters behind flags | Not started | P5 + approvals |
| P7 Testing | Full test pyramid, E2E, accessibility, security | Quality gate evidence | Not started | P5/P6 |
| P8 Pilot | 1-2 categories, <= 20 SKUs, real orders | Pilot learnings | Not started | P7 + GO_LIVE_READINESS |
| P9 Production readiness | Legal, payment KYC, support, incident drills | Signed readiness | Not started | P8 partial |
| P10 Business launch | Public launch and acquisition | Launch | Not started | P9 |

Software deployment does not mean business readiness: Pilot requires supplier, legal, payment and support readiness (GO_LIVE_READINESS).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [21_ROADMAP/PHASE_DEPENDENCIES.md](PHASE_DEPENDENCIES.md)
- [21_ROADMAP/MVP_ROADMAP.md](MVP_ROADMAP.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
