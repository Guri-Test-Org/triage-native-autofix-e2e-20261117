import unittest


class NormalizedHeader(unittest.TestCase):
    def test_ascii_headers(self):
        self.assertEqual(" X-Trace-ID ".strip().lower(), "x-trace-id")
