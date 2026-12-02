# Repository Audit

| Field | Value |
|---|---|
| Document ID | ZOV-00-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Inspection date 2026-12-02, local clone of `Sparkmind-obp-off/zovrena` branch `main`.

| Item | Finding | Classification |
|---|---|---|
| Latest commit | 6db89b6 'Link ZOVRENA brand decision from README' (2026-12-02 21:30 +0700); 70 commits on main | VERIFIED |
| Branches | main only (local + origin/main) | VERIFIED |
| README.md | Brand decision, business direction, architecture baseline, constraints; links to 7 docs | VERIFIED |
| docs/ARCHITECTURE.md | Layers, runtime decision, LangGraph/LangChain split, 7 bounded agents, first vertical slice | VERIFIED - preserved, extended by 07/11 |
| docs/BRAND_IDENTITY.md | ZOVRENA locked; SOVRIVA retired; owner-reported naming checks | VERIFIED - preserved |
| docs/CLERK_INTEGRATION.md | Clerk selected; verification requirements; no verifier yet | VERIFIED - preserved |
| docs/PROVIDER_POLICY.md | Tavily/SerpApi/Firecrawl/TinyFish OFF; adapter contract; rollout gates 0-4 | VERIFIED - preserved |
| docs/ROADMAP.md | Phases 0-6 with checkboxes; implementation snapshot | VERIFIED - preserved, mapped in 21_ROADMAP/MVP_ROADMAP.md |
| docs/RUNTIME_COMPATIBILITY.md | Python Workers + LangGraph evidence; async-only; spike steps | VERIFIED - preserved, extended |
| docs/SECURITY_AND_APPROVALS.md | Roles, approval-required actions, audit fields, secrets | VERIFIED - preserved |
| src/entry.py | WorkerEntrypoint: GET /health, GET /api/v1/meta, else 404 JSON | VERIFIED (code read); NOT VERIFIED running in Workers (pywrangler not executed) |
| src/zovrena/commerce/margin.py | Deterministic Decimal margin; rejects negative and zero price | VERIFIED (tests pass) |
| src/zovrena/agents/product_research.py | Deterministic mock research; draft-only; needs_evidence status | VERIFIED (tests pass) |
| src/zovrena/providers/contracts.py, registry.py | Capability/ProviderMode enums, ProviderPolicy validation, default-deny registry (4 providers off) | VERIFIED (tests pass) |
| src/zovrena/security/auth.py | Fail-closed token extraction (Bearer / __session) and verifier protocol; no JWT decoding | VERIFIED (tests pass); concrete Clerk verifier NOT IMPLEMENTED |
| Python package | pyproject: name zovrena 0.1.0, requires-python >= 3.13, no runtime deps, dev dep workers-py, pytest pythonpath src | VERIFIED |
| Tests | 3 files, 15 tests; all pass on CPython 3.12.3 (`python3 -m pytest -q`, 0.21 s) | PARTIALLY VERIFIED (ran on 3.12, project declares >= 3.13) |
| wrangler.jsonc | name zovrena-api, main src/entry.py, compatibility_date 2026-12-02, python_workers flag, observability on | VERIFIED |
| D1 bindings | None configured in wrangler.jsonc | VERIFIED (absent) |
| R2 bindings | None configured | VERIFIED (absent) |
| migrations/0001_commerce_core.sql | 8 tables + 10 indexes, workspace-scoped composite FKs; not applied to any D1 | VERIFIED; header comment says 'SOVRIVA' -> CONFLICT (cosmetic) |
| Authentication configuration | .env.example placeholders for Clerk and providers; no keys committed | VERIFIED |
| .gitignore | Ignores .env*, .dev.vars, .wrangler, node_modules, caches | VERIFIED |
| package.json / frontend | Absent; wrangler.jsonc $schema points to node_modules path that does not exist | VERIFIED (absent) -> minor CONFLICT |
| Existing architecture decisions | Embedded in README/docs, no ADR folder before this work | VERIFIED -> formalised as ADR-001..012 |
| Deployment status | No evidence of any deployed Worker, D1, R2 or DNS in repo | NOT VERIFIED (no Cloudflare access used) |
| Domain zovrena.biz.id | Owner-reported only | NOT VERIFIED |
| LangGraph / LangChain code | Absent | VERIFIED (absent) |
| Clerk real verification | Absent; blocked on owner-provided Clerk instance | BLOCKED |

## Existing implementation vs proposed design
- **Existing implementation:** only items above classified VERIFIED in `src/`, `migrations/`, `tests/`, `wrangler.jsonc`.
- **Proposed design:** everything in docs/00..23 unless explicitly marked VERIFIED. No endpoint beyond /health and /api/v1/meta exists.

## Conflicts found
| ID | Conflict | Resolution proposal |
|---|---|---|
| CF-01 | Migration 0001 header comment says 'SOVRIVA commerce core' | Fix comment before first application (safe: never applied) |
| CF-02 | wrangler.jsonc `$schema` references node_modules but no package.json | Add package.json with wrangler devDependency or remove $schema |
| CF-03 | pyproject requires >= 3.13; audit test run used 3.12 | Use 3.13+ via uv for official runs |
| CF-04 | docs/ROADMAP.md says schema tests 'not yet executed'; they now pass locally | Update ROADMAP snapshot in implementation phase |
| CF-05 | approval_requests.resource_type enum lacks price_change/publication/refund | Table rebuild migration (proposed 0003) |
No existing file was deleted or overwritten by this documentation work; only README gained a link to the master blueprint.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [00_FOUNDATION/PROJECT_AUDIT.md](PROJECT_AUDIT.md)
- [ZOVRENA_MASTER_BLUEPRINT.md](../ZOVRENA_MASTER_BLUEPRINT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
