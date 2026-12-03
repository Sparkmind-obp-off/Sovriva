from decimal import Decimal
import unittest

from zovrena.agents.product_research import ProductCandidate, run_mock_product_research
from zovrena.commerce.margin import calculate_margin
from zovrena.providers.registry import ProviderRegistry


class MarginTests(unittest.TestCase):
    def test_margin_is_deterministic(self):
        result = calculate_margin(
            selling_price="100000", supplier_cost="60000", shipping_cost="5000",
            platform_fee="5000", payment_fee="2000",
        )
        self.assertEqual(result.total_cost, Decimal("72000.00"))
        self.assertEqual(result.contribution, Decimal("28000.00"))
        self.assertEqual(result.contribution_margin_percent, Decimal("28.00"))

    def test_zero_price_rejected(self):
        with self.assertRaises(ValueError):
            calculate_margin(selling_price=0, supplier_cost=1)


class ProviderPolicyTests(unittest.TestCase):
    def test_paid_browser_automation_is_never_enabled(self):
        statuses = {s.provider_id: s for s in ProviderRegistry().status()}
        self.assertFalse(statuses["tinyfish_agent"].enabled)
        with self.assertRaises(PermissionError):
            ProviderRegistry().require_live_enabled("tinyfish_agent")

    def test_live_capable_policies_all_have_limits(self):
        for policy in ProviderRegistry().policies():
            if policy.enabled:
                self.assertGreater(policy.daily_request_limit, 0, policy.provider_id)
                self.assertLessEqual(policy.max_retries, 1, policy.provider_id)


class ProductResearchTests(unittest.TestCase):
    def test_research_is_draft_only_and_requires_evidence(self):
        result = run_mock_product_research(ProductCandidate(
            title="  Stainless   Bottle ", category="Home & Living",
            supplier_cost=Decimal("25000"), shipping_cost=Decimal("5000"),
        ))
        self.assertEqual(result.normalized_title, "Stainless Bottle")
        self.assertEqual(result.category, "home & living")
        self.assertEqual(result.estimated_landed_cost, Decimal("30000.00"))
        self.assertEqual(result.status, "needs_evidence")
        self.assertEqual(result.next_action, "collect_public_evidence")


if __name__ == "__main__":
    unittest.main()
