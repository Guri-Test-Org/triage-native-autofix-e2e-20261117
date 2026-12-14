"""Deterministic contracts for synthetic public verification code."""
import unittest
from decimal import Decimal
from calculations import average, clamp


class CalculationContracts(unittest.TestCase):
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
