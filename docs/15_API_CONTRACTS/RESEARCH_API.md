# Research API

| Field | Value |
|---|---|
| Document ID | ZOV-15-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

#### `POST /api/v1/research/requests`
| Aspect | Value |
|---|---|
| Authorization | research.create |
| Idempotency | Required |
| Rate limit | 5/min |
| Audit | Yes |

Request:
```json
{"keyword":"botol stainless","category_id":"cat_01J...","price_min_minor":5000000,"price_max_minor":15000000,"constraints":["non-fragile"],"budget":{"max_provider_calls":20}}
```
Response:
```json
{"data":{"research_id":"rsr_01J...","run_id":"run_01J...","status":"queued"}}
```
#### `GET /api/v1/research/requests`
| Aspect | Value |
|---|---|
| Authorization | research.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"research_id":"rsr_01J...","status":"waiting_approval","score":74}]}
```
#### `GET /api/v1/research/{research_id}`
| Aspect | Value |
|---|---|
| Authorization | research.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":{"research_id":"rsr_01J...","score":74,"breakdown":{"demand":20,"margin":18,"competition":10,"shipping":8,"returns":8,"compliance":10},"recommendation":"approve","narrative":"...","margin":{"contribution_minor":3630000,"margin_bps":3630,"stale_inputs":false}}}
```
#### `GET /api/v1/research/{research_id}/evidence`
| Aspect | Value |
|---|---|
| Authorization | research.read |
| Idempotency | No |
| Rate limit | default |
| Audit | No |

Request:
```json
{}
```
Response:
```json
{"data":[{"id":"evd_01J...","provider_id":"mock","source_url":"https://example.com/listing/1","retrieved_at":"2026-12-02T02:00:00Z","evidence_type":"price_point","confidence":"medium","accepted":true}]}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/GRAPH_DESIGN.md](../12_LANGGRAPH/GRAPH_DESIGN.md)

## Related requirements

FR-008, FR-009, FR-010

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
