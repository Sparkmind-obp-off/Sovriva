"""Durable native LangGraph checkpointing on the ZOVRENA ``Database`` port (D1 / SQLite).

Why not an official saver: ``langgraph-checkpoint-sqlite`` uses the ``sqlite3``/``aiosqlite``
driver and ``langgraph-checkpoint-postgres`` needs a TCP driver; neither can reach Cloudflare
D1 from a Python Worker. D1 is only reachable through the binding (prepare/bind/all/batch),
which this module uses via ``zovrena.infra.db.Database``.

Design (request-scoped "hydrate -> run -> flush"):

1. ``hydrate(thread_id)`` loads the latest stored checkpoint (+ pending writes) of one thread,
   scoped to one workspace, into the in-memory structures of LangGraph's own ``InMemorySaver``.
2. LangGraph runs normally with this saver (``graph.compile(checkpointer=saver)``); all
   checkpoint semantics (versions, pending writes, resume, interrupt) are LangGraph's.
3. ``flush_statements(thread_id)`` returns SQL statements that replace the stored checkpoint
   with the latest one. The caller executes them in the *same* D1 batch as the run record,
   audit event and approvals, so persistence is atomic.

Properties:
- Latest-only retention per (workspace, thread). Older checkpoints are not kept.
- Optimistic concurrency: the statements delete only the checkpoint this saver was hydrated
  from and then INSERT; if another writer replaced it meanwhile the INSERT violates the primary
  key and the whole batch is rolled back (``ConstraintViolation``).
- JSON-only serializer: state is plain JSON data. This avoids the jsonplus/msgpack
  "ext" decoder, which can import arbitrary classes by module path when loading.
- Values are bound as text/int only (base64 text for payloads) for D1 binding safety.
- Error writes are not persisted; a failed task is simply re-executed on resume.
- Subgraph namespaces and ``Send`` fan-out are not used by ZOVRENA workflows and are rejected.
"""
from __future__ import annotations

import base64
import json
from typing import Any

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.serde.types import ERROR, TASKS

DEFAULT_MAX_BYTES = 256 * 1024  # D1 row/statement limits are far above; keeps CPU and storage bounded


class CheckpointError(Exception):
    """Base class for checkpoint persistence errors."""


class CheckpointNotFound(CheckpointError):
    """No resumable checkpoint exists for this workspace/thread/workflow."""


class NothingToResume(CheckpointError):
    """The stored checkpoint has no pending nodes (run already finished)."""


class CheckpointTooLarge(CheckpointError):
    """Serialized checkpoint exceeds the configured size limit."""


class JsonOnlySerializer:
    """LangGraph ``SerializerProtocol`` restricted to JSON data (no object reconstruction)."""

    TYPE = "json"

    def dumps(self, obj: Any) -> bytes:
        return json.dumps(obj, separators=(",", ":"), ensure_ascii=False, allow_nan=False,
                          default=self._reject).encode("utf-8")

    def loads(self, data: bytes) -> Any:
        return json.loads(data.decode("utf-8"))

    def dumps_typed(self, obj: Any) -> tuple[str, bytes]:
        return self.TYPE, self.dumps(obj)

    def loads_typed(self, data: tuple[str, bytes]) -> Any:
        type_, payload = data
        if type_ != self.TYPE:
            raise CheckpointError(f"unsupported_serialization:{type_}")
        return self.loads(payload)

    @staticmethod
    def _reject(value):
        raise TypeError(f"checkpoint_state_not_json:{type(value).__name__}")


def _b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def _unb64(text: str) -> bytes:
    return base64.b64decode(text.encode("ascii"))


