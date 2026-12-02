# Provider API

| Field | Value |
|---|---|
| Document ID | ZOV-15-013 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/providers`
| Aspect | Value |
|---|---|
| Authorization | provider.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"provider_id":"tavily","capability":"web_search","enabled":false,"mode":"mock","reason":"disabled_by_default","daily_request_limit":0}]}
```
#### `GET /api/v1/providers/usage?day=`
| Aspect | Value |
|---|---|
| Authorization | provider.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"provider_id":"tavily","calls":0,"est_cost_minor":0,"pricing_status":"unknown"}]}
```
#### `POST /api/v1/providers/{provider_id}/activation-requests`
| Aspect | Value |
|---|---|
| Authorization | owner |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"mode":"live","daily_request_limit":50,"pricing_url":"https://...","pricing_checked_on":"2026-12-02","monthly_cap_minor":0}
```
Response:
```json
{"data":{"approval_id":"apr_01J..."}}
```
#### `POST /api/v1/providers/{provider_id}/kill`
| Aspect | Value |
|---|---|
| Authorization | provider.kill |
| Idempotency | Natural |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"reason":"unexpected cost"}
```
Response:
```json
{"data":{"provider_id":"tavily","enabled":false}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md](../14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md)

## Related requirements

FR-021, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
