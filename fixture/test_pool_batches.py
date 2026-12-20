import unittest

from pool_batches import batch_count


class PoolBatchTests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(batch_count(24, 8), 3)
        self.assertEqual(batch_count(0, 8), 0)

    def test_partial_batch(self):
        self.assertEqual(batch_count(25, 8), 4)
        self.assertEqual(batch_count(3, 8), 1)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            batch_count(-1, 2)
        with self.assertRaises(ValueError):
            batch_count(4, 0)
