import unittest


def whole_units(amount: int, unit: int) -> int:
    """Count whole units, truncating toward zero for signed integer amounts and positive units."""
    if unit <= 0:
        raise ValueError("unit must be positive")
    magnitude = abs(amount) // unit
    return -magnitude if amount < 0 else magnitude


class WholeUnitTests(unittest.TestCase):
    def test_signed_remainder(self):
        self.assertEqual(whole_units(-7, 3), -2)
        self.assertEqual(whole_units(-1, 3), 0)
        self.assertEqual(whole_units(7, 3), 2)
        self.assertEqual(whole_units(-6, 3), -2)

    def test_precision(self):
        self.assertEqual(whole_units(-(10**80 + 1), 10), -(10**79))

    def test_bad_unit(self):
        with self.assertRaises(ValueError):
            whole_units(7, 0)
