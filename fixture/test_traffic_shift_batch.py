import unittest
from traffic_shift_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [
            {"tenant": "alpha", "event_id": 1, "payload": "first"},
            {"tenant": "alpha", "event_id": 1, "payload": "last"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_only_matching_tenant(self):
        other = {"tenant": "beta", "event_id": 1}
        matching = [{"tenant": "alpha", "event_id": event_id} for event_id in (1, 2)]
        self.assertEqual(tenant_batch([other, *matching], "alpha"), matching)

    def test_no_matching_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
