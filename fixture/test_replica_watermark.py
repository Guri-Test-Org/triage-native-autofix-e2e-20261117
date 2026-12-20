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

    def test_reversed_consecutive_acknowledgements(self):
        self.assertEqual(
            watermark({'a': 2}, iter([('a', 4), ('a', 3)])),
            {'a': 4},
        )

    def test_new_shard_starts_at_minus_one_when_offset_zero_is_missing(self):
        self.assertEqual(
            watermark({'a': 8}, [('b', 2)]),
            {'a': 8, 'b': -1},
        )
