import unittest
from delivery_dedupe import deliver


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            deliver([(2,'a','x'),(4,'a','x')],4),
            [(2, 'a', 'x')],
        )

    def test_boundary(self):
        self.assertEqual(
            deliver([(2,'a','x'),(6,'a','x')],4),
            [(2, 'a', 'x'), (6, 'a', 'x')],
        )

    def test_regression(self):
        self.assertEqual(
            deliver([(2,'a','x'),(5,'b','x')],4),
            [(2, 'a', 'x'), (5, 'b', 'x')],
        )

    def test_interaction(self):
        self.assertEqual(
            deliver([(2,'a','x'),(4,'a','x'),(6,'a','x')],4),
            [(2, 'a', 'x'), (6, 'a', 'x')],
        )

    def test_rejects_decrease_after_suppressed_row(self):
        with self.assertRaises(ValueError):
            deliver([(2, 'a', 'x'), (4, 'a', 'x'), (3, 'b', 'x')], 4)

    def test_allows_equal_timestamps(self):
        self.assertEqual(
            deliver([(2, 'a', 'x'), (2, 'a', 'x'), (2, 'b', 'x'), (2, 'a', 'y')], 4),
            [(2, 'a', 'x'), (2, 'b', 'x'), (2, 'a', 'y')],
        )

    def test_event_formats(self):
        from delivery_dedupe_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
