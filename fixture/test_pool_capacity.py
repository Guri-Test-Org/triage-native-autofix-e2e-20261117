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

    def test_concurrent_contract(self):
        """Support optional alignment of the start to a multiple of this positive number. Default one."""
        self.assertEqual(
            earliest(1,30,3,5,2,[(4,10,5)], alignment=4),
            12,
        )
