# Background Processing

| Field | Value |
|---|---|
| Document ID | ZOV-08-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Need | Option | Free-plan fit | Decision |
|---|---|---|---|
| Agent workflow steps | Step-per-request with checkpoint; client polling triggers next step | Fits (each request small) | Proposed default |
| Agent workflow steps (alt) | Cloudflare Workflows / Queues | Availability/limits on Free NOT VERIFIED | Evaluate in spike |
| Offer freshness (WF-06) | Cron Trigger (Free: 5 per account, SRC-004) | Fits | Daily cron (BYOK deploy supports triggers) |
| Post-response work | ctx.waitUntil (<= 30 s after response) | Fits for audit/metrics | Use for non-critical logging only |

Note: hosted (platform) deploy does not support cron triggers; this project targets the owner's Cloudflare account (BYOK), where cron triggers are available. If the deployment target changes, WF-06 runs lazily on requests (last_run timestamp in D1).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [11_AGENTIC_AI/AGENT_LIFECYCLE.md](../11_AGENTIC_AI/AGENT_LIFECYCLE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
