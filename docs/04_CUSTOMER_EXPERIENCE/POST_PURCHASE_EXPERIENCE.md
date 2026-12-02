# Post-Purchase Experience

| Field | Value |
|---|---|
| Document ID | ZOV-04-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Moment | Message/feature | Channel | Trigger |
|---|---|---|---|
| Order paid | Confirmation + expected ship date | Email / WhatsApp (if configured) | payment webhook paid |
| Shipped | Courier + tracking link | Email / WhatsApp | tracking number entered |
| Delay | Apology + new ETA + action | Email / WhatsApp | WF-08 late flag |
| Delivered + 2 days | Usage tips, how to request return | Email | delivered status |
| Return window closing | None (avoid spam) | - | - |
| Delivered + 14 days | Review request (later) | Email | delivered, no complaint |

All outbound messages are template-based; notification providers are disabled until approved (14_PROVIDER_INTEGRATION/NOTIFICATION_INTEGRATION.md).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [14_PROVIDER_INTEGRATION/NOTIFICATION_INTEGRATION.md](../14_PROVIDER_INTEGRATION/NOTIFICATION_INTEGRATION.md)

## Related requirements

FR-034, FR-037

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
