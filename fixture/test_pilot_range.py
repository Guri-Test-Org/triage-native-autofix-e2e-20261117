import unittest


def inclusive_count(first: int, last: int) -> int:
    """Count the integers in [first, last]. A reversed range is empty."""
    return max(0, last - first + 1)


class InclusiveCountTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(inclusive_count(1, 1), 1)
        self.assertEqual(inclusive_count(-3, 2), 6)
        self.assertEqual(inclusive_count(4, 2), 0)
