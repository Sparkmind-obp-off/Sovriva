"""Native LangGraph checkpointing on the D1 database port (SQLite adapter in tests).

Covers durable persistence, resume after a transient node failure, interrupt/resume,
workspace isolation, terminal (non-resumable) failures and D1 binding compatibility.
"""
import sqlite3
import unittest
from pathlib import Path

from zovrena.agents.engine import Deps, run_workflow
from zovrena.infra.db import SqliteDatabase

MIGRATIONS = sorted((Path(__file__).parents[1] / "migrations").glob("*.sql"))
SETTINGS = {"margin_floor_bps": 2000, "marketplace_fee_bps": 800, "payment_fee_bps": 70,
            "return_reserve_bps": 300, "freshness_hours": 72}
RESEARCH = {"title": "Botol stainless 750 ml", "target_price_minor": 120000, "supplier_cost_minor": 55000,
            "shipping_cost_minor": 5000, "supplier_id": "sup_1",
            "ratings": {"demand_signal": 80, "competition_pressure": 30, "margin_potential": 80,
                        "shipping_risk": 20, "return_risk": 20},
            "evidence": [{"url": "https://example.com/a"}, {"url": "https://example.com/b"}]}
NODES = ["validate_input", "collect_evidence", "score_opportunity", "analyze_margin", "evaluate_supplier", "recommend"]


async def ok_search(keyword):
    return {"provider_id": "mock_search", "mode": "mock", "hypotheses": [f"cek '{keyword}'"]}


async def supplier_read(sid):
    return {"id": sid, "name": "Supplier Uji", "status": "approved", "reliability_score": 80}


class FlakySearch:
    def __init__(self, failures=1):
        self.failures, self.calls = failures, 0

    async def __call__(self, keyword):
        self.calls += 1
        if self.calls <= self.failures:
            raise RuntimeError("provider temporarily down")
        return await ok_search(keyword)


def deps(search=ok_search):
    tools = {"web_search": search, "supplier_read": supplier_read}
    return Deps(allowed_tools=frozenset(tools), tools=tools, settings=SETTINGS)


