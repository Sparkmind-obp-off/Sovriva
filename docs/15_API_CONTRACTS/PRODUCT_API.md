# Product API

| Field | Value |
|---|---|
| Document ID | ZOV-15-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/products?status=&category_id=&stale=&cursor=`
| Aspect | Value |
|---|---|
| Authorization | product.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"id":"prd_01J...","title":"Botol Stainless 750 ml","slug":"botol-stainless-750","status":"review","category_id":"cat_01J...","updated_at":"2026-12-02T08:00:00Z"}],"meta":{"next_cursor":null}}
```
#### `POST /api/v1/products`
| Aspect | Value |
|---|---|
| Authorization | product.write |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"title":"Botol Stainless 750 ml","category_id":"cat_01J...","description":""}
```
Response:
```json
{"data":{"id":"prd_01J...","status":"candidate"}}
```
#### `PATCH /api/v1/products/{product_id}`
| Aspect | Value |
|---|---|
| Authorization | product.write (status changes per state machine) |
| Idempotency | Optional (If-Match updated_at) |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"title":"...","status":"paused","reason_code":"supplier_issue"}
```
Response:
```json
{"data":{"id":"prd_01J...","status":"paused"}}
```
#### `POST /api/v1/products/{product_id}/media`
| Aspect | Value |
|---|---|
| Authorization | product.write |
| Idempotency | Required |
| Rate limit | 10/min |
| Audit | Yes |

Request:
```json
multipart/form-data: file, alt_text, position
```
Response:
```json
{"data":{"media_id":"med_01J...","r2_key":"ws/.../med_01J....webp"}}
```
#### `POST /api/v1/products/{product_id}/publish-requests`
| Aspect | Value |
|---|---|
| Authorization | product.publish.request |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"note":"Siap dijual"}
```
Response:
```json
{"data":{"approval_id":"apr_01J...","checks":[{"name":"supplier_approved","ok":true}]}}
```
#### `POST /api/v1/products/{product_id}/content-drafts`
| Aspect | Value |
|---|---|
| Authorization | product.write |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"tone":"default"}
```
Response:
```json
{"data":{"run_id":"run_01J...","status":"running"}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md)

## Related requirements

FR-006, FR-007, FR-017, FR-039

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
