# System Components

| Field | Value |
|---|---|
| Document ID | ZOV-07-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Component diagram (inside zovrena-api)
```mermaid
flowchart TB
  entry[entry.py WorkerEntrypoint / router] --> mw[Middleware: correlation id, auth, authz, idempotency, error mapping]
  mw --> sf[Storefront handlers]
  mw --> opsh[Ops handlers]
  mw --> wh[Webhook handlers]
  sf & opsh & wh --> svc[Application services per module]
  svc --> dom[Domain: state machines, margin, scoring, policies]
  svc --> repo[Repositories - D1 binding]
  svc --> media[Media store - R2 binding]
  svc --> graphs[LangGraph graphs WF-01..WF-05]
  graphs --> nodes[Nodes: deterministic + LLM-assisted]
  nodes --> ports[Provider ports]
  ports --> mock[Mock adapters - default]
  ports -.approved only.-> live[Live adapters]
  graphs --> ckpt[WorkerCloudflareD1Saver]
  svc --> audit[Audit writer]
```

## Components
| Component | Responsibility | Status |
|---|---|---|
| Router (entry.py) | Route by method+path; existing handles /health and /api/v1/meta | VERIFIED (minimal) |
| Auth middleware | Extract token (Bearer/__session), verify via ClerkTokenVerifier, fail closed | PARTIAL: boundary exists, concrete verifier missing |
| Authorization | Membership + permission matrix | NOT IMPLEMENTED |
| Domain modules | Margin (existing), research mock (existing), state machines | PARTIAL |
| Repositories | D1 SQL with prepared statements | NOT IMPLEMENTED |
| LangGraph graphs | WF-01..WF-05 | NOT IMPLEMENTED (pending spike) |
| Provider registry | Default-deny policies | VERIFIED (code + tests) |
| Audit writer | Insert audit_events in same batch as change | Schema exists; writer not implemented |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md](../08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md)
- [00_FOUNDATION/REPOSITORY_AUDIT.md](../00_FOUNDATION/REPOSITORY_AUDIT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
