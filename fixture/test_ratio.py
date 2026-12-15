"""Contracts for nearest-ratio rounding."""
import unittest

from ratio import nearest_ratio


class RatioContracts(unittest.TestCase):
    def test_ties_away_from_zero(self):
        for n, d, expected in ((1, 2, 1), (-1, 2, -1), (9, 6, 2), (-9, 6, -2)):
            with self.subTest(n=n, d=d):
                self.assertEqual(nearest_ratio(n, d), expected)

    def test_near_ties(self):
        for n, expected in ((-6, -1), (-4, 0), (4, 0), (6, 1)):
            self.assertEqual(nearest_ratio(n, 10), expected)

    def test_large_ratio(self):
        large = 10**400
        self.assertEqual(nearest_ratio(large * 10 + 4, 10), large)
        self.assertEqual(nearest_ratio(-large * 10 - 5, 10), -large - 1)

    def test_invalid_denominator(self):
        for d in (0, -1):
            with self.assertRaises(ValueError):
                nearest_ratio(1, d)
