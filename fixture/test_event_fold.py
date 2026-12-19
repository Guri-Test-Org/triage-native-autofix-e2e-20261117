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

    def test_conflicting_retries(self):
        for first, retry in [(4, 9), (None, 9), (4, None)]:
            for newer in [[], [('a', 2, 8)]]:
                with self.subTest(first=first, retry=retry, newer=newer):
                    with self.assertRaises(ValueError):
                        project([('a', 1, first), *newer, ('a', 1, retry)])

    def test_identical_stale_retries(self):
        self.assertEqual(
            project([('a', 1, None), ('a', 2, 4), ('a', 3, 8),
                     ('a', 1, None), ('a', 2, 4)]),
            {'a': 8},
        )

    def test_tombstone_blocks_older_events(self):
        for earlier in [[], [('a', 0, 3)]]:
            with self.subTest(earlier=earlier):
                self.assertEqual(
                    project([*earlier, ('a', 2, None), ('a', 1, 4)]),
                    {},
                )

    def test_newer_event_restores_key_in_insertion_order(self):
        self.assertEqual(
            list(project([('a', 1, 4), ('b', 1, 8), ('a', 2, None),
                          ('a', 3, 0)]).items()),
            [('b', 8), ('a', 0)],
        )
