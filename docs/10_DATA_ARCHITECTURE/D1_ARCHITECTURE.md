# D1 Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-10-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Database | Binding | Content | Free-plan budget |
|---|---|---|---|
| zovrena-core | DB | Transactional, research, audit, idempotency | 500 MB max/DB (SRC-005) |
| zovrena-agent-state | AGENT_DB | LangGraph checkpoints (WorkerCloudflareD1Saver tables) | 500 MB max/DB |
| *-staging variants | same bindings in env.staging | Synthetic data | Counts toward 10 DBs/account |

Query rules: always filter by workspace_id first; index (workspace_id, status[, created_at]); cursor pagination by (created_at, id); avoid SELECT *; LIMIT always set. Daily limits enforced since 2026-09-01: queries fail after 5M rows read / 100k rows written per day on Free (SRC-005, partially verified).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/D1_DEPLOYMENT.md](../17_INFRASTRUCTURE_DEPLOYMENT/D1_DEPLOYMENT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
