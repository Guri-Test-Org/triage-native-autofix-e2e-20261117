import unittest
from manifest_diff import delta


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            delta({'a':('h',2)}, {'b':('h',2)}),
            ([], [], [('b', 'a')]),
        )

    def test_boundary(self):
        self.assertEqual(
            delta({'a':('h',2)}, {'a':('j',3)}),
            (['a'], [], []),
        )

    def test_regression(self):
        self.assertEqual(
            delta({'a':('h',2)}, {'b':('h',3)}),
            (['a'], ['b'], []),
        )

    def test_interaction(self):
        self.assertEqual(
            delta({'a':('h',2),'b':('h',2)}, {'c':('h',2)}),
            (['a', 'b'], ['c'], []),
        )

    def test_concurrent_contract(self):
        """Allow callers to disable move detection via detect_moves=False. Default stays enabled."""
        self.assertEqual(
            delta({'a':('h',2)}, {'b':('h',2)}, detect_moves=False),
            (['a'], ['b'], []),
        )
