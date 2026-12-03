-- ZOVRENA Commerce OS extension. Additive only: no existing table, column or row is
-- dropped or rewritten. Apply locally first; production only after a D1 export backup.

-- Listing fields on the existing products table.
ALTER TABLE products ADD COLUMN short_description TEXT NOT NULL DEFAULT '';
ALTER TABLE products ADD COLUMN price_minor INTEGER CHECK (price_minor IS NULL OR price_minor > 0);
ALTER TABLE products ADD COLUMN compare_at_minor INTEGER CHECK (compare_at_minor IS NULL OR compare_at_minor > 0);
ALTER TABLE products ADD COLUMN image_url TEXT;
ALTER TABLE products ADD COLUMN gallery_json TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(gallery_json));
ALTER TABLE products ADD COLUMN attributes_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(attributes_json));
ALTER TABLE products ADD COLUMN weight_grams INTEGER CHECK (weight_grams IS NULL OR weight_grams > 0);
ALTER TABLE products ADD COLUMN shipping_info TEXT NOT NULL DEFAULT '';
ALTER TABLE products ADD COLUMN featured INTEGER NOT NULL DEFAULT 0 CHECK (featured IN (0, 1));
ALTER TABLE products ADD COLUMN archived_at TEXT;
ALTER TABLE products ADD COLUMN compliance_flags INTEGER NOT NULL DEFAULT 0 CHECK (compliance_flags >= 0);

ALTER TABLE suppliers ADD COLUMN contact_name TEXT;
ALTER TABLE suppliers ADD COLUMN contact_phone TEXT;
ALTER TABLE suppliers ADD COLUMN notes TEXT NOT NULL DEFAULT '';
ALTER TABLE suppliers ADD COLUMN min_order_qty INTEGER CHECK (min_order_qty IS NULL OR min_order_qty >= 1);
ALTER TABLE suppliers ADD COLUMN reliability_score INTEGER CHECK (reliability_score IS NULL OR reliability_score BETWEEN 0 AND 100);
ALTER TABLE suppliers ADD COLUMN evaluation_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(evaluation_json));

CREATE TABLE workspace_settings (
  workspace_id TEXT PRIMARY KEY REFERENCES workspaces(id) ON DELETE CASCADE,
  store_name TEXT NOT NULL DEFAULT 'ZOVRENA',
  storefront_enabled INTEGER NOT NULL DEFAULT 0 CHECK (storefront_enabled IN (0, 1)),
  margin_floor_bps INTEGER NOT NULL DEFAULT 2000 CHECK (margin_floor_bps BETWEEN 0 AND 10000),
  marketplace_fee_bps INTEGER NOT NULL DEFAULT 0 CHECK (marketplace_fee_bps BETWEEN 0 AND 10000),
  payment_fee_bps INTEGER NOT NULL DEFAULT 0 CHECK (payment_fee_bps BETWEEN 0 AND 10000),
  return_reserve_bps INTEGER NOT NULL DEFAULT 300 CHECK (return_reserve_bps BETWEEN 0 AND 10000),
  flat_shipping_minor INTEGER NOT NULL DEFAULT 0 CHECK (flat_shipping_minor >= 0),
  free_shipping_threshold_minor INTEGER CHECK (free_shipping_threshold_minor IS NULL OR free_shipping_threshold_minor >= 0),
  freshness_hours INTEGER NOT NULL DEFAULT 72 CHECK (freshness_hours BETWEEN 1 AND 720),
  payment_mode TEXT NOT NULL DEFAULT 'manual' CHECK (payment_mode IN ('manual')),
  agents_enabled INTEGER NOT NULL DEFAULT 1 CHECK (agents_enabled IN (0, 1)),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE product_variants (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  product_id TEXT NOT NULL,
  sku TEXT NOT NULL CHECK (length(trim(sku)) BETWEEN 1 AND 64),
  name TEXT NOT NULL DEFAULT 'Default' CHECK (length(trim(name)) BETWEEN 1 AND 120),
  options_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(options_json)),
  price_minor INTEGER CHECK (price_minor IS NULL OR price_minor > 0),
  stock_quantity INTEGER NOT NULL DEFAULT 0 CHECK (stock_quantity >= 0),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'inactive')),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  UNIQUE (workspace_id, id),
  UNIQUE (workspace_id, sku),
  FOREIGN KEY (workspace_id, product_id) REFERENCES products(workspace_id, id) ON DELETE CASCADE
);

CREATE TABLE customer_profiles (
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  clerk_user_id TEXT NOT NULL,
  full_name TEXT NOT NULL DEFAULT '',
  phone TEXT NOT NULL DEFAULT '',
  addresses_json TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(addresses_json)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  PRIMARY KEY (workspace_id, clerk_user_id)
);

