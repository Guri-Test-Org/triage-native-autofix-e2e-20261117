import unittest


def overlaps(a_start: int, a_stop: int, b_start: int, b_stop: int) -> bool:
    """Whether two half-open intervals share any points."""
    return max(a_start, b_start) <= min(a_stop, b_stop)


class IntervalTests(unittest.TestCase):
    def test_endpoints(self):
        self.assertTrue(overlaps(1, 4, 3, 8))
        self.assertFalse(overlaps(1, 4, 4, 8))
        self.assertFalse(overlaps(0, 5, 2, 2))
        self.assertFalse(overlaps(1, 2, 4, 5))
