# System Context

| Field | Value |
|---|---|
| Document ID | ZOV-07-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| External actor/system | Interaction | Direction | Trust level | Status |
|---|---|---|---|---|
| Customer browser | Storefront pages + API | in | Untrusted | Proposed |
| Operator browser | Ops console + API with Clerk token | in | Authenticated, authorized per request | Proposed |
| Clerk | Session token verification (JWT public key/JWKS) | out | Trusted identity provider | Selected; verifier not implemented |
| Research providers | Search/extract/browse | out | Untrusted content | Disabled (registry exists) |
| LLM providers | Summaries/drafts | out | Untrusted output | Not selected |
| Payment gateway | Create payment, webhook | both | Webhook verified by signature | Not selected (Pilot) |
| Suppliers | Order forwarding | manual | Business relationship | Manual in Pilot |
| Marketplaces | Listing/order ops | manual | - | Manual (no API integration in MVP) |
| Couriers | Tracking links | manual/link | - | Manual |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [07_SYSTEM_ARCHITECTURE/SYSTEM_BOUNDARIES.md](SYSTEM_BOUNDARIES.md)
- [16_SECURITY_GOVERNANCE/THREAT_MODEL.md](../16_SECURITY_GOVERNANCE/THREAT_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
