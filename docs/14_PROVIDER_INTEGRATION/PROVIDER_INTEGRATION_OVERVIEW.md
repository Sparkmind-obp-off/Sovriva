# Provider Integration Overview

| Field | Value |
|---|---|
| Document ID | ZOV-14-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

All external providers sit behind ports (ProviderAdapter for research capabilities - existing; ModelPort, PaymentPort, NotificationPort, ShippingPort - proposed). Default: **disabled / mock**. Activation follows existing rollout gates in `docs/PROVIDER_POLICY.md` (Gate 0 mocks -> Gate 4 write-capable with action approvals).

| Category | Port | MVP status |
|---|---|---|
| Research search | ProviderAdapter(WEB_SEARCH) | MOCK ONLY (code exists) |
| Web extraction | ProviderAdapter(WEB_EXTRACTION) | MOCK ONLY |
| Browser automation | ProviderAdapter(BROWSER_AUTOMATION) | DISABLED |
| AI models | ModelPort | MOCK ONLY (template) |
| Payments | PaymentPort | DISABLED until Pilot approval |
| Shipping | ShippingPort | Manual (no API) |
| Marketplace | - | Manual (no API) |
| Notifications | NotificationPort | DISABLED |
| Image/video generation | - | DISABLED (documented only) |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md](PROVIDER_REGISTRY.md)
- [22_DECISION_RECORDS/ADR-012-provider-abstraction.md](../22_DECISION_RECORDS/ADR-012-provider-abstraction.md)

## Related requirements

FR-021, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
