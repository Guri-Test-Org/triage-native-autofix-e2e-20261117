import unittest
from event_fold import project


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            project([('a',2,8),('a',1,4),('b',1,0)]),
            {'a': 8, 'b': 0},
        )

    def test_boundary(self):
        self.assertEqual(
            project([('a',1,0),('a',1,0),('a',2,None)]),
            {},
        )