CREATE TABLE orders (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  order_number TEXT NOT NULL,
  customer_clerk_user_id TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending_payment' CHECK (status IN (
    'pending_payment', 'paid', 'processing', 'shipped', 'delivered', 'completed', 'cancelled', 'refunded')),
  payment_status TEXT NOT NULL DEFAULT 'awaiting' CHECK (payment_status IN ('awaiting', 'received', 'refunded', 'void')),
  payment_mode TEXT NOT NULL DEFAULT 'manual',
  currency TEXT NOT NULL DEFAULT 'IDR',
  subtotal_minor INTEGER NOT NULL CHECK (subtotal_minor >= 0),
  shipping_minor INTEGER NOT NULL DEFAULT 0 CHECK (shipping_minor >= 0),
  total_minor INTEGER NOT NULL CHECK (total_minor >= 0),
  contact_json TEXT NOT NULL CHECK (json_valid(contact_json)),
  shipping_address_json TEXT NOT NULL CHECK (json_valid(shipping_address_json)),
  idempotency_key TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  UNIQUE (workspace_id, id),
  UNIQUE (workspace_id, order_number),
  UNIQUE (workspace_id, customer_clerk_user_id, idempotency_key)
);

CREATE TABLE order_items (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL,
  order_id TEXT NOT NULL,
  product_id TEXT NOT NULL,
  variant_id TEXT NOT NULL,
  title TEXT NOT NULL,
  variant_name TEXT NOT NULL,
  quantity INTEGER NOT NULL CHECK (quantity BETWEEN 1 AND 99),
  unit_price_minor INTEGER NOT NULL CHECK (unit_price_minor > 0),
  line_total_minor INTEGER NOT NULL CHECK (line_total_minor > 0),
  FOREIGN KEY (workspace_id, order_id) REFERENCES orders(workspace_id, id) ON DELETE CASCADE
);

CREATE TABLE order_events (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL,
  order_id TEXT NOT NULL,
  from_status TEXT,
  to_status TEXT NOT NULL,
  actor_id TEXT NOT NULL,
  note TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  FOREIGN KEY (workspace_id, order_id) REFERENCES orders(workspace_id, id) ON DELETE CASCADE
);

CREATE TABLE fulfillments (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL,
  order_id TEXT NOT NULL,
  supplier_id TEXT,
  status TEXT NOT NULL DEFAULT 'unassigned' CHECK (status IN (
    'unassigned', 'assigned', 'awaiting_approval', 'requested', 'shipped', 'delivered', 'exception', 'cancelled')),
  courier TEXT,
  tracking_number TEXT,
  notes TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  UNIQUE (workspace_id, order_id),
  FOREIGN KEY (workspace_id, order_id) REFERENCES orders(workspace_id, id) ON DELETE CASCADE
);

CREATE TABLE research_records (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  title TEXT NOT NULL CHECK (length(trim(title)) BETWEEN 1 AND 200),
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'awaiting_approval', 'approved', 'rejected')),
  input_json TEXT NOT NULL CHECK (json_valid(input_json)),
  verified_evidence_json TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(verified_evidence_json)),
  hypotheses_json TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(hypotheses_json)),
  score_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(score_json)),
  margin_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(margin_json)),
  recommendation TEXT,
  run_id TEXT,
  product_id TEXT,
  created_by TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE agent_runs (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  workflow_id TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('running', 'completed', 'awaiting_approval', 'failed')),
  engine TEXT NOT NULL DEFAULT 'langgraph',
  input_json TEXT NOT NULL CHECK (json_valid(input_json)),
  output_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(output_json)),
  tools_json TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(tools_json)),
  error TEXT,
  started_by TEXT NOT NULL,
  correlation_id TEXT,
  duration_ms INTEGER,
  started_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  ended_at TEXT
);

CREATE TABLE agent_checkpoints (
  id TEXT PRIMARY KEY,
  run_id TEXT NOT NULL REFERENCES agent_runs(id) ON DELETE CASCADE,
  workspace_id TEXT NOT NULL,
  step INTEGER NOT NULL,
  node TEXT NOT NULL,
  state_json TEXT NOT NULL CHECK (json_valid(state_json)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  UNIQUE (run_id, step)
);

-- Governance for actions not covered by the original approval_requests enum.
CREATE TABLE action_approvals (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  action_type TEXT NOT NULL CHECK (action_type IN (
    'product_publication', 'price_change', 'fulfillment_request', 'refund', 'research_recommendation')),
  resource_type TEXT NOT NULL,
  resource_id TEXT NOT NULL,
  payload_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(payload_json)),
  risk TEXT NOT NULL DEFAULT 'medium' CHECK (risk IN ('low', 'medium', 'high')),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected', 'failed')),
  requested_by TEXT NOT NULL,
  decided_by TEXT,
  decision_note TEXT,
  result_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(result_json)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  decided_at TEXT
);

CREATE INDEX idx_variants_product ON product_variants(workspace_id, product_id);
CREATE INDEX idx_orders_customer ON orders(workspace_id, customer_clerk_user_id, created_at);
CREATE INDEX idx_orders_status ON orders(workspace_id, status, created_at);
CREATE INDEX idx_order_items_order ON order_items(workspace_id, order_id);
CREATE INDEX idx_order_events_order ON order_events(workspace_id, order_id, created_at);
CREATE INDEX idx_research_ws ON research_records(workspace_id, created_at);
CREATE INDEX idx_agent_runs_ws ON agent_runs(workspace_id, started_at);
CREATE INDEX idx_checkpoints_run ON agent_checkpoints(run_id, step);
CREATE INDEX idx_action_approvals_ws ON action_approvals(workspace_id, status, created_at);
CREATE INDEX idx_products_published ON products(workspace_id, status, featured);
