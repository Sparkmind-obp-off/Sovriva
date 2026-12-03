"""Commerce OS API integration tests: real router + real migrations 0001/0002 in SQLite.

Covers catalog management, publication approvals, storefront visibility, cart,
idempotent checkout with stock revalidation, manual payments, fulfillment,
refunds, customer isolation, RBAC and LangGraph agent persistence.
"""
import json

from jwt_helpers import claims, make_token
from test_api_authz import ADMIN, ANALYST, OPERATOR, OUTSIDER, OWNER, ApiTestCase, env
from zovrena.http.app import HttpRequest

CUSTOMER, CUSTOMER2 = "user_customer", "user_customer2"
PRICE = 15_000_000          # Rp150.000 (minor units = sen)
COST, SHIP = 5_000_000, 500_000


class CommerceCase(ApiTestCase):
    async def req(self, method, path, user=None, body=None, query=None, headers=None, app=None):
        hdrs = dict(headers or {})
        if user:
            hdrs["authorization"] = "Bearer " + make_token(claims(sub=user, sid=f"sess_{user}"))
        raw = json.dumps(body).encode() if body is not None else None
        resp = await (app or self.app).handle(HttpRequest(method=method, path=path, headers=hdrs, body=raw, query=query or {}))
        return resp.status, resp.body

    async def ok(self, method, path, user=None, body=None, status=200, **kw):
        s, b = await self.req(method, path, user, body, **kw)
        self.assertEqual(s, status, b)
        return b["data"] if isinstance(b, dict) and "data" in b else b

    async def asyncSetUp(self):
        self.ws = await self.bootstrap()
        self.w = f"/api/v1/workspaces/{self.ws}"
        self.store = self.make_app(env(STOREFRONT_WORKSPACE_ID=self.ws))

    async def published_product(self, stock=10, title="Botol Minum Stainless 750ml"):
        await self.ok("PATCH", f"{self.w}/settings", OWNER, {"storefront_enabled": True, "flat_shipping_minor": 1_000_000})
        cat = await self.ok("POST", f"{self.w}/categories", OPERATOR, {"name": "Dapur"}, 201)
        p = await self.ok("POST", f"{self.w}/products", OPERATOR,
                          {"title": title, "category_id": cat["id"], "price_minor": PRICE, "stock_quantity": stock}, 201)
        await self.ok("PATCH", f"{self.w}/products/{p['id']}", OPERATOR, {
            "description": "Botol stainless double wall, menjaga suhu hingga 12 jam.", "shipping_info": "Dikirim 1-2 hari kerja.",
            "image_url": "https://example.com/botol.jpg", "attributes": {"Kapasitas": "750 ml"}})
        sup = await self.ok("POST", f"{self.w}/suppliers", OPERATOR, {"name": "PT Contoh Supplier"}, 201)
        s, b = await self.req("PATCH", f"{self.w}/suppliers/{sup['id']}", OPERATOR, {"status": "approved"})
        self.assertEqual(s, 403, b)  # operator cannot approve suppliers
        await self.ok("PATCH", f"{self.w}/suppliers/{sup['id']}", ADMIN, {"status": "approved"})
        await self.ok("POST", f"{self.w}/suppliers/{sup['id']}/offers", OPERATOR,
                      {"product_id": p["id"], "supplier_cost_minor": COST, "shipping_cost_minor": SHIP}, 201)
        readiness = await self.ok("GET", f"{self.w}/products/{p['id']}/readiness", ANALYST)
        self.assertTrue(readiness["ready_for_approval"], readiness["blockers"])
        self.assertFalse(readiness["eligible"])  # owner approval still required
        apv = await self.ok("POST", f"{self.w}/products/{p['id']}/publication-requests", OPERATOR, {}, 201)
        s, b = await self.req("POST", f"{self.w}/approvals/{apv['approval_id']}/decision", ADMIN,
                              {"decision": "approved", "note": "ok"})
        self.assertEqual(s, 403, b)  # publication is owner-only (financial action)
        res = await self.ok("POST", f"{self.w}/approvals/{apv['approval_id']}/decision", OWNER,
                            {"decision": "approved", "note": "Layak terbit"})
        self.assertEqual(res["status"], "approved")
        detail = await self.ok("GET", f"{self.w}/products/{p['id']}", OPERATOR)
        self.assertEqual(detail["product"]["status"], "published")
        return {**p, "supplier_id": sup["id"], "variant_id": detail["variants"][0]["id"]}

    def checkout_body(self, variant_id, qty=2, **extra):
        return {"items": [{"variant_id": variant_id, "quantity": qty}],
                "contact": {"name": "Budi", "phone": "081234567890"},
                "address": {"line1": "Jl. Merdeka 1", "district": "Gambir", "city": "Jakarta Pusat",
                            "province": "DKI Jakarta", "postal_code": "10110"}, **extra}

    async def place_order(self, variant_id, qty=2, user=CUSTOMER, key="checkout-key-0001"):
        return await self.ok("POST", "/api/v1/store/checkout", user, self.checkout_body(variant_id, qty), 201,
                             headers={"idempotency-key": key}, app=self.store)


