import unittest


def round_even(units: int, divisor: int) -> int:
    """Round a nonnegative integer ratio to the nearest integer, ties to even."""
    if units < 0 or divisor <= 0:
        raise ValueError("Invalid units or divisor")
    quotient, remainder = divmod(units, divisor)
    twice_remainder = 2 * remainder
    if twice_remainder > divisor or (twice_remainder == divisor and quotient % 2 == 1):
        return quotient + 1
    return quotient


class RoundEvenTests(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(round_even(0, 3), 0)
        self.assertEqual(round_even(4, 3), 1)
        self.assertEqual(round_even(5, 3), 2)
        self.assertEqual(round_even(5, 2), 2)
        self.assertEqual(round_even(7, 2), 4)

    def test_precision(self):
        self.assertEqual(round_even(10**80 + 3, 2), 5 * 10**79 + 2)

    def test_invalid(self):
        for units, divisor in [(-1, 2), (2, 0), (5, -2)]:
            with self.assertRaises(ValueError):
                round_even(units, divisor)
