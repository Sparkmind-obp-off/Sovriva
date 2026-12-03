import unittest

from zovrena.commerce.orders import can_transition, restores_stock
from zovrena.commerce.pricing import calculate_unit_economics, compute_cart, price_scenarios
from zovrena.commerce.suppliers import score_supplier


class UnitEconomicsTests(unittest.TestCase):
    def test_full_breakdown_is_exact(self):
        r = calculate_unit_economics(selling_price_minor=100000, supplier_cost_minor=55000, shipping_cost_minor=5000,
                                     packaging_cost_minor=2000, discount_minor=10000, marketplace_fee_bps=800,
                                     payment_fee_bps=70, return_reserve_bps=300, fixed_costs_minor=500000)
        self.assertEqual(r["net_revenue_minor"], 90000)
        self.assertEqual(r["marketplace_fee_minor"], 7200)
        self.assertEqual(r["payment_fee_minor"], 630)
        self.assertEqual(r["return_reserve_minor"], 2700)
        self.assertEqual(r["variable_costs_minor"], 72530)
        self.assertEqual(r["contribution_minor"], 17470)
        self.assertEqual(r["contribution_margin_bps"], 1941)
        self.assertEqual(r["gross_profit_minor"], 35000)
        self.assertEqual(r["breakeven_units"], 29)
        # break-even: 62000 / (1 - 0.117) = 70215.17 -> ceil 70216 + discount
        self.assertEqual(r["breakeven_price_minor"], 80216)
        self.assertTrue(r["profitable"])

    def test_breakeven_price_yields_non_negative_contribution(self):
        base = dict(supplier_cost_minor=61000, shipping_cost_minor=4000, marketplace_fee_bps=950, payment_fee_bps=70)
        be = calculate_unit_economics(selling_price_minor=100000, **base)["breakeven_price_minor"]
        self.assertGreaterEqual(calculate_unit_economics(selling_price_minor=be, **base)["contribution_minor"], 0)
        self.assertLess(calculate_unit_economics(selling_price_minor=be - 2, **base)["contribution_minor"], 0)

    def test_loss_has_no_breakeven_units(self):
        r = calculate_unit_economics(selling_price_minor=10000, supplier_cost_minor=12000, fixed_costs_minor=1000)
        self.assertFalse(r["profitable"])
        self.assertIsNone(r["breakeven_units"])

    def test_invalid_inputs_rejected(self):
        bad = [dict(selling_price_minor=0, supplier_cost_minor=1), dict(selling_price_minor=1.5, supplier_cost_minor=1),
               dict(selling_price_minor=100, supplier_cost_minor=-1), dict(selling_price_minor=100, supplier_cost_minor=1, discount_minor=101),
               dict(selling_price_minor=100, supplier_cost_minor=1, marketplace_fee_bps=6000, payment_fee_bps=4000),
               dict(selling_price_minor=True, supplier_cost_minor=1)]
        for kwargs in bad:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                calculate_unit_economics(**kwargs)

    def test_scenarios(self):
        rows = price_scenarios({"supplier_cost_minor": 50000}, [40000, 60000])
        self.assertEqual([r["profitable"] for r in rows], [False, True])


class CartTests(unittest.TestCase):
    def test_totals_and_free_shipping(self):
        cart = compute_cart([{"unit_price_minor": 25000, "quantity": 2}], flat_shipping_minor=15000,
                            free_shipping_threshold_minor=100000)
        self.assertEqual((cart["subtotal_minor"], cart["shipping_minor"], cart["total_minor"]), (50000, 15000, 65000))
        cart = compute_cart([{"unit_price_minor": 60000, "quantity": 2}], flat_shipping_minor=15000,
                            free_shipping_threshold_minor=100000)
        self.assertEqual(cart["shipping_minor"], 0)

    def test_quantity_bounds(self):
        for qty in (0, 100, -1):
            with self.subTest(qty=qty), self.assertRaises(ValueError):
                compute_cart([{"unit_price_minor": 1000, "quantity": qty}], flat_shipping_minor=0,
                             free_shipping_threshold_minor=None)


class OrderStateTests(unittest.TestCase):
    def test_manual_transitions(self):
        self.assertTrue(can_transition("paid", "processing"))
        self.assertTrue(can_transition("pending_payment", "cancelled"))
        for current, target in (("pending_payment", "paid"), ("paid", "refunded"), ("pending_payment", "shipped"),
                                ("completed", "processing"), ("cancelled", "paid")):
            with self.subTest(current=current, target=target):
                self.assertFalse(can_transition(current, target))
        self.assertTrue(restores_stock("pending_payment", "cancelled"))


class SupplierScoreTests(unittest.TestCase):
    def test_qualification_requires_mandatory_items(self):
        full = {k: True for k in ("identity_verified", "sample_quality_ok", "shipping_test_ok", "return_terms_ok",
                                  "price_stable", "responsive", "packaging_ok")}
        self.assertEqual(score_supplier(full)["score"], 100)
        self.assertTrue(score_supplier(full)["qualified"])
        no_returns = {**full, "return_terms_ok": False}
        result = score_supplier(no_returns)
        self.assertEqual(result["score"], 85)
        self.assertFalse(result["qualified"])
        self.assertEqual(result["missing_mandatory"], ["return_terms_ok"])

    def test_invalid_checklist(self):
        for bad in ({"unknown": True}, {"identity_verified": "yes"}, []):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                score_supplier(bad)


if __name__ == "__main__":
    unittest.main()
