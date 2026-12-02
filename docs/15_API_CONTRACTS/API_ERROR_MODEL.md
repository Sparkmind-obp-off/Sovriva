# API Error Model

| Field | Value |
|---|---|
| Document ID | ZOV-15-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```json
{"error": {"code": "product.invalid_transition", "message": "Status produk tidak dapat diubah dari candidate ke published.",
  "details": {"from": "candidate", "to": "published"},
  "errors": [{"field": "status", "code": "invalid_transition"}],
  "correlation_id": "01JF3K..."}}
```
| HTTP | Code examples |
|---|---|
| 400 | request.malformed |
| 401 | auth.session_required, auth.session_invalid, webhook.signature_invalid |
| 403 | authz.forbidden |
| 404 | resource.not_found (also used across tenants) |
| 409 | product.invalid_transition, approval.already_decided, agent_run.not_resumable, resource.conflict |
| 413 | media.too_large |
| 422 | validation.failed, product.not_ready, idempotency.key_reuse, category.in_use |
| 429 | rate_limited |
| 500 | internal |
| 503 | quota.exceeded, provider.unavailable |
The existing 404 body `{"error": "not_found"}` in entry.py should migrate to this model (implementation phase).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/ERROR_HANDLING.md](../08_BACKEND_ARCHITECTURE/ERROR_HANDLING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
