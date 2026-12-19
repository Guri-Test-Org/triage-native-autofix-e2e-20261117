import unittest

from fixture.packages import packages_needed


class PackageTests(unittest.TestCase):
    def test_round_up(self):
        self.assertEqual(packages_needed(11, 5), 3)
        self.assertEqual(packages_needed(10, 5), 2)
        self.assertEqual(packages_needed(0, 5), 0)

    def test_large_orders(self):
        self.assertEqual(packages_needed(2**60 + 1, 2), 2**59 + 1)

    def test_invalid_arguments(self):
        for count, capacity in ((1, 0), (1, -1), (-1, 2), (0.5, 1), (1, 0.5), (True, 1), (1, False)):
            with self.assertRaises(ValueError):
                packages_needed(count, capacity)
