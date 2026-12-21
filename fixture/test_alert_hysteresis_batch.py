import unittest
from alert_hysteresis_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_only_matching_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1},
            {"tenant": "alpha", "event_id": 2},
            {"tenant": "alpha", "event_id": 1, "duplicate": True},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:3])

    def test_no_matching_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
