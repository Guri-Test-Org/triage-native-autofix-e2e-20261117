import unittest


def whole_hours(minutes):
    """Count complete hours in a nonnegative integer duration."""
    if minutes < 0:
        raise ValueError("negative minute count")
    return (minutes + 59) // 60


class HoursContract(unittest.TestCase):
    def test_whole_hours(self):
        for minutes, expected in (
            (0, 0), (59, 0), (60, 1), (61, 1), (120, 2), (60 * 10**40 + 59, 10**40),
        ):
            with self.subTest(minutes=minutes):
                self.assertEqual(whole_hours(minutes), expected)

    def test_negative_minutes(self):
        with self.assertRaises(ValueError):
            whole_hours(-1)
