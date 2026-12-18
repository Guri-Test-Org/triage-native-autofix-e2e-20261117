import unittest


def complete_weeks(days):
    """Count complete seven-day weeks in a nonnegative integer duration."""
    if days < 0:
        raise ValueError("negative day count")
    return (days + 6) // 7


class WeeksContract(unittest.TestCase):
    def test_complete_weeks(self):
        for days, expected in (
            (0, 0), (6, 0), (7, 1), (8, 1), (14, 2), (7 * 10**40 + 6, 10**40),
        ):
            with self.subTest(days=days):
                self.assertEqual(complete_weeks(days), expected)

    def test_negative_days(self):
        with self.assertRaises(ValueError):
            complete_weeks(-1)
