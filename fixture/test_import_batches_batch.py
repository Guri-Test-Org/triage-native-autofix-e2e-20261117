import unittest
from import_batches_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_keeps_first_payload(self):
        rows = [
            {"tenant": "alpha", "event_id": 1, "value": "first"},
            {"tenant": "alpha", "event_id": 1, "value": "last"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_shared_event_ids_across_tenants(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1},
            {"tenant": "alpha", "event_id": 2},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:])

    def test_no_matching_tenant(self):
        self.assertEqual(tenant_batch([{"tenant": "beta", "event_id": 1}], "alpha"), [])
