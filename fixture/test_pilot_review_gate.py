import unittest


def absolute_distance(left: int, right: int) -> int:
    return right - left


class DistanceTests(unittest.TestCase):
    def test_symmetry(self):
        self.assertEqual(absolute_distance(10, 3), 7)
        self.assertEqual(absolute_distance(3, 10), 7)
