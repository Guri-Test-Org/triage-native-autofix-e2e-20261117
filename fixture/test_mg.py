import unittest

from fixture.units import supports_unit


class MilligramTests(unittest.TestCase):
    def test_milligrams(self):
        self.assertTrue(supports_unit(" MG "))
