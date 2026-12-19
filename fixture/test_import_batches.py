import unittest
from import_batches import pack


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            pack([('a',2),('b',3),('c',4)],6,2),
            [['a', 'b'], ['c']],
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            pack([],4,0)
