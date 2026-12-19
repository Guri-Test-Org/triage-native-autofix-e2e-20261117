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

    def test_modified_path_cannot_be_move_destination(self):
        self.assertEqual(
            delta({'a': ('h', 2)}, {'a': ('j', 3), 'b': ('h', 2)}),
            (['a'], ['b'], []),
        )

    def test_ambiguous_moves(self):
        single = {'a': ('h', 2)}
        multiple = {'c': ('h', 2), 'b': ('h', 2)}
        with self.subTest(ambiguous='sources'):
            self.assertEqual(delta(single, multiple), (['a'], ['b', 'c'], []))
        with self.subTest(ambiguous='destinations'):
            self.assertEqual(delta(multiple, single), (['b', 'c'], ['a'], []))
