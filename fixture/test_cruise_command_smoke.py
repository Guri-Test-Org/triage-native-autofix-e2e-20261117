import unittest

from calculations import clamp


class CruiseCommandSmokeTest(unittest.TestCase):
    def test_values_on_inclusive_boundaries(self):
        self.assertEqual(clamp(-3, -3, 7), -3)
        self.assertEqual(clamp(7, -3, 7), 7)
