# Error Handling

| Field | Value |
|---|---|
| Document ID | ZOV-08-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Domain raises typed exceptions (ValidationError, NotFound, Forbidden, Conflict, InvalidTransition, BudgetExceeded, ProviderUnavailable, StaleData).
- HTTP layer maps them to the API error model (15_API_CONTRACTS/API_ERROR_MODEL.md).
- Unknown exceptions -> 500 with correlation_id; stack traces only in logs (redacted).
- Never leak existence of other tenants' resources (404 instead of 403 across workspaces).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [15_API_CONTRACTS/API_ERROR_MODEL.md](../15_API_CONTRACTS/API_ERROR_MODEL.md)
- [05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
