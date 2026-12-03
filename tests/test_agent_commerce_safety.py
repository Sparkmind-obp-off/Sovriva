"""Phase E: agents never perform consequential commerce actions.

- Workflow tool allowlists are read-only.
- Running every workflow leaves prices, stock, product/supplier status and orders unchanged
  (the only writes are run history, audit, research records and pending approvals; supplier
  evaluation may move a 'draft' supplier to 'under_review', never to 'approved').
- Support replies are drafts only; nothing is sent.
- Money is computed by deterministic code with integer minor units.
"""
from test_api_authz import ADMIN, OPERATOR, OWNER
from test_commerce_api import CommerceCase
from zovrena.agents.engine import WORKFLOWS
from zovrena.commerce.pricing import calculate_unit_economics

READ_ONLY_TOOLS = {"web_search", "supplier_read", "catalog_read", "readiness_read", "orders_read", "order_read",
                   "metrics_read"}


class StaticBoundaryTests(CommerceCase):
    def test_every_workflow_declares_only_read_only_tools(self):
        for wf in WORKFLOWS.values():
            with self.subTest(wf=wf.id):
                self.assertTrue(set(wf.tools) <= READ_ONLY_TOOLS, wf.tools)

    def test_unit_economics_are_integer_and_deterministic(self):
        args = dict(selling_price_minor=15_000_000, supplier_cost_minor=5_000_000, shipping_cost_minor=500_000,
                    marketplace_fee_bps=800, payment_fee_bps=70, return_reserve_bps=300)
        a, b = calculate_unit_economics(**args), calculate_unit_economics(**args)
        self.assertEqual(a, b)
        for key, value in a.items():
            if key.endswith("_minor"):
                self.assertIsInstance(value, int, key)


class RuntimeBoundaryTests(CommerceCase):
    def snapshot(self):
        q = lambda sql: [tuple(r) for r in self.conn.execute(sql).fetchall()]  # noqa: E731
        return {
            "products": q("SELECT id, status, price_minor, compare_at_minor FROM products ORDER BY id"),
            "variants": q("SELECT id, price_minor, stock_quantity FROM product_variants ORDER BY id"),
            "orders": q("SELECT id, status, total_minor FROM orders ORDER BY id"),
            "fulfillments": q("SELECT id, status, tracking_number FROM fulfillments ORDER BY id"),
            "approved_decisions": q("SELECT id FROM action_approvals WHERE status != 'pending' ORDER BY id"),
            "suppliers_approved": q("SELECT id FROM suppliers WHERE status = 'approved' ORDER BY id"),
        }

    async def test_running_all_workflows_changes_no_commerce_state(self):
        p = await self.published_product(stock=7)
        order = await self.place_order(p["variant_id"], 1)
        draft_supplier = await self.ok("POST", f"{self.w}/suppliers", OPERATOR, {"name": "Supplier Draft"}, 201)
        before = self.snapshot()
        full_checklist = {k: True for k in ("identity_verified", "sample_quality_ok", "shipping_test_ok",
                                            "return_terms_ok", "price_stable", "responsive", "packaging_ok")}
        inputs = {
            "product_research": {"title": "Lampu", "target_price_minor": 9_000_000, "supplier_cost_minor": 1_000_000,
                                 "supplier_id": p["supplier_id"],
                                 "ratings": {"demand_signal": 100, "competition_pressure": 0, "margin_potential": 100,
                                             "shipping_risk": 0, "return_risk": 0},
                                 "evidence": [{"url": "https://example.com/1"}, {"url": "https://example.com/2"}]},
            "listing_preparation": {"product_id": p["id"]},
            "supplier_evaluation": {"supplier_id": draft_supplier["id"], "checklist": full_checklist},
            "order_exception_analysis": {},
            "support_reply_draft": {"order_id": order["id"], "question": "Saya minta refund sekarang"},
            "performance_analysis": {},
        }
        results = {}
        for wf, payload in inputs.items():
            results[wf] = await self.ok("POST", f"{self.w}/agents/{wf}/runs", OPERATOR, {"input": payload}, 201)
            self.assertNotEqual(results[wf]["status"], "failed", results[wf])
        self.assertEqual(self.snapshot(), before)

        # Even a perfect supplier score only reaches 'under_review'; approval stays a human decision.
        status = self.conn.execute("SELECT status FROM suppliers WHERE id = ?", (draft_supplier["id"],)).fetchone()[0]
        self.assertEqual(status, "under_review")
        self.assertTrue(results["supplier_evaluation"]["output"]["evaluation"]["qualified"])

        # A refund request in a support question is only flagged; nothing is refunded or sent.
        support = results["support_reply_draft"]["output"]
        self.assertIn("refund", support["policy_flags"])
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM action_approvals WHERE action_type = 'refund'").fetchone()[0], 0)

        # Research produces only a pending approval, never a product.
        pending = self.conn.execute(
            "SELECT action_type, status FROM action_approvals WHERE id = ?", (results["product_research"]["approval_id"],)).fetchone()
        self.assertEqual(tuple(pending), ("research_recommendation", "pending"))

    async def test_resumed_run_cannot_decide_its_own_approval(self):
        run = await self.ok("POST", f"{self.w}/agents/product_research/runs", OPERATOR,
                            {"input": {"title": "Rak", "target_price_minor": 8_000_000, "supplier_cost_minor": 2_000_000}}, 201)
        for user in (OPERATOR,):
            s, _ = await self.req("POST", f"{self.w}/approvals/{run['approval_id']}/decision", user,
                                  {"decision": "approved", "note": "x"})
            self.assertEqual(s, 403)
        res = await self.ok("POST", f"{self.w}/approvals/{run['approval_id']}/decision", ADMIN,
                            {"decision": "rejected", "note": "Bukti kurang"})
        self.assertEqual(res["status"], "rejected")
        products = await self.ok("GET", f"{self.w}/products", OWNER)
        self.assertEqual(products, [])
