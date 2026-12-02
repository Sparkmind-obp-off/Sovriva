# Database Schema

| Field | Value |
|---|---|
| Document ID | ZOV-10-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Existing (VERIFIED - `migrations/0001_commerce_core.sql`, not applied to any D1)
Tables: workspaces, workspace_members, categories, suppliers, products, supplier_offers, approval_requests, audit_events + 10 indexes. Tests in `tests/test_schema.py` pass on SQLite (verified in this audit).

## Proposed migration 0002 (documentation only - NOT to be applied in this phase)
```sql
-- 0002_commerce_extended.sql (PROPOSED)
CREATE TABLE product_variants (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  product_id TEXT NOT NULL, sku TEXT NOT NULL, option_values_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(option_values_json)),
  weight_grams INTEGER CHECK (weight_grams IS NULL OR weight_grams > 0),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','inactive')),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  UNIQUE (workspace_id, id), UNIQUE (workspace_id, sku),
  FOREIGN KEY (workspace_id, product_id) REFERENCES products(workspace_id, id) ON DELETE CASCADE
);
CREATE TABLE prices (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL, variant_id TEXT NOT NULL,
  amount_minor INTEGER NOT NULL CHECK (amount_minor > 0), currency TEXT NOT NULL DEFAULT 'IDR',
  valid_from TEXT NOT NULL, valid_to TEXT, approval_id TEXT,
  FOREIGN KEY (workspace_id, variant_id) REFERENCES product_variants(workspace_id, id) ON DELETE CASCADE
);
CREATE TABLE product_research (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  run_id TEXT NOT NULL, product_id TEXT, query_json TEXT NOT NULL CHECK (json_valid(query_json)),
  score INTEGER CHECK (score BETWEEN 0 AND 100), score_breakdown_json TEXT CHECK (score_breakdown_json IS NULL OR json_valid(score_breakdown_json)),
  recommendation TEXT CHECK (recommendation IN ('approve','more_evidence','reject')),
  status TEXT NOT NULL DEFAULT 'running', created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE research_evidence (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL, research_id TEXT NOT NULL REFERENCES product_research(id) ON DELETE CASCADE,
  provider_id TEXT NOT NULL, source_url TEXT NOT NULL, retrieved_at TEXT NOT NULL,
  evidence_type TEXT NOT NULL CHECK (evidence_type IN ('demand_signal','price_point','competitor','supplier_fact','compliance','review_theme')),
  excerpt TEXT NOT NULL DEFAULT '', excerpt_sha256 TEXT NOT NULL, confidence TEXT NOT NULL CHECK (confidence IN ('low','medium','high')),
  accepted INTEGER NOT NULL DEFAULT 0 CHECK (accepted IN (0,1))
);
CREATE TABLE agent_runs (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  workflow_id TEXT NOT NULL, thread_id TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL CHECK (status IN ('queued','running','waiting_approval','completed','failed','cancelled','halted_budget')),
  started_by TEXT NOT NULL, budget_json TEXT NOT NULL CHECK (json_valid(budget_json)),
  usage_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(usage_json)), error_code TEXT,
  correlation_id TEXT NOT NULL, started_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), ended_at TEXT
);
CREATE TABLE idempotency_keys (
  workspace_id TEXT NOT NULL, key TEXT NOT NULL, route TEXT NOT NULL, request_hash TEXT NOT NULL,
  response_status INTEGER, response_body TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  PRIMARY KEY (workspace_id, key)
);
-- Further tables (customers, customer_addresses, carts, orders, order_items, payment_references,
-- fulfillments, support_tickets, return_requests, product_media, supplier_qualifications,
-- cost_components, provider_policies, provider_usage, analytics_events) follow the same
-- conventions; columns listed in DATA_DICTIONARY.md.
```

## Required change to existing schema (proposal)
`approval_requests.resource_type` CHECK must be extended with: price_change, publication, refund, order_cancellation, research_recommendation. SQLite cannot alter CHECK constraints in place -> table rebuild migration (copy, drop, rename) executed only with owner approval.

## Known issue
Migration 0001 header comment still reads 'SOVRIVA commerce core' (VERIFIED). Cosmetic; fix before first application to any D1 database.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/MIGRATION_STRATEGY.md](MIGRATION_STRATEGY.md)
- [10_DATA_ARCHITECTURE/DATA_DICTIONARY.md](DATA_DICTIONARY.md)
- [00_FOUNDATION/REPOSITORY_AUDIT.md](../00_FOUNDATION/REPOSITORY_AUDIT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
