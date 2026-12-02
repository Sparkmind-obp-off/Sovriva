# Analytics Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-19-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Data Governance Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Events captured server-side (preferred) and minimal client events (page view, add-to-cart) sent to `/api/v1/storefront/events` -> analytics_events (D1) -> daily aggregation (cron WF or lazy) -> analytics tables -> dashboards (SCR-O04, SCR-O20). No third-party trackers in MVP (privacy, Rp0). Cloudflare Web Analytics (free, cookieless) may be used for traffic - availability to verify.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [19_ANALYTICS_METRICS/EVENT_TAXONOMY.md](EVENT_TAXONOMY.md)

## Related requirements

FR-023, FR-024

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
