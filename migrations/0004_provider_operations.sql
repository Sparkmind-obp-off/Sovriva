-- ZOVRENA 0004: persistent provider audit, quota tracking, provider controls, idempotency hashes.
-- Additive only: no existing table, column or row is dropped or rewritten.

-- Idempotency: the same key may only replay the SAME request (workflow + input / checkout body).
ALTER TABLE agent_runs ADD COLUMN request_hash TEXT;
ALTER TABLE orders ADD COLUMN request_hash TEXT;

-- Every provider call (mock, live or denied). Never stores secrets, auth headers or raw bodies.
CREATE TABLE provider_calls (
  id TEXT PRIMARY KEY,
  workspace_id TEXT,
  provider_id TEXT NOT NULL,
  capability TEXT NOT NULL,
  mode TEXT NOT NULL CHECK (mode IN ('mock', 'live', 'none')),
  outcome TEXT NOT NULL CHECK (outcome IN ('ok', 'error', 'denied')),
  attempts INTEGER NOT NULL DEFAULT 0 CHECK (attempts >= 0),
  latency_ms INTEGER,
  error_code TEXT,
  live_denied TEXT,
  correlation_id TEXT,
  run_id TEXT,
  purpose TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);
CREATE INDEX idx_provider_calls_provider ON provider_calls(provider_id, mode, created_at);
CREATE INDEX idx_provider_calls_ws ON provider_calls(workspace_id, created_at);

-- Account-wide usage counter per provider and UTC day (API keys are account-wide).
CREATE TABLE provider_usage_daily (
  provider_id TEXT NOT NULL,
  day TEXT NOT NULL,
  requests INTEGER NOT NULL DEFAULT 0 CHECK (requests >= 0),
  PRIMARY KEY (provider_id, day)
);

-- Owner kill switch / lower limit per provider. A missing row means "code defaults".
CREATE TABLE provider_controls (
  provider_id TEXT PRIMARY KEY,
  enabled INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0, 1)),
  daily_limit INTEGER CHECK (daily_limit IS NULL OR daily_limit >= 0),
  updated_by TEXT,
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

-- Manual payment instructions shown to customers (bank transfer / e-wallet details set by the owner).
ALTER TABLE workspace_settings ADD COLUMN payment_instructions TEXT NOT NULL DEFAULT '';
