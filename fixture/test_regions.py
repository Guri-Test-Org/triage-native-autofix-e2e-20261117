import unittest

from fixture.regions import supports_region


class RegionTests(unittest.TestCase):
    def test_supported_codes(self):
        for region in ("us", "ca", "mx", " CA "):
            with self.subTest(region=region):
                self.assertTrue(supports_region(region))

    def test_partial_codes(self):
        for region in ("u", "", "sc", " "):
            with self.subTest(region=region):
                self.assertFalse(supports_region(region))
