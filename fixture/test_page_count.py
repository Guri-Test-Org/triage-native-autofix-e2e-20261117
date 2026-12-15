import unittest


def page_count(items: int, page_size: int) -> int:
    # Include a partially filled final page. Counts may exceed float precision.
    if items < 0 or page_size <= 0:
        raise ValueError("Invalid item count or page size")
    return (items + page_size - 1) // page_size


class PageCountTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(page_count(0, 10), 0)
        self.assertEqual(page_count(1, 10), 1)
        self.assertEqual(page_count(20, 10), 2)
        self.assertEqual(page_count(21, 10), 3)

    def test_large_counts(self):
        self.assertEqual(page_count(10**80 + 1, 10), 10**79 + 1)

    def test_invalid_inputs(self):
        for items, size in [(-1, 10), (10, 0), (10, -1)]:
            with self.assertRaises(ValueError):
                page_count(items, size)
