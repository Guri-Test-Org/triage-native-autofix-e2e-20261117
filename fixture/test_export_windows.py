import unittest

from export_windows import coalesce_exports


class ExportWindowTests(unittest.TestCase):
    def test_nested_request_preserves_full_coverage(self):
        requests = [("acme", 8, 14), ("acme", 0, 10), ("acme", 2, 4)]
        self.assertEqual(coalesce_exports(requests), {"acme": [(0, 14)]})

    def test_separate_tenants_and_gaps(self):
        requests = [("a", 5, 7), ("b", 1, 8), ("a", 0, 2), ("a", 2, 3)]
        self.assertEqual(coalesce_exports(requests), {
            "a": [(0, 3), (5, 7)],
            "b": [(1, 8)],
        })

    def test_reject_empty_window(self):
        with self.assertRaises(ValueError):
            coalesce_exports([("a", 5, 5)])
