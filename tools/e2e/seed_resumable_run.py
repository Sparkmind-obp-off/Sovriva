"""LOCAL ONLY: seed a resumable product_research run into local D1 for the Pyodide resume E2E.

The checkpoint is produced by the real engine + D1CheckpointSaver under CPython (same pinned
langgraph 0.4.3 / langgraph-checkpoint 2.0.21 as the Worker bundle) with a transiently failing
search tool, then written as SQL. Resuming it through the Worker proves cross-runtime checkpoint
compatibility and the D1 hydrate path inside Pyodide without adding fault injection to app code.

Usage: uv run python tools/e2e/seed_resumable_run.py <workspace_id>  (prints run_id; writes /tmp/seed.sql)
"""
import asyncio
import sqlite3
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "src")
from zovrena.agents.checkpoint import D1CheckpointSaver  # noqa: E402
from zovrena.agents.engine import Deps, run_workflow  # noqa: E402
from zovrena.http.base import new_id  # noqa: E402
from zovrena.infra.db import SqliteDatabase  # noqa: E402

WS = sys.argv[1]
SETTINGS = {"margin_floor_bps": 2000, "marketplace_fee_bps": 800, "payment_fee_bps": 70, "return_reserve_bps": 300,
            "freshness_hours": 72}
PAYLOAD = {"title": "E2E resume lintas runtime", "target_price_minor": 9_000_000, "supplier_cost_minor": 3_000_000}


def lit(v):
    if v is None:
        return "NULL"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


async def main():
    conn = sqlite3.connect(":memory:")
    for m in sorted(Path("migrations").glob("*.sql")):
        conn.executescript(m.read_text())
    conn.execute("INSERT INTO workspaces (id, name, slug) VALUES (?, 'x', 'x')", (WS,))
    conn.commit()

    async def down(_):
        raise RuntimeError("transient outage")

    async def sup(_):
        return None
    run_id = new_id("run")
    saver = D1CheckpointSaver(SqliteDatabase(conn), WS)
    deps = Deps(allowed_tools=frozenset({"web_search", "supplier_read"}), tools={"web_search": down, "supplier_read": sup},
                settings=SETTINGS)
    r = await run_workflow("product_research", PAYLOAD, deps, saver=saver, thread_id=run_id)
    assert r["resumable"] and r["next"] == ["collect_evidence"], r
    import json
    stmts = [("INSERT INTO agent_runs (id, workspace_id, workflow_id, status, engine, input_json, output_json, error, "
              "started_by, thread_id, resumable, next_nodes_json) VALUES (?, ?, 'product_research', 'failed', 'langgraph', "
              "?, ?, ?, 'user:e2e_seed', ?, 1, ?)",
              [run_id, WS, json.dumps(PAYLOAD), json.dumps(r["output"]), r["error"], run_id, json.dumps(r["next"])])]
    for i, cp in enumerate(r["checkpoints"], 1):
        stmts.append(("INSERT INTO agent_checkpoints (id, run_id, workspace_id, step, node, state_json) VALUES (?, ?, ?, ?, ?, ?)",
                      [new_id("ckp"), run_id, WS, cp["step"], cp["node"], json.dumps({"status": cp["status"]})]))
    stmts += saver.flush_statements(run_id)
    sql = []
    for statement, params in stmts:
        parts = statement.split("?")
        assert len(parts) == len(params) + 1
        sql.append("".join(p + (lit(params[i]) if i < len(params) else "") for i, p in enumerate(parts)) + ";")
    Path("/tmp/seed.sql").write_text("\n".join(sql))
    subprocess.run(["npx", "--yes", "wrangler", "d1", "execute", "zovrena-production", "--local", "--file", "/tmp/seed.sql"],
                   check=True, capture_output=True)
    print(run_id)


asyncio.run(main())
