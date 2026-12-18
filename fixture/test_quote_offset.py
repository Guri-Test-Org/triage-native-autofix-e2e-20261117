"""Locate a quoted block in an ordered list of text lines."""
import unittest


def first_match(lines, quote):
    """Return the first matching offset, or None if there is no match."""
    if not quote:
        return None
    result = None
    for offset in range(len(lines)):
        if lines[offset:offset + len(quote)] == quote and result is None:
            result = offset
    return result


class QuoteTests(unittest.TestCase):
    def test_repeated(self):
        self.assertEqual(first_match(["a", "b", "a", "b"], ["a", "b"]), 0)

    def test_missing(self):
        self.assertIsNone(first_match(["a"], ["a", "b"]))
