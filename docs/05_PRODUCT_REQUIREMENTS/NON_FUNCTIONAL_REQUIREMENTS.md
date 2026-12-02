# Non-Functional Requirements

| Field | Value |
|---|---|
| Document ID | ZOV-05-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Category | Requirement | Priority | Verification |
|---|---|---|---|---|
| NFR-001 | Security | All operations endpoints require verified authentication; fail closed on any verification error. | Must | Auth boundary tests (existing test_auth_boundary.py) |
| NFR-002 | Security | Tenant isolation: every workspace-scoped query filters by workspace_id derived from verified membership; composite FKs prevent cross-workspace references. | Must | Existing schema test + API tests |
| NFR-003 | Security | No secret in repository, logs, prompts or browser output. | Must | Secret scan before commit; log redaction tests |
| NFR-004 | Performance | Storefront API p95 < 500 ms (edge, cached reads); ops API p95 < 1 s excluding agent runs. | Should | Load test on staging (k6/autocannon from dev machine) |
| NFR-005 | Performance | Each Worker invocation stays within Free plan 10 ms CPU for non-agent routes; agent work is chunked. | Must (Rp0) | wrangler tail CPU metrics; profiling |
| NFR-006 | Cost | Stay within Cloudflare Free limits: 100k requests/day, D1 5M reads/100k writes per day, R2 10 GB. | Must (Rp0) | Daily usage review; COST_AND_QUOTA_GOVERNANCE |
| NFR-007 | Reliability | Mutating commands accept Idempotency-Key; retries never duplicate orders, approvals or audit events. | Must | Idempotency tests |
| NFR-008 | Reliability | Agent runs are resumable from checkpoints after interruption; side effects only after approval nodes. | Must | Graph resume tests |
| NFR-009 | Auditability | 100% of state changes and denials produce an audit event with correlation_id. | Must | API test asserting audit rows |
| NFR-010 | Accessibility | WCAG 2.2 AA for storefront and ops UI. | Must | axe-core automated + manual keyboard test |
| NFR-011 | Usability | Storefront mobile-first; core purchase flow completable on a 360 px wide screen. | Must | Responsive E2E test |
| NFR-012 | Localization | Customer UI in Bahasa Indonesia; currency IDR formatted 'Rp128.000'; timezone Asia/Jakarta. | Must | Snapshot tests |
| NFR-013 | Privacy | Personal data minimization, encryption of phone/address at application level, deletion workflow (UU PDP). | Must | Privacy review + tests |
| NFR-014 | Observability | Structured JSON logs with correlation_id; Workers observability enabled (existing wrangler.jsonc). | Should | Log inspection |
| NFR-015 | Maintainability | Domain code free of provider SDK imports; ports/adapters enforced. | Must | Import-lint test |
| NFR-016 | Portability | Graph definitions and domain logic run on CPython for tests and in Python Workers (async entry points only). | Must | Dual test run (CPython + pywrangler dev) |
| NFR-017 | Data integrity | Money stored as integer minor units; no floats in money paths. | Must | Schema + unit tests |
| NFR-018 | Compatibility | Every Python dependency verified as pure-Python or PyEmscripten/Pyodide-available before adoption. | Must | Compatibility spike record |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |
| SRC-002 | [Cloudflare Docs - Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/ARCHITECTURE_PRINCIPLES.md](../07_SYSTEM_ARCHITECTURE/ARCHITECTURE_PRINCIPLES.md)
- [18_TESTING_QUALITY/TEST_STRATEGY.md](../18_TESTING_QUALITY/TEST_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
