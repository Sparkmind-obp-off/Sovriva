# Migration Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-10-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Numbered SQL files in `migrations/` (existing convention 0001).
2. Never edit a migration after it is applied to any shared database; add a new one.
3. Apply locally: `npx wrangler d1 migrations apply zovrena-core --local`.
4. Staging then production only with explicit owner approval each time (PRODUCTION_CHANGE_POLICY); take an export backup first.
5. Destructive changes (table rebuilds) use copy-then-swap and are reviewed line by line.
6. Schema tests run against every migration in CPython sqlite3 (existing pattern in tests/test_schema.py).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/D1_DEPLOYMENT.md](../17_INFRASTRUCTURE_DEPLOYMENT/D1_DEPLOYMENT.md)
- [16_SECURITY_GOVERNANCE/PRODUCTION_CHANGE_POLICY.md](../16_SECURITY_GOVERNANCE/PRODUCTION_CHANGE_POLICY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
