# Test Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-18-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Pyramid
| Level | Scope | Tooling | Where it runs |
|---|---|---|---|
| Unit | Domain (margin, scoring, state machines, policies) | pytest/unittest | CPython |
| Schema | Migrations constraints | sqlite3 (existing tests/test_schema.py) | CPython |
| Integration | Repositories + D1 local, R2 local | pywrangler dev / Miniflare | Local Worker |
| API/contract | Handlers vs OpenAPI | HTTP client against local Worker | Local Worker |
| Agent workflow | LangGraph graphs with mock providers | pytest + MemorySaver; Worker smoke with D1 saver | Both |
| Security | Auth, authz matrix, injection, webhook | pytest + manual | Both |
| UI/E2E | Critical flows | Playwright + axe-core | Local/staging |
| Performance | Latency/CPU | Load tool from dev machine + CF metrics | Staging |

## Existing tests (VERIFIED passing: 15 tests, CPython 3.12, 2026-12-02)
test_auth_boundary.py (5), test_domain.py (5), test_schema.py (5).

## Coverage expectations
Domain modules >= 90% line coverage; every FR has >= 1 automated test case (TC-xxx); every AC asserted by behaviour, not file existence. No CI: tests run locally before every commit and before every deploy (owner checklist).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [18_TESTING_QUALITY/RELEASE_QUALITY_GATE.md](RELEASE_QUALITY_GATE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
