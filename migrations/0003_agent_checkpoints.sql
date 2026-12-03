-- ZOVRENA 0003: durable LangGraph checkpoints + agent run idempotency/resume metadata.
-- Additive only: no existing table, column or row is dropped or rewritten.
-- Apply locally first; production only after a D1 export backup and owner approval.

-- Run identity / resume bookkeeping on the existing agent_runs table.
-- NOTE: agent_runs.status CHECK is unchanged (running/completed/awaiting_approval/failed);
-- interrupt (pause before a node) is an engine capability and is NOT exposed through the API
-- until a table rebuild migration is approved.
ALTER TABLE agent_runs ADD COLUMN thread_id TEXT;
ALTER TABLE agent_runs ADD COLUMN idempotency_key TEXT;
ALTER TABLE agent_runs ADD COLUMN resumable INTEGER NOT NULL DEFAULT 0 CHECK (resumable IN (0, 1));
ALTER TABLE agent_runs ADD COLUMN next_nodes_json TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(next_nodes_json));
ALTER TABLE agent_runs ADD COLUMN resume_count INTEGER NOT NULL DEFAULT 0 CHECK (resume_count >= 0);

CREATE UNIQUE INDEX idx_agent_runs_idem ON agent_runs(workspace_id, idempotency_key)
  WHERE idempotency_key IS NOT NULL;

-- Native LangGraph checkpoint (latest only per thread; JSON-serialized, base64 text).
-- The primary key doubles as an optimistic-concurrency guard: a writer whose base
-- checkpoint was replaced by a concurrent writer fails with a UNIQUE violation.
CREATE TABLE langgraph_checkpoints (
  workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  thread_id TEXT NOT NULL,
  checkpoint_ns TEXT NOT NULL DEFAULT '',
  checkpoint_id TEXT NOT NULL,
  parent_checkpoint_id TEXT,
  workflow_id TEXT NOT NULL,
  checkpoint_type TEXT NOT NULL,
  checkpoint_b64 TEXT NOT NULL,
  metadata_type TEXT NOT NULL,
  metadata_b64 TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  PRIMARY KEY (workspace_id, thread_id, checkpoint_ns)
);

-- Pending writes belonging to the stored checkpoint (successful task outputs).
-- Error writes are deliberately not persisted (exception text may contain sensitive data).
CREATE TABLE langgraph_writes (
  workspace_id TEXT NOT NULL,
  thread_id TEXT NOT NULL,
  checkpoint_ns TEXT NOT NULL DEFAULT '',
  checkpoint_id TEXT NOT NULL,
  task_id TEXT NOT NULL,
  idx INTEGER NOT NULL,
  channel TEXT NOT NULL,
  value_type TEXT NOT NULL,
  value_b64 TEXT NOT NULL,
  task_path TEXT NOT NULL DEFAULT '',
  PRIMARY KEY (workspace_id, thread_id, checkpoint_ns, checkpoint_id, task_id, idx)
);
