import unittest
from delivery_dedupe import deliver


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            deliver([(2,'a','x'),(4,'a','x')],4),
            [(2, 'a', 'x')],
        )

    def test_boundary(self):
        self.assertEqual(
            deliver([(2,'a','x'),(6,'a','x')],4),
            [(2, 'a', 'x'), (6, 'a', 'x')],
        )
