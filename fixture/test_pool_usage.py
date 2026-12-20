import unittest

from pool_usage import busy_seconds


class PoolUsageTests(unittest.TestCase):
    def test_empty_and_zero_length(self):
        self.assertEqual(busy_seconds([]), 0)
        self.assertEqual(busy_seconds([(4, 4)]), 0)

    def test_touching_and_disjoint(self):
        self.assertEqual(busy_seconds([(7, 9), (0, 2), (2, 4)]), 6)

    def test_partial_overlap(self):
        self.assertEqual(busy_seconds([(2, 4), (3, 6)]), 4)

    def test_nested_job_does_not_shorten_a_busy_period(self):
        self.assertEqual(busy_seconds([(2, 8), (3, 5)]), 6)

    def test_invalid_span(self):
        with self.assertRaises(ValueError):
            busy_seconds([(9, 3)])