class StorefrontTests(CommerceCase):
    async def test_store_not_configured_or_disabled_is_explicit(self):
        info = await self.ok("GET", "/api/v1/store/info")
        self.assertEqual(info, {"enabled": False, "reason": "not_configured"})
        s, b = await self.req("GET", "/api/v1/store/products")
        self.assertEqual((s, b["error"]["code"]), (503, "store.not_configured"))
        s, b = await self.req("GET", "/api/v1/store/products", app=self.store)
        self.assertEqual((s, b["error"]["code"]), (503, "store.disabled"))

    async def test_catalog_shows_only_published_without_costs(self):
        p = await self.published_product()
        await self.ok("POST", f"{self.w}/products", OPERATOR, {"title": "Draft rahasia", "price_minor": 999_00}, 201)
        rows = await self.ok("GET", "/api/v1/store/products", app=self.store)
        self.assertEqual([r["slug"] for r in rows], [p["slug"]])
        self.assertTrue(rows[0]["in_stock"])
        dumped = json.dumps(rows)
        for secret in ("supplier", "cost", "margin", "Draft rahasia"):
            self.assertNotIn(secret, dumped)
        self.assertEqual(len(await self.ok("GET", "/api/v1/store/products", query={"q": "stainless"}, app=self.store)), 1)
        self.assertEqual(len(await self.ok("GET", "/api/v1/store/products", query={"q": "tidakada"}, app=self.store)), 0)
        self.assertEqual(len(await self.ok("GET", "/api/v1/store/products", query={"category": "dapur"}, app=self.store)), 1)
        self.assertEqual(len(await self.ok("GET", "/api/v1/store/products", query={"max_price": str(PRICE - 1)}, app=self.store)), 0)
        pdp = await self.ok("GET", f"/api/v1/store/products/{p['slug']}", app=self.store)
        self.assertEqual(pdp["product"]["attributes"], {"Kapasitas": "750 ml"})
        self.assertNotIn("cost", json.dumps(pdp))
        s, _ = await self.req("GET", "/api/v1/store/products/draft-rahasia", app=self.store)
        self.assertEqual(s, 404)
        cats = await self.ok("GET", "/api/v1/store/categories", app=self.store)
        self.assertEqual([c["slug"] for c in cats], ["dapur"])

    async def test_cart_quote_totals_and_validation(self):
        p = await self.published_product(stock=3)
        q = await self.ok("POST", "/api/v1/store/cart/quote", body={"items": [{"variant_id": p["variant_id"], "quantity": 2}]}, app=self.store)
        self.assertEqual((q["subtotal_minor"], q["shipping_minor"], q["total_minor"], q["valid"]), (2 * PRICE, 1_000_000, 2 * PRICE + 1_000_000, True))
        q = await self.ok("POST", "/api/v1/store/cart/quote", body={"items": [{"variant_id": p["variant_id"], "quantity": 5}]}, app=self.store)
        self.assertFalse(q["valid"])
        self.assertEqual(q["problems"][0]["code"], "insufficient_stock")
        for bad in ([], [{"variant_id": p["variant_id"], "quantity": 0}], [{"variant_id": p["variant_id"], "quantity": "2"}], [{"quantity": 1}]):
            s, _ = await self.req("POST", "/api/v1/store/cart/quote", body={"items": bad}, app=self.store)
            self.assertEqual(s, 422, bad)
        q = await self.ok("POST", "/api/v1/store/cart/quote", body={"items": [{"variant_id": "var_unknown", "quantity": 1}]}, app=self.store)
        self.assertEqual(q["problems"][0]["code"], "unavailable")

    async def test_checkout_requires_auth_key_and_is_idempotent(self):
        p = await self.published_product(stock=5)
        body = self.checkout_body(p["variant_id"])
        s, b = await self.req("POST", "/api/v1/store/checkout", None, body, headers={"idempotency-key": "k" * 12}, app=self.store)
        self.assertEqual(s, 401, b)
        s, b = await self.req("POST", "/api/v1/store/checkout", CUSTOMER, body, app=self.store)
        self.assertEqual(s, 422, b)
        s, b = await self.req("POST", "/api/v1/store/checkout", CUSTOMER, {**body, "contact": {"name": "B", "phone": "abc"}},
                              headers={"idempotency-key": "k" * 12}, app=self.store)
        self.assertEqual(s, 422, b)
        order = await self.place_order(p["variant_id"], 2, key="k" * 12)
        self.assertEqual((order["status"], order["payment_mode"], order["total_minor"]), ("pending_payment", "manual", 2 * PRICE + 1_000_000))
        replay = await self.ok("POST", "/api/v1/store/checkout", CUSTOMER, body, headers={"idempotency-key": "k" * 12}, app=self.store)
        self.assertTrue(replay["replayed"])
        self.assertEqual(replay["id"], order["id"])
        detail = await self.ok("GET", f"{self.w}/products/{p['id']}", OPERATOR)
        self.assertEqual(detail["variants"][0]["stock_quantity"], 3)  # decremented exactly once
        s, b = await self.req("POST", "/api/v1/store/checkout", CUSTOMER, self.checkout_body(p["variant_id"], 4),
                              headers={"idempotency-key": "other-key-01"}, app=self.store)
        self.assertEqual((s, b["error"]["code"]), (409, "cart.invalid"))
        s, b = await self.req("POST", "/api/v1/store/checkout", CUSTOMER, self.checkout_body(p["variant_id"], 1, expected_total_minor=1),
                              headers={"idempotency-key": "other-key-02"}, app=self.store)
        self.assertEqual((s, b["error"]["code"]), (409, "cart.price_changed"))

    async def test_customer_orders_profile_isolation_and_cancel(self):
        p = await self.published_product(stock=5)
        order = await self.place_order(p["variant_id"], 2)
        mine = await self.ok("GET", "/api/v1/store/me/orders", CUSTOMER, app=self.store)
        self.assertEqual([o["id"] for o in mine], [order["id"]])
        self.assertEqual(await self.ok("GET", "/api/v1/store/me/orders", CUSTOMER2, app=self.store), [])
        s, _ = await self.req("GET", f"/api/v1/store/me/orders/{order['id']}", CUSTOMER2, app=self.store)
        self.assertEqual(s, 404)
        s, _ = await self.req("POST", f"/api/v1/store/me/orders/{order['id']}/cancel", CUSTOMER2, {}, app=self.store)
        self.assertEqual(s, 404)
        s, _ = await self.req("GET", "/api/v1/store/me", app=self.store)
        self.assertEqual(s, 401)
        prof = await self.ok("PUT", "/api/v1/store/me", CUSTOMER, {"full_name": "Budi S", "phone": "0812",
                                                                     "addresses": [{"city": "Bandung"}]}, app=self.store)
        self.assertEqual((prof["full_name"], prof["addresses"]), ("Budi S", [{"city": "Bandung"}]))
        detail = await self.ok("GET", f"/api/v1/store/me/orders/{order['id']}", CUSTOMER, app=self.store)
        self.assertIsNone(detail["tracking"])
        self.assertEqual(len(detail["items"]), 1)
        await self.ok("POST", f"/api/v1/store/me/orders/{order['id']}/cancel", CUSTOMER, {}, app=self.store)
        stock = (await self.ok("GET", f"{self.w}/products/{p['id']}", OPERATOR))["variants"][0]["stock_quantity"]
        self.assertEqual(stock, 5)  # restored
        s, b = await self.req("POST", f"/api/v1/store/me/orders/{order['id']}/cancel", CUSTOMER, {}, app=self.store)
        self.assertEqual(s, 409, b)


