import unittest

from test_complete_weeks import complete_weeks


class AdditionalWeeksContract(unittest.TestCase):
    def test_previous_day_at_large_boundary(self):
        weeks = 10**80
        self.assertEqual(complete_weeks(weeks * 7 - 1), weeks - 1)
