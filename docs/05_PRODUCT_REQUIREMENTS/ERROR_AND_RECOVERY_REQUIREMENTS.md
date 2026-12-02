# Error and Recovery Requirements

| Field | Value |
|---|---|
| Document ID | ZOV-05-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Error class | User-facing behaviour | System behaviour | Recovery |
|---|---|---|---|---|
| ER-01 | Authentication failure | Redirect to sign-in; keep unsaved form locally | 401 with code; audit denial (rate-limited) | Re-auth |
| ER-02 | Authorization failure | 'Anda tidak memiliki akses' message | 403; audit | Request access from owner |
| ER-03 | Validation error | Field-level messages in Bahasa Indonesia | 422 with field errors | Correct input |
| ER-04 | Conflict/state transition | Explain current state, offer refresh | 409 | Refresh and retry |
| ER-05 | Provider failure/timeout | Run shows 'sumber data tidak tersedia' | Bounded retries; fallback to mock or halt | Retry later / manual evidence |
| ER-06 | Budget exhausted | Run halted with budget reason | No further calls | Owner raises budget (approval) |
| ER-07 | Quota exceeded (Cloudflare Free) | Maintenance notice | Fail closed for writes | Wait for reset / owner decision on paid plan |
| ER-08 | Unexpected server error | Generic message + correlation id | 500; structured log | Incident process if repeated |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/ERROR_HANDLING.md](../08_BACKEND_ARCHITECTURE/ERROR_HANDLING.md)
- [15_API_CONTRACTS/API_ERROR_MODEL.md](../15_API_CONTRACTS/API_ERROR_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
