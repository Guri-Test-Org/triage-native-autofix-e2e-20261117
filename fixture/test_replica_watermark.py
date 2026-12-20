import unittest
from replica_watermark import watermark


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            watermark({'a':2},[('a',3),('a',3),('a',5)]),
            {'a': 3},
        )

    def test_boundary(self):
        self.assertEqual(
            watermark({'a':8},[('b',0)]),
            {'a': 8, 'b': 0},
        )

    def test_new_shard_with_gap(self):
        self.assertEqual(watermark({}, [('b', 2)]), {'b': -1})

    def test_out_of_order_acknowledgements(self):
        self.assertEqual(
            watermark({'a': 2}, [('a', 4), ('a', 3)]),
            {'a': 4},
        )
