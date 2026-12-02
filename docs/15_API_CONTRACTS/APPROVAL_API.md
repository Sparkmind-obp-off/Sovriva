# Approval API

| Field | Value |
|---|---|
| Document ID | ZOV-15-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/approvals?status=pending&type=`
| Aspect | Value |
|---|---|
| Authorization | approval read (owner/admin) |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"id":"apr_01J...","resource_type":"research_recommendation","resource_id":"rsr_01J...","requested_by":"user_...","age_hours":5,"overdue":false}]}
```
#### `GET /api/v1/approvals/{approval_id}`
| Aspect | Value |
|---|---|
| Authorization | owner/admin |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"id":"apr_01J...","diff":{},"evidence_summary":{},"risk":"medium"}}
```
#### `POST /api/v1/approvals/{approval_id}/decision`
| Aspect | Value |
|---|---|
| Authorization | approval.decide (financial types owner-only) |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"decision":"approved","note":"Margin dan supplier memenuhi syarat"}
```
Response:
```json
{"data":{"id":"apr_01J...","status":"approved","resumed_run_id":"run_01J..."}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md](../12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md)

## Related requirements

FR-015, FR-016, FR-020, FR-037

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
