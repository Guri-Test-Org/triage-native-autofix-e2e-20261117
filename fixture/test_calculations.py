"""Deterministic contracts for synthetic public verification code."""
import unittest
from decimal import Decimal
from calculations import average, clamp, midpoint


class CalculationContracts(unittest.TestCase):
    def test_ceiling_ratio(self):
        from calculations import ceiling_ratio
        self.assertEqual(ceiling_ratio(7, 3), 3)
        self.assertEqual(ceiling_ratio(-7, 3), -2)
        self.assertEqual(ceiling_ratio(0, 2), 0)

    def test_ceiling_ratio_preserves_large_integer_precision(self):
        from calculations import ceiling_ratio
        self.assertEqual(ceiling_ratio(2**53 + 1, 1), 2**53 + 1)

    def test_ceiling_ratio_does_not_overflow(self):
        from calculations import ceiling_ratio
        n = 10**400
        self.assertEqual(ceiling_ratio(3 * n + 1, 3), n + 1)

    def test_midpoint(self):
        self.assertEqual(midpoint(2.0, 8.0), 5.0)
        self.assertEqual(midpoint(1e308, 1e308), 1e308)
        self.assertEqual(midpoint(-1e308, 1e308), 0.0)
        self.assertEqual(midpoint(5e-324, 5e-324), 5e-324)

    def test_lower_boundary(self):
        self.assertEqual(clamp(-4, 0, 10), 0)

    def test_upper_boundary(self):
        self.assertEqual(clamp(20, 0, 10), 10)
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_inside_bounds(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_invalid_bounds(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)

    def test_empty_average(self):
        self.assertEqual(average([]), 0)

    def test_empty_iterator_average(self):
        self.assertEqual(average(iter([])), 0)

    def test_single_pass_average(self):
        self.assertEqual(average(value for value in [1, 2, 6]), 3)

    def test_clamp_rejects_nan(self):
        nan = float("nan")
        for args in [(nan, 0, 10), (3, nan, 10), (3, 0, nan)]:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    clamp(*args)

    def test_clamp_preserves_infinite_limits(self):
        self.assertEqual(clamp(4, float("-inf"), float("inf")), 4)

    def test_clamp_rejects_decimal_nan(self):
        for nan in (Decimal("NaN"), Decimal("sNaN")):
            for args in [(nan, 0, 10), (3, nan, 10), (3, 0, nan)]:
                with self.subTest(args=args), self.assertRaises(ValueError):
                    clamp(*args)

    def test_average(self):
        self.assertEqual(average([1, 2, 6]), 3)


if __name__ == "__main__":
    unittest.main()
