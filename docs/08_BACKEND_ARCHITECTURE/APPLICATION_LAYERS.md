# Application Layers

| Field | Value |
|---|---|
| Document ID | ZOV-08-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Layer | Allowed dependencies | Forbidden |
|---|---|---|
| HTTP (handlers) | services, schemas | SQL, provider SDKs |
| Service | domain, repositories, approvals, audit, graphs | HTTP objects |
| Domain | standard library only | I/O of any kind |
| Repository | D1 binding | business decisions |
| Agents/graphs | services (read), domain, provider ports | direct SQL writes to transactional tables (must use services) |
| Providers | fetch / SDKs (if compatible) | domain imports |

Enforced by an import-lint test (NFR-015).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md](MODULE_STRUCTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
