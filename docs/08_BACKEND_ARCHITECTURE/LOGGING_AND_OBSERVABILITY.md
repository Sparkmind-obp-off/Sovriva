# Logging and Observability

| Field | Value |
|---|---|
| Document ID | ZOV-08-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Workers observability enabled in wrangler.jsonc (VERIFIED).
- JSON log line per request: ts, level, correlation_id, route, status, duration_ms, workspace_id (hashed), actor (hashed), error_code.
- Never log tokens, secrets, full addresses, phone numbers, provider raw content > 512 chars.
- Log data per request limit 256 KB (SRC-004).
- Agent runs: per node start/end, duration, provider calls, tokens, cost estimate -> agent_runs.usage_json.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [11_AGENTIC_AI/AGENT_OBSERVABILITY.md](../11_AGENTIC_AI/AGENT_OBSERVABILITY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
