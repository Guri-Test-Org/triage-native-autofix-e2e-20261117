import unittest
from quota_windows import peak


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            peak([('a',1,5,3),('a',3,6,2),('b',0,2,9)]),
            {'a': 5, 'b': 9},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            peak([('a',0,1,-1)])
