import unittest
from decimal import Decimal

from zovrena.commerce.scoring import ProductScoreInput, score_product


class ProductScoringTests(unittest.TestCase):
    def test_scoring_is_deterministic_and_explains_each_criterion(self):
        inputs = ProductScoreInput(
            demand_signal=80,
            competition_pressure=20,
            margin_potential=90,
            shipping_risk=10,
            return_risk=20,
            unresolved_compliance_flags=0,
        )
        first = score_product(inputs)
        second = score_product(inputs)
        self.assertEqual(first, second)
        self.assertEqual(first.score, Decimal("86.67"))
        self.assertEqual(len(first.criteria), 6)
        self.assertTrue(all(item.explanation for item in first.criteria))

    def test_unresolved_compliance_flags_reduce_compliance_criterion_to_zero(self):
        result = score_product(ProductScoreInput(
            demand_signal=100,
            competition_pressure=0,
            margin_potential=100,
            shipping_risk=0,
            return_risk=0,
            unresolved_compliance_flags=1,
        ))
        compliance = next(item for item in result.criteria if item.name == "compliance")
        self.assertEqual(compliance.score, 0)
        self.assertEqual(result.score, Decimal("83.33"))

    def test_out_of_range_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            score_product(ProductScoreInput(
                demand_signal=101,
                competition_pressure=0,
                margin_potential=100,
                shipping_risk=0,
                return_risk=0,
                unresolved_compliance_flags=0,
            ))

    def test_negative_compliance_flag_count_is_rejected(self):
        with self.assertRaises(ValueError):
            score_product(ProductScoreInput(
                demand_signal=100,
                competition_pressure=0,
                margin_potential=100,
                shipping_risk=0,
                return_risk=0,
                unresolved_compliance_flags=-1,
            ))


if __name__ == "__main__":
    unittest.main()
