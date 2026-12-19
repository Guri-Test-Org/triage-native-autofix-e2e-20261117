import unittest

from fixture.units import supports_unit


class ShippingUnitTests(unittest.TestCase):
    def test_supported_units(self):
        for unit in ("kg", "oz", "lb", " LB "):
            with self.subTest(unit=unit):
                self.assertTrue(supports_unit(unit))

    def test_unsupported_unit(self):
        self.assertFalse(supports_unit("hour"))
