# Pricing API

| Field | Value |
|---|---|
| Document ID | ZOV-15-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `POST /api/v1/pricing/margin-calculations`
| Aspect | Value |
|---|---|
| Authorization | pricing.calculate |
| Idempotency | No (pure) |
| Rate limit | default |
| Audit | No |

Request:
```json
{"selling_price_minor":10000000,"supplier_cost_minor":6000000,"shipping_cost_minor":500000,"platform_fee_minor":500000,"payment_fee_minor":200000,"other_cost_minor":0}
```
Response:
```json
{"data":{"total_cost_minor":7200000,"contribution_minor":2800000,"margin_bps":2800,"floor_bps":2000,"meets_floor":true,"stale_inputs":false}}
```
#### `POST /api/v1/pricing/price-changes`
| Aspect | Value |
|---|---|
| Authorization | pricing.change.request |
| Idempotency | Required |
| Rate limit | default |
| Audit | Yes |

Request:
```json
{"variant_id":"var_01J...","new_price_minor":11900000,"reason":"supplier cost increase"}
```
Response:
```json
{"data":{"approval_id":"apr_01J...","old_price_minor":10900000,"new_price_minor":11900000,"margin_bps_old":2410,"margin_bps_new":3050}}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md](../08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md)

## Related requirements

FR-014, FR-015

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
