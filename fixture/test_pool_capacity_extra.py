import unittest
from pool_capacity import earliest


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            earliest(0,20,4,3,2,[(-2,5,2)]),
            5,
        )

    def test_boundary(self):
        self.assertEqual(
            earliest(0,10,10,2,3,[]),
            None,
        )

    def test_regression(self):
        self.assertEqual(
            earliest(0,20,6,4,3,[(3,6,2)]),
            6,
        )

    def test_interaction(self):
        self.assertEqual(
            earliest(1,10,5,5,2,[(2,7,2),(3,6,2)]),
            None,
        )

    def test_unseen(self):
        self.assertEqual(
            earliest(0,10**9,10,5,2,[(9,10**8,4)]),
            100000000,
        )

    def test_simultaneous_boundaries(self):
        self.assertEqual(
            earliest(0, 12, 3, 3, 2, [(0, 2, 2), (2, 4, 2), (4, 5, 1), (7, 9, 2)]),
            4,
        )

    def test_many_interrupted_candidates(self):
        bookings = [(2 * i + 1, 2 * i + 2, 1) for i in range(5000)]
        self.assertEqual(earliest(0, 10002, 2, 1, 1, bookings), 10000)
