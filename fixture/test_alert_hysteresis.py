import unittest
from alert_hysteresis import transitions


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            transitions([('a',1,True),('b',2,True),('a',3,True)]),
            [('a', 3, True)],
        )

    def test_boundary(self):
        self.assertEqual(
            transitions([('a',0,True),('a',1,True),('a',2,True)]),
            [('a', 1, True)],
        )

    def test_regression(self):
        self.assertEqual(
            transitions([('a',1,True),('a',2,False),('a',3,True)]),
            [],
        )

    def test_interaction(self):
        self.assertEqual(
            transitions([('a',1,True),('a',8,True)]),
            [],
        )

    def test_recovery_streak_resets_on_failure(self):
        self.assertEqual(
            transitions([
                ('a', 0, True), ('a', 5, True), ('a', 6, False),
                ('a', 7, True), ('a', 8, False), ('a', 9, False),
            ]),
            [('a', 5, True), ('a', 9, False)],
        )

    def test_recovery_gap_preserves_active_alert(self):
        self.assertEqual(
            transitions([
                ('a', 0, True), ('a', 1, True), ('a', 2, False),
                ('b', 7, True), ('a', 8, False), ('a', 13, False),
            ]),
            [('a', 1, True), ('a', 13, False)],
        )
