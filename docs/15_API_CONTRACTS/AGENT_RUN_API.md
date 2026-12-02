# Agent Run API

| Field | Value |
|---|---|
| Document ID | ZOV-15-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/agent-runs?workflow_id=&status=`
| Aspect | Value |
|---|---|
| Authorization | agent_run.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"id":"run_01J...","workflow_id":"WF-01","status":"waiting_approval","started_by":"user_...","usage":{"provider_calls":0,"llm_tokens":0,"est_cost_minor":0}}]}
```
#### `GET /api/v1/agent-runs/{run_id}`
| Aspect | Value |
|---|---|
| Authorization | agent_run.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"id":"run_01J...","thread_id":"run_01J...","nodes":[{"name":"validate_input","status":"done","ms":3}],"pending_interrupt":{"approval_id":"apr_01J..."},"state_redacted":{}}}
```
#### `POST /api/v1/agent-runs/{run_id}/advance`
| Aspect | Value |
|---|---|
| Authorization | agent_run.read (starter) / system |
| Idempotency | Natural (checkpoint-based) |
| Rate limit | 1 concurrent per run |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"status":"running","next_node":"collect_evidence"}}
```
#### `POST /api/v1/agent-runs/{run_id}/cancel`
| Aspect | Value |
|---|---|
| Authorization | agent_run.cancel |
| Idempotency | Natural |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"reason":"wrong keyword"}
```
Response:
```json
{"data":{"status":"cancelled"}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/AGENT_LIFECYCLE.md](../11_AGENTIC_AI/AGENT_LIFECYCLE.md)

## Related requirements

FR-018, FR-019

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
