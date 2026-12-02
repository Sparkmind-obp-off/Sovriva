# API Overview

| Field | Value |
|---|---|
| Document ID | ZOV-15-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

> **None of these endpoints exist yet** except `GET /health` and `GET /api/v1/meta` (VERIFIED in src/entry.py).

Base: `https://<worker-host>/api/v1`. JSON UTF-8. Envelope: `{"data": ..., "meta": {"correlation_id": "...", "next_cursor": "..."}}`. Errors: API_ERROR_MODEL. Pagination: cursor (`?cursor=&limit=25`, max 100). Timestamps ISO-8601 UTC. Money `{"amount_minor": 12800000, "currency": "IDR"}`.

Route groups: `/storefront/*` (public/customer), ops resources (authenticated), `/webhooks/*` (signature-verified), `/admin/*` (owner/admin).

| Contract | Document |
|---|---|
| Products | PRODUCT_API.md |
| Categories | CATEGORY_API.md |
| Suppliers | SUPPLIER_API.md |
| Research | RESEARCH_API.md |
| Pricing | PRICING_API.md |
| Orders & storefront | ORDER_API.md |
| Agent runs | AGENT_RUN_API.md |
| Approvals | APPROVAL_API.md |
| Providers | PROVIDER_API.md |
| Admin, workspaces, audit, analytics | ADMIN_API.md |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [15_API_CONTRACTS/OPENAPI_STRATEGY.md](OPENAPI_STRATEGY.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
