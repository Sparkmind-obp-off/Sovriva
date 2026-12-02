-- SOVRIVA commerce core, initial schema.
-- D1/SQLite compatible. Apply to a development database before any production rollout.
PRAGMA foreign_keys = ON;

CREATE TABLE workspaces (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 120),
  slug TEXT NOT NULL UNIQUE CHECK (length(trim(slug)) BETWEEN 1 AND 80),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'suspended', 'archived')),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE workspace_members (
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  clerk_user_id TEXT NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('owner', 'admin', 'operator', 'analyst', 'customer')),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'invited', 'suspended')),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  PRIMARY KEY (workspace_id, clerk_user_id)
);

CREATE TABLE categories (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  parent_id TEXT,
  name TEXT NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 100),
  slug TEXT NOT NULL CHECK (length(trim(slug)) BETWEEN 1 AND 100),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'inactive')),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  UNIQUE (workspace_id, id),
  UNIQUE (workspace_id, slug),
  FOREIGN KEY (workspace_id, parent_id) REFERENCES categories(workspace_id, id) ON DELETE RESTRICT
);

CREATE TABLE suppliers (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  name TEXT NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 160),
  country_code TEXT CHECK (country_code IS NULL OR length(country_code) = 2),
  contact_email TEXT,
  website_url TEXT,
  fulfillment_model TEXT NOT NULL DEFAULT 'supplier_direct'
    CHECK (fulfillment_model IN ('supplier_direct', 'dropship', 'wholesale', 'marketplace')),
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'under_review', 'approved', 'paused', 'rejected')),
  terms_reviewed_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  UNIQUE (workspace_id, id)
);

CREATE TABLE products (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  category_id TEXT,
  title TEXT NOT NULL CHECK (length(trim(title)) BETWEEN 1 AND 240),
  slug TEXT NOT NULL CHECK (length(trim(slug)) BETWEEN 1 AND 240),
  description TEXT NOT NULL DEFAULT '',
  currency TEXT NOT NULL DEFAULT 'IDR' CHECK (length(currency) = 3 AND currency GLOB '[A-Z][A-Z][A-Z]'),
  status TEXT NOT NULL DEFAULT 'candidate'
    CHECK (status IN ('candidate', 'researching', 'review', 'approved', 'published', 'paused', 'rejected')),
  evidence_json TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(evidence_json)),
  created_by TEXT NOT NULL,
  approved_by TEXT,
  approved_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  UNIQUE (workspace_id, id),
  UNIQUE (workspace_id, slug),
  FOREIGN KEY (workspace_id, category_id) REFERENCES categories(workspace_id, id) ON DELETE RESTRICT
);

CREATE TABLE supplier_offers (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  product_id TEXT NOT NULL,
  supplier_id TEXT NOT NULL,
  supplier_sku TEXT,
  supplier_cost_minor INTEGER NOT NULL CHECK (supplier_cost_minor >= 0),
  shipping_cost_minor INTEGER NOT NULL DEFAULT 0 CHECK (shipping_cost_minor >= 0),
  currency TEXT NOT NULL DEFAULT 'IDR' CHECK (length(currency) = 3 AND currency GLOB '[A-Z][A-Z][A-Z]'),
  stock_quantity INTEGER CHECK (stock_quantity IS NULL OR stock_quantity >= 0),
  lead_time_days INTEGER CHECK (lead_time_days IS NULL OR lead_time_days >= 0),
  source_url TEXT,
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'review', 'approved', 'paused', 'rejected')),
  checked_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  FOREIGN KEY (workspace_id, product_id) REFERENCES products(workspace_id, id) ON DELETE CASCADE,
  FOREIGN KEY (workspace_id, supplier_id) REFERENCES suppliers(workspace_id, id) ON DELETE RESTRICT
);

CREATE TABLE approval_requests (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  resource_type TEXT NOT NULL CHECK (resource_type IN ('product', 'supplier', 'supplier_offer', 'provider_policy', 'production_change')),
  resource_id TEXT NOT NULL,
  action TEXT NOT NULL CHECK (length(trim(action)) BETWEEN 1 AND 80),
  requested_by TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected', 'cancelled')),
  decided_by TEXT,
  decision_note TEXT,
  decided_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE audit_events (
  id TEXT PRIMARY KEY,
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  actor_id TEXT NOT NULL,
  action TEXT NOT NULL CHECK (length(trim(action)) BETWEEN 1 AND 120),
  resource_type TEXT NOT NULL,
  resource_id TEXT,
  correlation_id TEXT,
  details_json TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(details_json)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE INDEX idx_workspace_members_user ON workspace_members(clerk_user_id, status);
CREATE INDEX idx_categories_workspace_status ON categories(workspace_id, status);
CREATE INDEX idx_suppliers_workspace_status ON suppliers(workspace_id, status);
CREATE INDEX idx_products_workspace_status ON products(workspace_id, status);
CREATE INDEX idx_products_category ON products(workspace_id, category_id);
CREATE INDEX idx_offers_product_status ON supplier_offers(workspace_id, product_id, status);
CREATE INDEX idx_offers_supplier_status ON supplier_offers(workspace_id, supplier_id, status);
CREATE INDEX idx_approvals_workspace_status ON approval_requests(workspace_id, status, created_at);
CREATE INDEX idx_audit_workspace_created ON audit_events(workspace_id, created_at);
CREATE INDEX idx_audit_correlation ON audit_events(correlation_id);
