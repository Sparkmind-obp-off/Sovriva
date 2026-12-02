# Admin, Workspace, Audit and Analytics API

| Field | Value |
|---|---|
| Document ID | ZOV-15-014 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/me`
| Aspect | Value |
|---|---|
| Authorization | authenticated |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"user_id":"user_...","memberships":[{"workspace_id":"ws_01J...","role":"owner"}]}}
```
#### `POST /api/v1/workspaces`
| Aspect | Value |
|---|---|
| Authorization | authenticated without workspace |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"name":"ZOVRENA","slug":"zovrena","timezone":"Asia/Jakarta","currency":"IDR"}
```
Response:
```json
{"data":{"id":"ws_01J...","role":"owner"}}
```
#### `PATCH /api/v1/workspaces/{workspace_id}/settings`
| Aspect | Value |
|---|---|
| Authorization | workspace.settings.write |
| Idempotency | Optional |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"margin_floor_bps":2000,"freshness_hours":72,"approval_sla_hours":48}
```
Response:
```json
{"data":{"margin_floor_bps":2000}}
```
#### `GET /api/v1/admin/members`
| Aspect | Value |
|---|---|
| Authorization | members.manage |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"user_id":"user_...","role":"operator","status":"active"}]}
```
#### `POST /api/v1/admin/members`
| Aspect | Value |
|---|---|
| Authorization | members.manage |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"email":"operator@example.com","role":"operator"}
```
Response:
```json
{"data":{"status":"invited"}}
```
#### `PATCH /api/v1/admin/members/{user_id}`
| Aspect | Value |
|---|---|
| Authorization | members.manage (owner role: owner only) |
| Idempotency | Optional |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"role":"admin"}
```
Response:
```json
{"data":{"role":"admin"}}
```
#### `GET /api/v1/admin/audit-events?actor=&action=&correlation_id=&from=&to=`
| Aspect | Value |
|---|---|
| Authorization | audit.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"id":"aud_01J...","actor_id":"user_...","action":"product.status_changed","resource_type":"product","resource_id":"prd_01J...","correlation_id":"01JF...","created_at":"..."}]}
```
#### `GET /api/v1/analytics/summary?from=&to=`
| Aspect | Value |
|---|---|
| Authorization | analytics.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"pfo_week":0,"pfo_provisional":0,"contribution_margin_bps":null,"refund_rate_bps":null,"pending_approvals":2,"stale_offers":1}}
```
#### `GET /api/v1/analytics/funnel?from=&to=`
| Aspect | Value |
|---|---|
| Authorization | analytics.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"visits":0,"pdp_views":0,"add_to_cart":0,"checkout_started":0,"paid":0,"delivered":0}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [19_ANALYTICS_METRICS/DASHBOARD_REQUIREMENTS.md](../19_ANALYTICS_METRICS/DASHBOARD_REQUIREMENTS.md)

## Related requirements

FR-001, FR-002, FR-003, FR-022, FR-023, FR-024, FR-027

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
