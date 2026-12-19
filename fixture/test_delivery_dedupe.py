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

    def test_intervening_delivery_resets_comparison(self):
        for middle in [(3, 'a', 'y'), (3, 'b', 'x')]:
            with self.subTest(middle=middle):
                rows = [(2, 'a', 'x'), middle, (4, 'a', 'x')]
                self.assertEqual(deliver(rows, 4), rows)

    def test_suppressed_row_does_not_extend_window(self):
        rows = [(2, 'a', 'x'), (4, 'a', 'x'), (6, 'a', 'x')]
        self.assertEqual(deliver(rows, 4), [rows[0], rows[2]])

    def test_decreasing_timestamp_is_rejected(self):
        for rows in [
            [(6, 'a', 'x'), (2, 'b', 'y')],
            [(2, 'a', 'x'), (4, 'a', 'x'), (3, 'b', 'y')],
        ]:
            with self.subTest(rows=rows):
                with self.assertRaises(ValueError):
                    deliver(rows, 4)

    def test_equal_timestamps_are_allowed(self):
        rows = [(2, 'a', 'x'), (2, 'a', 'x'), (2, 'b', 'x')]
        self.assertEqual(deliver(rows, 4), [rows[0], rows[2]])
