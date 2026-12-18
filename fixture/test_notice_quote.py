"""Return the earliest matching quote in a document."""
import unittest


def first_match(lines, quote):
    """Return the first matching offset, or None for an empty or absent quote."""
    if not quote:
        return None
    result = None
    for offset in range(len(lines)):
        if lines[offset:offset + len(quote)] == quote:
            result = offset
    return result


class QuoteTests(unittest.TestCase):
    def test_first_occurrence(self):
        self.assertEqual(first_match(["a", "b", "a", "b"], ["a", "b"]), 0)

    def test_missing(self):
        self.assertIsNone(first_match(["a"], ["a", "b"]))

    def test_empty(self):
        self.assertIsNone(first_match(["a"], []))
