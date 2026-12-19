import unittest
from session_index import sessions


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            sessions([('b',7),('a',10),('a',1)],4),
            {'a': [(1, 1, 1), (10, 10, 1)], 'b': [(7, 7, 1)]},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            sessions([], -1)

    def test_regression(self):
        self.assertEqual(
            sessions([('a',0),('a',4),('a',8)],5),
            {'a': [(0, 8, 3)]},
        )

    def test_interaction(self):
        self.assertEqual(
            sessions([('a',8),('a',8)],1),
            {'a': [(8, 8, 1)]},
        )

    def test_concurrent_contract(self):
        """Preserve existing behavior for downstream clients."""
        self.assertEqual(
            sessions([('a',1),('b',2),('a',3)],3),
            {'a': [(1, 3, 2)], 'b': [(2, 2, 1)]},
        )