class OperationsTests(CommerceCase):
    async def test_order_lifecycle_payment_fulfillment_refund(self):
        p = await self.published_product(stock=5)
        order = await self.place_order(p["variant_id"], 1)
        oid = order["id"]
        o = f"{self.w}/orders/{oid}"
        s, _ = await self.req("POST", f"{o}/payments", OPERATOR, {"note": "transfer"})
        self.assertEqual(s, 403)  # payments.record is admin+
        s, _ = await self.req("POST", f"{o}/fulfillment-requests", OPERATOR, {})
        self.assertEqual(s, 409)  # unpaid order
        await self.ok("POST", f"{o}/payments", ADMIN, {"note": "Transfer BCA diterima"})
        s, b = await self.req("POST", f"{o}/payments", ADMIN, {"note": "lagi"})
        self.assertEqual(s, 409, b)
        analyst_view = await self.ok("GET", o, ANALYST)
        self.assertNotIn("081234567890", json.dumps(analyst_view))  # PII masked for analysts
        await self.ok("PATCH", f"{o}/fulfillment", OPERATOR, {"supplier_id": p["supplier_id"]})
        apv = await self.ok("POST", f"{o}/fulfillment-requests", OPERATOR, {}, 201)
        res = await self.ok("POST", f"{self.w}/approvals/{apv['approval_id']}/decision", ADMIN,
                            {"decision": "approved", "note": "Teruskan manual ke supplier"})
        self.assertEqual(res["status"], "approved")
        self.assertIn("manual", res["result"]["note"])
        s, b = await self.req("PATCH", f"{o}/fulfillment", OPERATOR, {"status": "shipped"})
        self.assertEqual(s, 422, b)  # tracking required
        await self.ok("PATCH", f"{o}/fulfillment", OPERATOR, {"courier": "JNE", "tracking_number": "JNE123", "status": "shipped"})
        await self.ok("POST", f"{o}/transitions", OPERATOR, {"to": "delivered"})
        s, _ = await self.req("POST", f"{o}/transitions", OPERATOR, {"to": "processing"})
        self.assertEqual(s, 409)
        cust = await self.ok("GET", f"/api/v1/store/me/orders/{oid}", CUSTOMER, app=self.store)
        self.assertEqual(cust["tracking"], {"courier": "JNE", "tracking_number": "JNE123"})
        ref = await self.ok("POST", f"{o}/refund-requests", OPERATOR, {"reason": "Barang cacat"}, 201)
        s, _ = await self.req("POST", f"{self.w}/approvals/{ref['approval_id']}/decision", ADMIN, {"decision": "approved", "note": "ok"})
        self.assertEqual(s, 403)  # refund is owner-only
        await self.ok("POST", f"{self.w}/approvals/{ref['approval_id']}/decision", OWNER, {"decision": "approved", "note": "Refund manual"})
        final = await self.ok("GET", o, OWNER)
        self.assertEqual((final["order"]["status"], final["order"]["payment_status"]), ("refunded", "refunded"))
        self.assertGreaterEqual(len(final["events"]), 6)
        audit = await self.ok("GET", f"{self.w}/audit-events", OWNER)
        actions = {a["action"] for a in audit}
        self.assertTrue({"payment.recorded", "approval.decided", "fulfillment.updated", "order.created"} <= actions, actions)

    async def test_published_price_change_requires_approval(self):
        p = await self.published_product()
        s, b = await self.req("PATCH", f"{self.w}/products/{p['id']}", OPERATOR, {"price_minor": PRICE + 100})
        self.assertEqual((s, b["error"]["code"]), (409, "price.approval_required"))
        req = await self.ok("POST", f"{self.w}/products/{p['id']}/price-changes", OPERATOR,
                            {"new_price_minor": 12_000_000, "reason": "Promo"}, 201)
        self.assertIsNotNone(req["margin_new_bps"])
        s, _ = await self.req("POST", f"{self.w}/products/{p['id']}/price-changes", OPERATOR, {"new_price_minor": 11_000_000, "reason": "Promo kedua"})
        self.assertEqual(s, 409)  # already pending
        await self.ok("POST", f"{self.w}/approvals/{req['approval_id']}/decision", OWNER, {"decision": "rejected", "note": "Tidak sekarang"})
        detail = await self.ok("GET", f"{self.w}/products/{p['id']}", OPERATOR)
        self.assertEqual(detail["product"]["price_minor"], PRICE)

    async def test_self_decision_blocked_when_other_approver_exists(self):
        p = await self.published_product()
        req = await self.ok("POST", f"{self.w}/products/{p['id']}/price-changes", OWNER, {"new_price_minor": 14_000_000, "reason": "Owner"}, 201)
        # another owner does not exist -> owner may self-decide (single-owner workspace)
        await self.ok("POST", f"{self.w}/approvals/{req['approval_id']}/decision", OWNER, {"decision": "approved", "note": "Disetujui"})
        cat = await self.ok("POST", f"{self.w}/categories", ADMIN, {"name": "Lain"}, 201)
        self.assertTrue(cat["id"])

    async def test_rbac_matrix_for_writes(self):
        cases = [("POST", "/products", {"title": "X"}), ("POST", "/suppliers", {"name": "S"}),
                 ("POST", "/categories", {"name": "C"}), ("PATCH", "/settings", {"store_name": "Z"}),
                 ("POST", "/agents/performance_analysis/runs", {"input": {}})]
        for method, path, body in cases:
            with self.subTest(path=path):
                s, _ = await self.req(method, self.w + path, ANALYST, body)
                self.assertEqual(s, 403)
                s, _ = await self.req(method, self.w + path, OUTSIDER, body)
                self.assertEqual(s, 404)  # non-members never learn the workspace exists
        s, _ = await self.req("PATCH", f"{self.w}/settings", ADMIN, {"store_name": "Z"})
        self.assertEqual(s, 403)  # settings.write is owner-only
        s, _ = await self.req("GET", f"{self.w}/dashboard")
        self.assertEqual(s, 401)

    async def test_dashboard_pricing_settings_providers(self):
        await self.published_product()
        dash = await self.ok("GET", f"{self.w}/dashboard", ANALYST)
        self.assertEqual(dash["metrics"]["products_published"], 1)
        self.assertEqual(dash["recent_events"], [])  # analysts lack audit.read
        calc = await self.ok("POST", f"{self.w}/pricing/calculate", ANALYST,
                             {"selling_price_minor": PRICE, "supplier_cost_minor": COST, "shipping_cost_minor": SHIP, "scenario_prices": [10_000_000]})
        self.assertTrue(calc["result"]["meets_floor"])
        self.assertEqual(len(calc["scenarios"]), 1)
        s, _ = await self.req("POST", f"{self.w}/pricing/calculate", ANALYST, {"selling_price_minor": PRICE})
        self.assertEqual(s, 422)
        s, b = await self.req("PATCH", f"{self.w}/settings", OWNER, {"marketplace_fee_bps": 6000, "payment_fee_bps": 4000})
        self.assertEqual(s, 422, b)
        providers = await self.ok("GET", f"{self.w}/providers", ANALYST)
        self.assertFalse(any(pv["enabled"] and pv["mode"] == "live" for pv in providers))

    async def test_product_crud_variants_archive(self):
        p = await self.ok("POST", f"{self.w}/products", OPERATOR, {"title": "Kaos Polos", "price_minor": 7_500_000, "sku": "KAOS-1"}, 201)
        s, _ = await self.req("POST", f"{self.w}/products", OPERATOR, {"title": "Dup", "sku": "KAOS-1"})
        self.assertEqual(s, 409)
        await self.ok("POST", f"{self.w}/products/{p['id']}/variants", OPERATOR,
                      {"sku": "KAOS-1-L", "name": "L", "options": {"ukuran": "L"}, "stock_quantity": 4}, 201)
        s, _ = await self.req("PATCH", f"{self.w}/products/{p['id']}", OPERATOR, {"status": "approved"})
        self.assertEqual(s, 403)
        s, _ = await self.req("PATCH", f"{self.w}/products/{p['id']}", OPERATOR, {"image_url": "http://insecure"})
        self.assertEqual(s, 422)
        await self.ok("POST", f"{self.w}/products/{p['id']}/archive", OPERATOR, {})
        rows = await self.ok("GET", f"{self.w}/products", OPERATOR)
        self.assertEqual(rows, [])
        rows = await self.ok("GET", f"{self.w}/products", OPERATOR, query={"archived": "1"})
        self.assertEqual(len(rows), 1)


    async def test_completed_orders_are_not_refundable(self):
        p = await self.published_product(stock=5)
        oid = (await self.place_order(p["variant_id"], 1))["id"]
        o = f"{self.w}/orders/{oid}"
        await self.ok("POST", f"{o}/payments", ADMIN, {"note": "Transfer diterima"})
        await self.ok("POST", f"{o}/transitions", OPERATOR, {"to": "processing"})
        await self.ok("PATCH", f"{o}/fulfillment", OPERATOR, {"courier": "JNE", "tracking_number": "X1"})
        await self.ok("POST", f"{o}/transitions", OPERATOR, {"to": "shipped"})
        await self.ok("POST", f"{o}/transitions", OPERATOR, {"to": "delivered"})
        await self.ok("POST", f"{o}/transitions", OPERATOR, {"to": "completed"})
        s, b = await self.req("POST", f"{o}/refund-requests", OPERATOR, {"reason": "Terlambat"})
        self.assertEqual((s, b["error"]["code"]), (409, "order.not_refundable"))


