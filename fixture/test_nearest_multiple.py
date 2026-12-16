import unittest


def nearest_multiple(units: int, step: int) -> int:
    """Round nonnegative units to the nearest positive-step multiple, ties upward."""
    if units < 0 or step <= 0:
        raise ValueError("Invalid units or step")
    quotient, remainder = divmod(units, step)
    if 2 * remainder >= step:
        quotient += 1
    return quotient * step


class NearestMultipleTests(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(nearest_multiple(0, 3), 0)
        self.assertEqual(nearest_multiple(4, 3), 3)
        self.assertEqual(nearest_multiple(5, 3), 6)
        self.assertEqual(nearest_multiple(6, 4), 8)
        self.assertEqual(nearest_multiple(8, 4), 8)

    def test_precision(self):
        self.assertEqual(nearest_multiple(10**80 + 3, 4), 10**80 + 4)

    def test_invalid(self):
        for units, step in [(-1, 2), (2, 0), (5, -2)]:
            with self.assertRaises(ValueError):
                nearest_multiple(units, step)
