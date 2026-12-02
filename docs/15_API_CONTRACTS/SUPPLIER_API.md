# Supplier API

| Field | Value |
|---|---|
| Document ID | ZOV-15-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/suppliers?status=`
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
{"data":[{"id":"sup_01J...","name":"Supplier Contoh A","status":"under_review","score":72}]}
```
#### `POST /api/v1/suppliers`
| Aspect | Value |
|---|---|
| Authorization | supplier.write |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"name":"Supplier Contoh A","country_code":"ID","website_url":"https://example.com","fulfillment_model":"supplier_direct"}
```
Response:
```json
{"data":{"id":"sup_01J...","status":"draft"}}
```
#### `PATCH /api/v1/suppliers/{supplier_id}`
| Aspect | Value |
|---|---|
| Authorization | supplier.write |
| Idempotency | Optional |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"status":"paused"}
```
Response:
```json
{"data":{"id":"sup_01J...","status":"paused"}}
```
#### `POST /api/v1/suppliers/{supplier_id}/qualifications`
| Aspect | Value |
|---|---|
| Authorization | supplier.write |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"checklist":{"identity":true,"sample_quality":true,"shipping_test":false,"return_terms":true},"evidence_ids":["evd_..."]}
```
Response:
```json
{"data":{"qualification_id":"sql_01J...","score":68,"missing":["shipping_test"],"status":"under_review"}}
```
#### `GET /api/v1/suppliers/{supplier_id}/qualifications`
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
{"data":[{"qualification_id":"sql_01J...","score":68,"status":"under_review"}]}
```
#### `GET /api/v1/suppliers/{supplier_id}/offers`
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
{"data":[{"id":"off_01J...","product_id":"prd_01J...","supplier_cost":{"amount_minor":5500000,"currency":"IDR"},"checked_at":"2026-12-02T01:00:00Z","stale":false}]}
```
#### `POST /api/v1/suppliers/{supplier_id}/offers`
| Aspect | Value |
|---|---|
| Authorization | supplier.write |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"product_id":"prd_01J...","supplier_cost_minor":5500000,"shipping_cost_minor":500000,"stock_quantity":40,"lead_time_days":2,"source_url":"https://example.com/p/1"}
```
Response:
```json
{"data":{"id":"off_01J...","status":"draft"}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md](../10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md)

## Related requirements

FR-011, FR-012, FR-013

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