class CheckpointCase(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        for migration in MIGRATIONS:
            self.conn.executescript(migration.read_text())
        for ws in ("ws_a", "ws_b"):  # checkpoints reference workspaces (FK, cascade delete)
            self.conn.execute("INSERT INTO workspaces (id, name, slug) VALUES (?, ?, ?)", (ws, ws, ws.replace("_", "-")))
        self.conn.commit()
        self.db = SqliteDatabase(self.conn)

    def tearDown(self):
        self.conn.close()

    def saver(self, ws="ws_a"):
        from zovrena.agents.checkpoint import D1CheckpointSaver
        return D1CheckpointSaver(self.db, ws)

    async def persist(self, saver, thread):
        await self.db.batch(saver.flush_statements(thread))

    def count(self, table, thread):
        return self.conn.execute(f"SELECT COUNT(*) FROM {table} WHERE thread_id = ?", (thread,)).fetchone()[0]


class ResumeTests(CheckpointCase):
    async def test_transient_failure_is_resumable_and_resume_skips_completed_nodes(self):
        flaky = FlakySearch(failures=1)
        saver = self.saver()
        r = await run_workflow("product_research", RESEARCH, deps(flaky), saver=saver, thread_id="run_1")
        self.assertEqual((r["status"], r["error"]), ("failed", "node_failed:collect_evidence"))
        self.assertTrue(r["resumable"])
        self.assertEqual(r["next"], ["collect_evidence"])
        await self.persist(saver, "run_1")

        # A new request (new isolate) rebuilds the saver from the database only.
        r2 = await run_workflow("product_research", None, deps(flaky), saver=self.saver(), thread_id="run_1", resume=True)
        self.assertEqual(r2["status"], "awaiting_approval")
        self.assertFalse(r2["resumable"])
        self.assertEqual([c["node"] for c in r2["checkpoints"]], NODES[1:])  # validate_input not re-run
        clean = await run_workflow("product_research", RESEARCH, deps())
        self.assertEqual(r2["output"]["score"], clean["output"]["score"])
        self.assertEqual(r2["output"]["margin"], clean["output"]["margin"])
        self.assertEqual(r2["output"]["recommendation"], clean["output"]["recommendation"])
        self.assertEqual(flaky.calls, 2)

    async def test_input_and_permission_errors_are_terminal(self):
        r = await run_workflow("product_research", {"title": ""}, deps(), saver=self.saver(), thread_id="run_2")
        self.assertEqual(r["status"], "failed")
        self.assertFalse(r["resumable"])
        self.assertEqual(r["next"], [])

    async def test_ephemeral_runs_are_never_reported_resumable(self):
        r = await run_workflow("product_research", RESEARCH, deps(FlakySearch()))
        self.assertEqual(r["status"], "failed")
        self.assertFalse(r["resumable"])

    async def test_resume_of_completed_run_is_rejected(self):
        from zovrena.agents.checkpoint import NothingToResume
        saver = self.saver()
        await run_workflow("performance_analysis", {}, self._metrics_deps(), saver=saver, thread_id="run_3")
        await self.persist(saver, "run_3")
        with self.assertRaises(NothingToResume):
            await run_workflow("performance_analysis", None, self._metrics_deps(), saver=self.saver(),
                               thread_id="run_3", resume=True)

    async def test_resume_without_checkpoint_or_wrong_workflow_is_rejected(self):
        from zovrena.agents.checkpoint import CheckpointNotFound
        with self.assertRaises(CheckpointNotFound):
            await run_workflow("product_research", None, deps(), saver=self.saver(), thread_id="nope", resume=True)
        saver = self.saver()
        await run_workflow("product_research", RESEARCH, deps(FlakySearch()), saver=saver, thread_id="run_4")
        await self.persist(saver, "run_4")
        with self.assertRaises(CheckpointNotFound):
            await run_workflow("supplier_evaluation", None, deps(), saver=self.saver(), thread_id="run_4", resume=True)

    async def test_interrupt_before_pauses_and_resume_continues(self):
        saver = self.saver()
        r = await run_workflow("product_research", RESEARCH, deps(), saver=saver, thread_id="run_5",
                               interrupt_before=["recommend"])
        self.assertEqual(r["status"], "interrupted")
        self.assertEqual(r["next"], ["recommend"])
        self.assertNotIn("recommendation", r["output"])
        await self.persist(saver, "run_5")
        r2 = await run_workflow("product_research", None, deps(), saver=self.saver(), thread_id="run_5", resume=True)
        self.assertEqual(r2["status"], "awaiting_approval")
        self.assertEqual([c["node"] for c in r2["checkpoints"]], ["recommend"])

    def _metrics_deps(self):
        async def metrics():
            return {"orders_total": 0, "products_published": 0, "pending_approvals": 0, "stale_offers": 0,
                    "orders_pending_payment": 0}
        return Deps(allowed_tools=frozenset({"metrics_read"}), tools={"metrics_read": metrics}, settings=SETTINGS)


class PersistenceTests(CheckpointCase):
    async def test_workspace_isolation(self):
        from zovrena.agents.checkpoint import CheckpointNotFound
        saver = self.saver("ws_a")
        await run_workflow("product_research", RESEARCH, deps(FlakySearch()), saver=saver, thread_id="run_6")
        await self.persist(saver, "run_6")
        other = self.saver("ws_b")
        self.assertFalse(await other.hydrate("run_6"))
        with self.assertRaises(CheckpointNotFound):
            await run_workflow("product_research", None, deps(), saver=self.saver("ws_b"), thread_id="run_6", resume=True)

    async def test_latest_only_retention_and_idempotent_flush(self):
        saver = self.saver()
        await run_workflow("product_research", RESEARCH, deps(), saver=saver, thread_id="run_7")
        await self.persist(saver, "run_7")
        await self.persist(saver, "run_7")  # repeat flush is harmless
        self.assertEqual(self.count("langgraph_checkpoints", "run_7"), 1)

    async def test_flush_binds_only_d1_safe_scalars(self):
        saver = self.saver()
        await run_workflow("product_research", RESEARCH, deps(FlakySearch()), saver=saver, thread_id="run_8")
        statements = saver.flush_statements("run_8")
        self.assertTrue(statements)
        for sql, params in statements:
            for p in params:
                self.assertIn(type(p), (str, int, type(None)), (sql, type(p)))

    async def test_oversized_state_is_refused(self):
        from zovrena.agents.checkpoint import CheckpointTooLarge, D1CheckpointSaver
        saver = D1CheckpointSaver(self.db, "ws_a", max_bytes=200)
        await run_workflow("product_research", RESEARCH, deps(), saver=saver, thread_id="run_9")
        with self.assertRaises(CheckpointTooLarge):
            saver.flush_statements("run_9")

    async def test_saver_requires_workspace(self):
        from zovrena.agents.checkpoint import D1CheckpointSaver
        with self.assertRaises(ValueError):
            D1CheckpointSaver(self.db, "")


class AllWorkflowsWithCheckpointerTests(CheckpointCase):
    async def test_six_workflows_produce_identical_output_with_durable_checkpointer(self):
        async def catalog_read(pid):
            return {"id": pid, "title": "Tumbler", "short_description": "", "attributes": {"Bahan": "Stainless"},
                    "shipping_info": ""}

        async def readiness_read(pid):
            return {"eligible": False, "ready_for_approval": False, "blockers": ["price_missing"]}

        async def orders_read():
            return [{"id": "o1", "status": "shipped", "created_ts": 0, "tracking_number": None}]

        async def order_read(oid):
            return {"id": oid, "order_number": "ZV-1", "status": "paid"}

        async def metrics():
            return {"orders_total": 1, "products_published": 0, "pending_approvals": 2, "stale_offers": 0,
                    "orders_pending_payment": 0}

        tools = {"web_search": ok_search, "supplier_read": supplier_read, "catalog_read": catalog_read,
                 "readiness_read": readiness_read, "orders_read": orders_read, "order_read": order_read,
                 "metrics_read": metrics}
        inputs = {"product_research": RESEARCH, "listing_preparation": {"product_id": "p1"},
                  "supplier_evaluation": {"supplier_id": "s1", "checklist": {"identity_verified": True}},
                  "order_exception_analysis": {}, "support_reply_draft": {"order_id": "o1", "question": "kapan?"},
                  "performance_analysis": {}}
        for wf, payload in inputs.items():
            with self.subTest(wf=wf):
                d = lambda: Deps(allowed_tools=frozenset(tools), tools=tools, settings=SETTINGS)  # noqa: E731
                plain = await run_workflow(wf, payload, d())
                saver = self.saver()
                durable = await run_workflow(wf, payload, d(), saver=saver, thread_id=f"t_{wf}")
                self.assertNotEqual(durable["status"], "failed", durable["error"])
                self.assertEqual(plain["status"], durable["status"])
                self.assertEqual(plain["output"], durable["output"])
                await self.persist(saver, f"t_{wf}")
                self.assertEqual(self.count("langgraph_checkpoints", f"t_{wf}"), 1)


if __name__ == "__main__":
    unittest.main()
