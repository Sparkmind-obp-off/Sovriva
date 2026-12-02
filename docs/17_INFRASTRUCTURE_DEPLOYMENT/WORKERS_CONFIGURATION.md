# Workers Configuration (proposed)

| Field | Value |
|---|---|
| Document ID | ZOV-17-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Existing `wrangler.jsonc` (VERIFIED) has name, main, compatibility_date 2026-12-02, `python_workers` flag and observability. Proposed target (NOT applied):
```jsonc
{
  "$schema": "node_modules/wrangler/config-schema.json",
  "name": "zovrena-api",
  "main": "src/entry.py",
  "compatibility_date": "2026-12-02",
  "compatibility_flags": ["python_workers"],
  "observability": { "enabled": true },
  // PROPOSED additions - not applied in this phase:
  "d1_databases": [
    { "binding": "DB", "database_name": "zovrena-core", "database_id": "<from wrangler d1 create>" },
    { "binding": "AGENT_DB", "database_name": "zovrena-agent-state", "database_id": "<...>" }
  ],
  "r2_buckets": [ { "binding": "MEDIA", "bucket_name": "zovrena-media" } ],
  "vars": { "APP_ENV": "production", "PROVIDER_MODE": "mock", "CLERK_AUTHORIZED_PARTIES": "https://zovrena.biz.id" },
  "triggers": { "crons": ["0 1 * * *"] },   // WF-06 daily (BYOK only)
  "env": {
    "staging": {
      "name": "zovrena-api-staging",
      "d1_databases": [
        { "binding": "DB", "database_name": "zovrena-core-staging", "database_id": "<...>" },
        { "binding": "AGENT_DB", "database_name": "zovrena-agent-state-staging", "database_id": "<...>" }
      ],
      "r2_buckets": [ { "binding": "MEDIA", "bucket_name": "zovrena-media-staging" } ],
      "vars": { "APP_ENV": "staging", "PROVIDER_MODE": "mock" }
    }
  }
}
```
`node_modules/wrangler/config-schema.json` path in `$schema` assumes a local wrangler install (no package.json exists in repo - VERIFIED); add package.json with wrangler devDependency or drop `$schema` in implementation.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/SECRETS_AND_BINDINGS.md](SECRETS_AND_BINDINGS.md)
- [17_INFRASTRUCTURE_DEPLOYMENT/ENVIRONMENT_CONFIGURATION.md](ENVIRONMENT_CONFIGURATION.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
