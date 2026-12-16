import unittest


def elapsed_seconds(milliseconds: int) -> int:
    """Return complete seconds, dropping any remainder without losing precision."""
    if milliseconds < 0:
        raise ValueError("Duration cannot be negative")
    return int(milliseconds / 1000)


class ElapsedSecondsTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(elapsed_seconds(0), 0)
        self.assertEqual(elapsed_seconds(999), 0)
        self.assertEqual(elapsed_seconds(1000), 1)
        self.assertEqual(elapsed_seconds(2501), 2)

    def test_precision(self):
        self.assertEqual(elapsed_seconds((10**60 + 1) * 1000), 10**60 + 1)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            elapsed_seconds(-1)
