import unittest
from feature_overrides import overlay


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            overlay({'a':{'x':1,'y':2}}, {'a':{'x':None}}),
            {'a': {'y': 2}},
        )

    def test_boundary(self):
        self.assertEqual(
            overlay({'x':[1]}, {'x':[]}),
            {'x': []},
        )
