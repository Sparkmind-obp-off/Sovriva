import unittest
from datetime import datetime, timedelta, timezone
from decimal import Decimal

from zovrena.commerce.readiness import PublicationReadinessInput, evaluate_publication_readiness


class PublicationReadinessTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc)

    def make_input(self, **overrides):
        values = dict(
            supplier_approved=True,
            offer_checked_at=self.now - timedelta(hours=1),
            now=self.now,
            contribution_margin_after_return_reserve_percent=Decimal("25.00"),
            margin_floor_percent=Decimal("20.00"),
            has_required_media=True,
            unresolved_compliance_flags=0,
            owner_publication_approval=True,
        )
        values.update(overrides)
        return PublicationReadinessInput(**values)

    def test_all_gates_pass(self):
        result = evaluate_publication_readiness(self.make_input())
        self.assertTrue(result.eligible)
        self.assertEqual(result.blockers, ())

    def test_unapproved_supplier_blocks_publication(self):
        result = evaluate_publication_readiness(self.make_input(supplier_approved=False))
        self.assertFalse(result.eligible)
        self.assertIn("supplier_not_approved", result.blockers)

    def test_offer_older_than_72_hours_is_stale(self):
        result = evaluate_publication_readiness(
            self.make_input(offer_checked_at=self.now - timedelta(hours=72, seconds=1))
        )
        self.assertFalse(result.eligible)
        self.assertIn("supplier_offer_stale", result.blockers)

    def test_margin_at_floor_passes_but_below_floor_fails(self):
        passing = evaluate_publication_readiness(
            self.make_input(contribution_margin_after_return_reserve_percent=Decimal("20.00"))
        )
        failing = evaluate_publication_readiness(
            self.make_input(contribution_margin_after_return_reserve_percent=Decimal("19.99"))
        )
        self.assertTrue(passing.eligible)
        self.assertIn("margin_below_policy_floor", failing.blockers)

    def test_missing_media_and_compliance_flags_block(self):
        result = evaluate_publication_readiness(
            self.make_input(has_required_media=False, unresolved_compliance_flags=2)
        )
        self.assertIn("required_media_missing", result.blockers)
        self.assertIn("unresolved_compliance_flags", result.blockers)

    def test_owner_approval_is_required(self):
        result = evaluate_publication_readiness(
            self.make_input(owner_publication_approval=False)
        )
        self.assertIn("owner_publication_approval_required", result.blockers)

    def test_naive_timestamps_are_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_publication_readiness(
                self.make_input(offer_checked_at=datetime(2026, 12, 2, 11, 0))
            )


if __name__ == "__main__":
    unittest.main()
