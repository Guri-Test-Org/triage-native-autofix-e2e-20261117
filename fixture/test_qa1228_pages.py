import unittest

from qa1228_pages import remaining_pages


class RemainingPagesTest(unittest.TestCase):
    def test_unread(self):
        self.assertEqual(remaining_pages(7, 2), 5)

    def test_more_pages_read_than_available(self):
        self.assertEqual(remaining_pages(4, 5), 0)
