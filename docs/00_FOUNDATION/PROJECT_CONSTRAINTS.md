# Project Constraints

| Field | Value |
|---|---|
| Document ID | ZOV-00-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Constraint | Source | Type |
|---|---|---|---|
| PC-01 | Brand ZOVRENA, parent VORLANT, not renamed | Owner | Locked |
| PC-02 | Indonesia primary market | Owner | Locked |
| PC-03 | Rp0-first; paid resources need explicit approval | Owner | Locked |
| PC-04 | No VPS | README | Locked |
| PC-05 | No GitHub Actions / CI/CD; manual deployment | README | Locked |
| PC-06 | Python-first Cloudflare Workers | Owner | Locked |
| PC-07 | LangGraph single orchestrator; LangChain supporting | Owner | Locked |
| PC-08 | Human approval for sensitive actions | Owner | Locked |
| PC-09 | Documentation-first; no implementation/deployment in this phase | Brief | Phase |
| PC-10 | Workers Free: 10 ms CPU, 100k req/day; D1 Free daily limits | SRC-004, SRC-005 | Platform |
| PC-11 | Push to GitHub main required; deployment later via owner's Cloudflare (BYOK) | Owner conversation 2026-12-02 | Process |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md](ASSUMPTIONS_AND_OPEN_QUESTIONS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
