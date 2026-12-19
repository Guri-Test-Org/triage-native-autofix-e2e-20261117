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

    def test_large_amount_preserves_total(self):
        amount = 9007199254740995
        self.assertEqual(split(amount, {'a': 1}), {'a': amount})

    def test_equal_remainders_favor_ascending_account_id(self):
        self.assertEqual(split(1, {'b': 1, 'a': 1}), {'a': 1, 'b': 0})
