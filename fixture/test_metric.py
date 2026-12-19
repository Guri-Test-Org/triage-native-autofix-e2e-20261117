import unittest

from fixture.units import supports_unit


class MetricUnitTests(unittest.TestCase):
    def test_metric_units(self):
        self.assertTrue(supports_unit(" G "))
        self.assertTrue(supports_unit("kg"))

    def test_rejects_partial_codes_and_blank_input(self):
        for name in ("k", "ozl", "", "  "):
            with self.subTest(name=name):
                self.assertFalse(supports_unit(name))
