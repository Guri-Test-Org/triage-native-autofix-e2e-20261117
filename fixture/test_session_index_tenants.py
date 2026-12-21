import unittest

from session_index_batch import tenant_batch


class TenantBatchTest(unittest.TestCase):
    def test_first_payload_within_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1, "payload": "other"},
            {"tenant": "alpha", "event_id": 1, "payload": "first"},
            {"tenant": "alpha", "event_id": 1, "payload": "last"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [
            {"tenant": "alpha", "event_id": 1, "payload": "first"},
        ])

    def test_missing_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
