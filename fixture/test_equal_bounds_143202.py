"""Boundary coverage for the disposable arithmetic fixture."""

import unittest

from calculations import clamp


class EqualBoundsTest(unittest.TestCase):
    def test_equal_bounds_collapse_range(self):
        for value in (-1, 0, 1):
            with self.subTest(value=value):
                self.assertEqual(clamp(value, 0, 0), 0)
