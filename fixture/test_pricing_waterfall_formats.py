import unittest
from pricing_waterfall_formats import accepts


class ClientCompatibility(unittest.TestCase):
    def test_mixed_case_ndjson(self):
        self.assertTrue(accepts("NdJson"))
        self.assertFalse(accepts("ND"))
