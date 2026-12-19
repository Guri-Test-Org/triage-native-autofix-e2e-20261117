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
