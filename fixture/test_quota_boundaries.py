import unittest
from quota_windows import peak


class QuotaBoundaries(unittest.TestCase):
    def test_reversed_interval(self):
        with self.assertRaises(ValueError):
            peak([('a', 2, 1, 3)])

    def test_empty_interval_inside_active_reservation(self):
        self.assertEqual(peak([('a', 0, 2, 3), ('a', 1, 1, 7)]), {'a': 3})

    def test_empty_interval_still_validates_load(self):
        with self.assertRaises(ValueError):
            peak([('a', 1, 1, -1)])

    def test_adjacent_intervals_in_either_order(self):
        reservations = [('a', 0, 1, 4), ('a', 1, 2, 3)]
        self.assertEqual(peak(reservations), {'a': 4})
        self.assertEqual(peak(reservations[::-1]), {'a': 4})