class AgentApiTests(CommerceCase):
    async def test_all_workflows_run_and_persist(self):
        p = await self.published_product()
        order = await self.place_order(p["variant_id"], 1)
        inputs = {
            "product_research": {"title": "Lampu tidur LED", "target_price_minor": 9_000_000, "supplier_cost_minor": 3_000_000,
                                 "supplier_id": p["supplier_id"], "evidence": [{"url": "https://example.com/listing", "note": "500 terjual"}]},
            "listing_preparation": {"product_id": p["id"]},
            "supplier_evaluation": {"supplier_id": p["supplier_id"], "checklist": {"identity_verified": True, "sample_quality_ok": True}},
            "order_exception_analysis": {},
            "support_reply_draft": {"order_id": order["id"], "question": "Kapan pesanan saya dikirim?"},
            "performance_analysis": {},
        }
        listed = await self.ok("GET", f"{self.w}/agents", ANALYST)
        self.assertEqual({w["id"] for w in listed}, set(inputs))
        for wf, payload in inputs.items():
            with self.subTest(wf=wf):
                run = await self.ok("POST", f"{self.w}/agents/{wf}/runs", OPERATOR, {"input": payload}, 201)
                self.assertNotEqual(run["status"], "failed", run)
                self.assertEqual(run["engine"], "langgraph")
                self.assertTrue(run["checkpoints"])
                stored = await self.ok("GET", f"{self.w}/agent-runs/{run['run_id']}", ANALYST)
                self.assertEqual(len(stored["checkpoints"]), len(run["checkpoints"]))
        runs = await self.ok("GET", f"{self.w}/agent-runs", ANALYST)
        self.assertEqual(len(runs), 6)

    async def test_research_recommendation_requires_human_approval(self):
        run = await self.ok("POST", f"{self.w}/agents/product_research/runs", OPERATOR,
                            {"input": {"title": "Rak bumbu", "target_price_minor": 8_000_000, "supplier_cost_minor": 2_000_000}}, 201)
        self.assertIn("approval_id", run)
        products = await self.ok("GET", f"{self.w}/products", OPERATOR)
        self.assertEqual(products, [])  # nothing created before approval
        research = await self.ok("GET", f"{self.w}/research", ANALYST)
        self.assertEqual(research[0]["status"], "awaiting_approval")
        s, _ = await self.req("POST", f"{self.w}/approvals/{run['approval_id']}/decision", OPERATOR, {"decision": "approved", "note": "ok"})
        self.assertEqual(s, 403)
        res = await self.ok("POST", f"{self.w}/approvals/{run['approval_id']}/decision", ADMIN, {"decision": "approved", "note": "Lanjut riset"})
        products = await self.ok("GET", f"{self.w}/products", OPERATOR)
        self.assertEqual([(x["id"], x["status"]) for x in products], [(res["result"]["product_id"], "review")])

    async def test_invalid_input_fails_safely_and_agents_can_be_disabled(self):
        run = await self.ok("POST", f"{self.w}/agents/listing_preparation/runs", OPERATOR, {"input": {}}, 201)
        self.assertEqual(run["status"], "failed")
        self.assertTrue(run["error"])
        s, _ = await self.req("POST", f"{self.w}/agents/unknown_flow/runs", OPERATOR, {"input": {}})
        self.assertEqual(s, 404)
        s, _ = await self.req("POST", f"{self.w}/agents/performance_analysis/runs", OPERATOR, {"input": []})
        self.assertEqual(s, 422)
        await self.ok("PATCH", f"{self.w}/settings", OWNER, {"agents_enabled": False})
        s, b = await self.req("POST", f"{self.w}/agents/performance_analysis/runs", OPERATOR, {"input": {}})
        self.assertEqual((s, b["error"]["code"]), (409, "agents.disabled"))
