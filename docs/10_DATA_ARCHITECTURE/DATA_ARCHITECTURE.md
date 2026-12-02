# Data Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-10-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Data classes
| Class | Examples | Store | Retention |
|---|---|---|---|
| Transactional | workspaces, products, suppliers, offers, orders | D1 zovrena-core | Business lifetime (orders >= legal minimum, to be confirmed) |
| Personal data | customers, addresses, tickets | D1 (encrypted fields) | Minimal; deletion on request subject to legal retention |
| Research | product_research, research_evidence | D1 zovrena-core | 24 months (proposal) |
| Agent execution state | LangGraph checkpoints | D1 zovrena-agent-state | 30 days after run completion (proposal) |
| Audit | audit_events | D1 zovrena-core | >= 5 years (proposal; legal review) |
| Objects | product media, evidence snapshots | R2 | While referenced + 30 days |
| Analytics | analytics_events | D1 (aggregated daily) | Raw 90 days, aggregates indefinitely |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/DATA_RETENTION.md](DATA_RETENTION.md)
- [10_DATA_ARCHITECTURE/ENTITY_RELATIONSHIP_MODEL.md](ENTITY_RELATIONSHIP_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
