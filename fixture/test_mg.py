import unittest

from fixture.units import supports_unit


class MilligramTests(unittest.TestCase):
    def test_milligrams(self):
        for code in ("mg", " MG ", "\tMg\n"):
            with self.subTest(code=code):
                self.assertTrue(supports_unit(code))
