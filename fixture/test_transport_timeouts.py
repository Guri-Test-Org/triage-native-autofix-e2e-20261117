import unittest
from transport_timeouts import validate


class TransportLimits(unittest.TestCase):
    def test_exact_limits(self):
        source = {"min": 1, "max": 12}
        self.assertEqual(validate(source, 12), source)
        self.assertIsNot(validate(source, 12), source)

    def test_invalid_limits(self):
        for bad in (0, -1, 13, True, 0.5):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                validate({"max": bad}, 12)
