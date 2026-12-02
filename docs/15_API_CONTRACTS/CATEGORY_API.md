# Category API

| Field | Value |
|---|---|
| Document ID | ZOV-15-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/categories`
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
{"data":[{"id":"cat_01J...","name":"Rumah & Dapur","slug":"rumah-dapur","parent_id":null,"status":"active"}]}
```
#### `POST /api/v1/categories`
| Aspect | Value |
|---|---|
| Authorization | category.write |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"name":"Rumah & Dapur","slug":"rumah-dapur","parent_id":null}
```
Response:
```json
{"data":{"id":"cat_01J..."}}
```
#### `PATCH /api/v1/categories/{category_id}`
| Aspect | Value |
|---|---|
| Authorization | category.write |
| Idempotency | Optional |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"status":"inactive"}
```
Response:
```json
{"data":{"id":"cat_01J...","status":"inactive"}}
```
#### `GET /api/v1/storefront/categories`
| Aspect | Value |
|---|---|
| Authorization | public |
| Idempotency | No |
| Rate limit | cached 60s |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"name":"Rumah & Dapur","slug":"rumah-dapur","product_count":12}]}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md)

## Related requirements

FR-005, FR-028

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
