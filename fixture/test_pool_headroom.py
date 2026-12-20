import unittest

from pool_headroom import available_slots


class PoolHeadroomTests(unittest.TestCase):
    def test_normal_and_empty(self):
        self.assertEqual(available_slots(9, 5), 4)
        self.assertEqual(available_slots(0, 0), 0)

    def test_excess_demand_means_no_slots(self):
        self.assertEqual(available_slots(5, 9), 0)

    def test_negative_counts(self):
        with self.assertRaises(ValueError):
            available_slots(4, -1)
        with self.assertRaises(ValueError):
            available_slots(-1, 3)
