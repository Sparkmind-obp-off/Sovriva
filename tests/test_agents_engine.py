"""LangGraph workflow engine: execution, checkpoints, tool permissions, failures."""
import unittest

from zovrena.agents.engine import ENGINE, WORKFLOWS, Deps, run_workflow

SETTINGS = {"margin_floor_bps": 2000, "marketplace_fee_bps": 800, "payment_fee_bps": 70,
            "return_reserve_bps": 300, "freshness_hours": 72}


async def mock_search(keyword):
    return {"provider_id": "mock_search", "mode": "mock", "hypotheses": [f"Permintaan '{keyword}' perlu divalidasi."]}


async def supplier_read(sid):
    return {"id": sid, "name": "Supplier Uji", "status": "approved", "reliability_score": 80} if sid == "sup_1" else None


def deps(tools=None, allowed=None):
    tools = tools or {"web_search": mock_search, "supplier_read": supplier_read}
    return Deps(allowed_tools=frozenset(allowed if allowed is not None else tools), tools=tools, settings=SETTINGS)


RESEARCH = {"title": "Botol stainless 750 ml", "target_price_minor": 120000, "supplier_cost_minor": 55000,
            "shipping_cost_minor": 5000, "supplier_id": "sup_1",
            "ratings": {"demand_signal": 80, "competition_pressure": 30, "margin_potential": 80,
                        "shipping_risk": 20, "return_risk": 20},
            "evidence": [{"url": "https://example.com/a", "note": "listing"}, {"url": "https://example.com/b"},
                         {"url": "javascript:alert(1)"}]}


class EngineTests(unittest.IsolatedAsyncioTestCase):
    def test_registry_describes_all_workflows(self):
        self.assertEqual(set(WORKFLOWS), {"product_research", "listing_preparation", "supplier_evaluation",
                                          "order_exception_analysis", "support_reply_draft", "performance_analysis"})
        for wf in WORKFLOWS.values():
            d = wf.describe()
            self.assertEqual(d["engine"], ENGINE)
            self.assertTrue(d["purpose"] and d["nodes"] and d["approval_policy"])

    async def test_product_research_end_to_end(self):
        r = await run_workflow("product_research", RESEARCH, deps())
        self.assertEqual(r["status"], "awaiting_approval")
        out = r["output"]
        self.assertEqual(len(out["verified_evidence"]), 2)
        self.assertTrue(all(h["label"].startswith("HYPOTHESIS") for h in out["hypotheses"]))
        self.assertEqual(out["recommendation"]["decision"], "approve_candidate")
        self.assertTrue(out["margin"]["meets_floor"])
        self.assertTrue(out["supplier"]["approved"])
        self.assertEqual([c["node"] for c in r["checkpoints"]],
                         ["validate_input", "collect_evidence", "score_opportunity", "analyze_margin",
                          "evaluate_supplier", "recommend"])
        self.assertEqual(r["tools"][0]["tool"], "web_search")

    async def test_research_is_deterministic(self):
        a = await run_workflow("product_research", RESEARCH, deps())
        b = await run_workflow("product_research", RESEARCH, deps())
        self.assertEqual(a["output"]["score"], b["output"]["score"])
        self.assertEqual(a["output"]["margin"], b["output"]["margin"])

    async def test_low_margin_blocks_recommendation(self):
        r = await run_workflow("product_research", {**RESEARCH, "target_price_minor": 62000}, deps())
        self.assertIn("margin_below_floor", r["output"]["recommendation"]["blockers"])
        self.assertNotEqual(r["output"]["recommendation"]["decision"], "approve_candidate")

    async def test_invalid_input_fails_without_running_later_nodes(self):
        r = await run_workflow("product_research", {"title": ""}, deps())
        self.assertEqual(r["status"], "failed")
        self.assertEqual(r["error"], "title_required")
        self.assertEqual(len(r["checkpoints"]), 1)

    async def test_wrongly_typed_optional_fields_are_terminal_input_errors(self):
        # Found by the Pyodide E2E: these used to raise TypeError/AttributeError (node_failed:*).
        cases = {"keyword": ({"keyword": 5}, "keyword_invalid"), "category": ({"category": ["x"]}, "category_invalid"),
                 "note": ({"evidence": [{"url": "https://example.com/a", "note": 123}]}, "evidence_invalid"),
                 "supplier_id": ({"supplier_id": 7}, "supplier_id_invalid"), "ratings": ({"ratings": [1]}, "ratings_invalid")}
        for name, (extra, code) in cases.items():
            with self.subTest(name):
                r = await run_workflow("product_research", {**RESEARCH, **extra}, deps())
                self.assertEqual((r["status"], r["error"]), ("failed", code))

    async def test_undeclared_tool_is_denied(self):
        r = await run_workflow("product_research", RESEARCH, deps(allowed=["supplier_read"]))
        self.assertEqual(r["status"], "failed")
        self.assertEqual(r["error"], "tool_not_permitted:web_search")

    async def test_provider_failure_is_contained(self):
        async def broken(_):
            raise RuntimeError("provider down")
        r = await run_workflow("product_research", RESEARCH, deps({"web_search": broken, "supplier_read": supplier_read}))
        self.assertEqual(r["status"], "failed")
        self.assertEqual(r["error"], "node_failed:collect_evidence")
        self.assertFalse(r["tools"][0]["ok"])

    async def test_supplier_evaluation(self):
        checklist = {"identity_verified": True, "sample_quality_ok": True, "return_terms_ok": True,
                     "shipping_test_ok": True}
        r = await run_workflow("supplier_evaluation", {"supplier_id": "sup_1", "checklist": checklist}, deps())
        self.assertEqual(r["output"]["evaluation"]["score"], 75)
        self.assertTrue(r["output"]["evaluation"]["qualified"])
        self.assertEqual(r["status"], "awaiting_approval")

    async def test_listing_flags_unverified_claims(self):
        async def catalog_read(pid):
            return {"id": pid, "title": "Tumbler terbaik nomor 1", "short_description": "", "attributes": {"Bahan": "Stainless"},
                    "shipping_info": ""}
        async def readiness_read(pid):
            return {"eligible": False, "blockers": ["price_missing"]}
        r = await run_workflow("listing_preparation", {"product_id": "p1"},
                               deps({"catalog_read": catalog_read, "readiness_read": readiness_read}))
        self.assertIn("terbaik", r["output"]["claim_check"]["unverified_claims"])
        self.assertFalse(r["output"]["claim_check"]["passed"])


if __name__ == "__main__":
    unittest.main()
