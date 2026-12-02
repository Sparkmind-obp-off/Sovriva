# Role Permission Matrix

| Field | Value |
|---|---|
| Document ID | ZOV-16-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Permission | owner | admin | operator | analyst | customer |
|---|---|---|---|---|---|
| workspace.settings.write | Y | - | - | - | - |
| workspace.settings.read | Y | Y | - | - | - |
| members.manage (non-owner roles) | Y | Y | - | - | - |
| members.grant_owner | Y | - | - | - | - |
| category.write | Y | Y | Y | - | - |
| product.read | Y | Y | Y | Y | - |
| product.write | Y | Y | Y | - | - |
| product.publish.request | Y | Y | Y | - | - |
| product.publish.approve | Y | Y* | - | - | - |
| research.create | Y | Y | Y | - | - |
| research.read | Y | Y | Y | Y | - |
| supplier.write | Y | Y | Y | - | - |
| supplier.qualification.decide | Y | Y* | - | - | - |
| pricing.calculate | Y | Y | Y | Y | - |
| pricing.change.request | Y | Y | Y | - | - |
| pricing.change.approve | Y | - | - | - | - |
| approval.decide (non-financial) | Y | Y | - | - | - |
| approval.decide (financial: refund, payment, price) | Y | - | - | - | - |
| agent_run.read | Y | Y | Y | Y | - |
| agent_run.cancel | Y | Y | own runs | - | - |
| provider.read | Y | Y | - | - | - |
| provider.activation.approve | Y | - | - | - | - |
| provider.kill | Y | Y | - | - | - |
| order.read | Y | Y | Y | Y (aggregates only) | own orders |
| order.transition | Y | Y | Y | - | - |
| order.cancel_paid / refund | Y (approval) | request | request | - | request return |
| audit.read | Y | Y | - | - | - |
| analytics.read | Y | Y | - | Y | - |
| storefront.read | public | public | public | public | public |
| customer.profile.self | - | - | - | - | Y |

`Y*` = admin may decide only non-financial approvals and never approvals they requested. Roles match the existing `workspace_members.role` CHECK (owner, admin, operator, analyst, customer).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/AUTHORIZATION.md](../08_BACKEND_ARCHITECTURE/AUTHORIZATION.md)
- [10_DATA_ARCHITECTURE/DATA_ACCESS_CONTROL.md](../10_DATA_ARCHITECTURE/DATA_ACCESS_CONTROL.md)

## Related requirements

FR-003, FR-004

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
