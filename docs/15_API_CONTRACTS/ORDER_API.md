# Order and Storefront API

| Field | Value |
|---|---|
| Document ID | ZOV-15-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `GET /api/v1/storefront/products?category=&sort=&cursor=`
| Aspect | Value |
|---|---|
| Authorization | public |
| Idempotency | No |
| Rate limit | cached |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"slug":"botol-stainless-750","title":"Botol Stainless 750 ml","price":{"amount_minor":12800000,"currency":"IDR"},"image":"/media/...","availability":"in_stock"}]}
```
#### `GET /api/v1/storefront/products/{slug}`
| Aspect | Value |
|---|---|
| Authorization | public |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"title":"...","variants":[{"id":"var_01J...","options":{"warna":"Hitam"},"price":{"amount_minor":12800000},"availability":"in_stock","checked_at":"2026-12-02T01:00:00Z"}],"media":[],"return_policy_summary":"7 hari untuk barang cacat"}}
```
#### `GET /api/v1/storefront/search?q=`
| Aspect | Value |
|---|---|
| Authorization | public |
| Idempotency | No |
| Rate limit | 30/min/IP |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[],"meta":{"suggested_categories":["rumah-dapur"]}}
```
#### `PUT /api/v1/storefront/cart/items/{variant_id}`
| Aspect | Value |
|---|---|
| Authorization | public (cart cookie) + CSRF |
| Idempotency | Natural (PUT) |
| Rate limit | 60/min/IP |
| Audit | No |

Request:
```json
{"quantity":2}
```
Response:
```json
{"data":{"items":[{"variant_id":"var_01J...","quantity":2,"unit_price_minor":12800000,"price_changed":false}],"subtotal_minor":25600000}}
```
#### `POST /api/v1/storefront/checkout`
| Aspect | Value |
|---|---|
| Authorization | public + CSRF |
| Idempotency | Required |
| Rate limit | 10/min/IP |
| Audit | Yes |

Request:
```json
{"contact":{"name":"Rina","phone":"+6281234567890","email":"rina@example.com"},"address":{"line1":"Jl. Contoh 1","district":"...","city":"Bandung","province":"Jawa Barat","postal_code":"40111"},"shipping_option":"regular","marketing_consent":false}
```
Response:
```json
{"data":{"order_id":"ord_01J...","order_number":"ZOV-2026-000123","status":"pending_payment","total_minor":27100000,"order_token":"<signed>","payment_mode":"mock"}}
```
#### `GET /api/v1/storefront/orders/{order_id}/payment`
| Aspect | Value |
|---|---|
| Authorization | order token or owning customer |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"status":"pending","provider":null,"expires_at":null}}
```
#### `POST /api/v1/webhooks/payments/{provider_id}`
| Aspect | Value |
|---|---|
| Authorization | provider signature |
| Idempotency | By provider event id |
| Rate limit | default |
| Audit | Yes |

Request:
```json
(provider-specific payload)
```
Response:
```json
{"ok":true}
```
#### `GET /api/v1/storefront/orders/{order_id}/tracking`
| Aspect | Value |
|---|---|
| Authorization | order token or owning customer |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"timeline":[{"status":"paid","at":"..."}],"courier":"JNE","tracking_number":"..."}}
```
#### `GET /api/v1/storefront/me/orders`
| Aspect | Value |
|---|---|
| Authorization | customer |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"order_number":"ZOV-2026-000123","total_minor":27100000,"status":"delivered"}]}
```
#### `POST /api/v1/storefront/support-tickets`
| Aspect | Value |
|---|---|
| Authorization | public + CSRF |
| Idempotency | Required |
| Rate limit | 5/min/IP |
| Audit | Yes |

Request:
```json
{"order_number":"ZOV-2026-000123","subject":"Barang belum sampai","message":"...","contact":"rina@example.com"}
```
Response:
```json
{"data":{"ticket_ref":"TKT-000045","expected_response":"1 hari kerja"}}
```
#### `POST /api/v1/storefront/return-requests`
| Aspect | Value |
|---|---|
| Authorization | order token or customer |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"order_id":"ord_01J...","reason_code":"defective","note":"..."}
```
Response:
```json
{"data":{"return_ref":"RTN-000012","status":"pending_review","outside_window":false}}
```
#### `GET /api/v1/orders?status=`
| Aspect | Value |
|---|---|
| Authorization | order.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"id":"ord_01J...","status":"paid","total_minor":27100000}]}
```
#### `POST /api/v1/orders/{order_id}/transitions`
| Aspect | Value |
|---|---|
| Authorization | order.transition |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"to":"processing","reason":"forwarded to supplier"}
```
Response:
```json
{"data":{"id":"ord_01J...","status":"processing"}}
```
#### `PATCH /api/v1/fulfillments/{fulfillment_id}`
| Aspect | Value |
|---|---|
| Authorization | order.transition |
| Idempotency | Optional |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"courier":"JNE","tracking_number":"JNE123","status":"shipped"}
```
Response:
```json
{"data":{"id":"ful_01J...","status":"shipped"}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md](../04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md)
- [14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md](../14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md)

## Related requirements

FR-025, FR-026, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