class D1CheckpointSaver(InMemorySaver):
    """LangGraph checkpointer bound to one workspace and backed by the ``Database`` port."""

    def __init__(self, db, workspace_id: str, *, max_bytes: int = DEFAULT_MAX_BYTES):
        if not isinstance(workspace_id, str) or not workspace_id.strip():
            raise ValueError("workspace_id_required")
        super().__init__(serde=JsonOnlySerializer())
        self.db = db
        self.workspace_id = workspace_id
        self.max_bytes = max_bytes
        self._base: dict[str, str | None] = {}
        self._workflow: dict[str, str] = {}

    # ----------------------------------------------------------------- load
    async def hydrate(self, thread_id: str) -> bool:
        row = await self.db.first(
            "SELECT checkpoint_ns, checkpoint_id, parent_checkpoint_id, workflow_id, checkpoint_type, checkpoint_b64, "
            "metadata_type, metadata_b64 FROM langgraph_checkpoints WHERE workspace_id = ? AND thread_id = ? "
            "AND checkpoint_ns = ''", (self.workspace_id, thread_id))
        if not row:
            return False
        ns, cid = row["checkpoint_ns"], row["checkpoint_id"]
        self.storage[thread_id][ns][cid] = (
            (row["checkpoint_type"], _unb64(row["checkpoint_b64"])),
            (row["metadata_type"], _unb64(row["metadata_b64"])),
            row["parent_checkpoint_id"])
        writes = await self.db.all(
            "SELECT task_id, idx, channel, value_type, value_b64, task_path FROM langgraph_writes "
            "WHERE workspace_id = ? AND thread_id = ? AND checkpoint_ns = ? AND checkpoint_id = ? ORDER BY task_id, idx",
            (self.workspace_id, thread_id, ns, cid))
        for w in writes:
            self.writes[(thread_id, ns, cid)][(w["task_id"], int(w["idx"]))] = (
                w["task_id"], w["channel"], (w["value_type"], _unb64(w["value_b64"])), w["task_path"])
        self._base[thread_id] = cid
        self._workflow[thread_id] = row["workflow_id"]
        return True

    def put_writes(self, config, writes, task_id, task_path=""):
        # Error writes hold exception objects (not JSON, may contain sensitive text): never stored.
        # A task without a successful write is simply re-executed on resume.
        kept = [(c, v) for c, v in writes if c != ERROR]
        if kept:
            super().put_writes(config, kept, task_id, task_path)

    def workflow_of(self, thread_id: str) -> str | None:
        return self._workflow.get(thread_id)

    # ---------------------------------------------------------------- flush
    def _latest(self, thread_id: str):
        namespaces = self.storage.get(thread_id) or {}
        if any(ns != "" and data for ns, data in namespaces.items()):
            raise CheckpointError("subgraph_namespaces_not_supported")
        checkpoints = namespaces.get("") or {}
        if not checkpoints:
            return None
        cid = max(checkpoints)
        return cid, checkpoints[cid]

    def _guard_statements(self, thread_id: str) -> list:
        base = self._base.get(thread_id)
        ws = self.workspace_id
        if base is None:
            return []
        return [("DELETE FROM langgraph_writes WHERE workspace_id = ? AND thread_id = ? AND checkpoint_ns = '' "
                 "AND checkpoint_id = ?", [ws, thread_id, base]),
                ("DELETE FROM langgraph_checkpoints WHERE workspace_id = ? AND thread_id = ? AND checkpoint_ns = '' "
                 "AND checkpoint_id = ?", [ws, thread_id, base])]

    def flush_statements(self, thread_id: str) -> list:
        """Statements replacing the stored checkpoint with the latest in-memory one."""
        latest = self._latest(thread_id)
        if latest is None:
            return []
        cid, ((ctype, cbytes), (mtype, mbytes), parent) = latest
        metadata = self.serde.loads_typed((mtype, mbytes))
        workflow_id = metadata.get("workflow_id") if isinstance(metadata, dict) else None
        if not isinstance(workflow_id, str) or not workflow_id:
            raise CheckpointError("workflow_id_missing_in_metadata")
        writes = [(k[1], w) for k, w in (self.writes.get((thread_id, "", cid)) or {}).items()
                  if w[1] not in (ERROR, TASKS)]
        size = len(cbytes) + len(mbytes) + sum(len(w[2][1]) for _, w in writes)
        if size > self.max_bytes:
            raise CheckpointTooLarge(f"checkpoint_too_large:{size}>{self.max_bytes}")
        ws = self.workspace_id
        statements = self._guard_statements(thread_id)
        statements.append((
            "INSERT INTO langgraph_checkpoints (workspace_id, thread_id, checkpoint_ns, checkpoint_id, "
            "parent_checkpoint_id, workflow_id, checkpoint_type, checkpoint_b64, metadata_type, metadata_b64) "
            "VALUES (?, ?, '', ?, ?, ?, ?, ?, ?, ?)",
            [ws, thread_id, cid, parent, workflow_id, ctype, _b64(cbytes), mtype, _b64(mbytes)]))
        for idx, (task_id, channel, (vtype, vbytes), task_path) in writes:
            statements.append((
                "INSERT INTO langgraph_writes (workspace_id, thread_id, checkpoint_ns, checkpoint_id, task_id, idx, "
                "channel, value_type, value_b64, task_path) VALUES (?, ?, '', ?, ?, ?, ?, ?, ?, ?)",
                [ws, thread_id, cid, task_id, int(idx), channel, vtype, _b64(vbytes), task_path or ""]))
        self._base[thread_id] = cid
        return statements

    def clear_statements(self, thread_id: str) -> list:
        """Statements deleting the stored checkpoint (guarded like a flush)."""
        statements = self._guard_statements(thread_id)
        self._base[thread_id] = None
        return statements
