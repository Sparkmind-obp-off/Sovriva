# Backend Overview

| Field | Value |
|---|---|
| Document ID | ZOV-08-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Single Python Worker (`src/entry.py`) with modules under `src/zovrena/`. Requests flow: router -> middleware chain -> handler -> application service -> domain + repositories -> response mapper. All handlers async.

```mermaid
sequenceDiagram
  participant C as Client
  participant R as Router
  participant M as Middleware
  participant S as Service
  participant D as Domain
  participant DB as D1
  C->>R: POST /api/v1/products (Bearer, Idempotency-Key)
  R->>M: correlation id, auth, authz(product.write)
  M->>M: idempotency lookup
  M->>S: create_product(cmd, principal)
  S->>D: validate + state machine
  S->>DB: batch([INSERT product, INSERT audit_event, INSERT idempotency])
  S-->>C: 201 {data}
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md](MODULE_STRUCTURE.md)
- [08_BACKEND_ARCHITECTURE/APPLICATION_LAYERS.md](APPLICATION_LAYERS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
