import unittest
from refund_router import balances


class Contract(unittest.TestCase):
    def test_standard(self):
        captured = {'a': 25}
        self.assertEqual(
            balances(captured, [('a', 1, 10), ('a', 1, 10)]),
            {'a': 15},
        )
        self.assertEqual(captured, {'a': 25})

    def test_boundary(self):
        captured = {'a': 10}
        with self.assertRaises(ValueError):
            balances(captured, [('a', 1, 8), ('a', 2, 7)])
        self.assertEqual(captured, {'a': 10})

    def test_non_integer_amount(self):
        for amount in (1.5, 1.0, float('nan'), '1', True):
            with self.subTest(amount=amount):
                with self.assertRaisesRegex(ValueError, 'integer cents'):
                    balances({'a': 10}, [('a', 1, amount)])

    def test_regression(self):
        self.assertEqual(
            balances({'a':20,'b':10},[('a',1,3),('b',1,4)]),
            {'a': 17, 'b': 6},
        )

    def test_interaction(self):
        with self.assertRaises(ValueError):
            balances({'a':10},[('a',1,4),('a',1,2)])

    def test_unseen(self):
        with self.assertRaises(ValueError):
            balances({'a':10},[('a',2,-4)])

    def test_event_formats(self):
        from refund_router_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
