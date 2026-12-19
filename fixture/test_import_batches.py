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

    def test_exact_budget_retains_zero_byte_row_and_respects_item_cap(self):
        self.assertEqual(
            pack([('a', 2), ('b', 4), ('c', 0), ('d', 0)], 6, 3),
            [['a', 'b', 'c'], ['d']],
        )

    def test_exceeding_budget_splits_batch(self):
        self.assertEqual(pack([('a', 4), ('b', 3)], 6, 2), [['a'], ['b']])

    def test_rejects_invalid_row_sizes_in_any_batch(self):
        for size in (-1, 7):
            for prefix in ([], [('a', 1)]):
                with self.subTest(size=size, prefix=prefix):
                    with self.assertRaises(ValueError):
                        pack(prefix + [('invalid', size)], 6, 1)
