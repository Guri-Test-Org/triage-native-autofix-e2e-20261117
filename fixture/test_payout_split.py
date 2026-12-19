import unittest
from payout_split import split


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            split(10,{'a':2,'b':1}),
            {'a': 7, 'b': 3},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            split(9,{'a':0})
