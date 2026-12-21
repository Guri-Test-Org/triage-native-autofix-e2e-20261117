import unittest
from job_leases import active


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            active([(1,'claim','x','a',5),(2,'claim','x','b',9)],3),
            {'x': ('a', 6)},
        )

    def test_boundary(self):
        self.assertEqual(
            active([(1,'claim','x','a',5)],6),
            {},
        )

    def test_regression(self):
        self.assertEqual(
            active([(1,'claim','x','a',5),(6,'claim','x','b',5),(7,'release','x','a',0)],8),
            {'x': ('b', 11)},
        )

    def test_interaction(self):
        self.assertEqual(
            active([(1,'claim','x','a',3),(5,'renew','x','a',5)],6),
            {},
        )

    def test_unseen(self):
        self.assertEqual(
            active([(1,'claim','x','a',5),(6,'renew','x','a',5)],6),
            {},
        )

    def test_live_owner_can_renew(self):
        events = [(1, 'claim', 'x', 'a', 5), (3, 'renew', 'x', 'a', 5)]
        self.assertEqual(active(events, 7), {'x': ('a', 8)})

    def test_live_owner_can_release_at_now(self):
        events = [(1, 'claim', 'x', 'a', 5), (2, 'release', 'x', 'a', 0)]
        self.assertEqual(active(events, 2), {})

    def test_future_claim_is_ignored(self):
        self.assertEqual(active([(10, 'claim', 'x', 'a', 5)], 5), {})

    def test_future_owner_actions_are_ignored(self):
        for action, ttl in [('renew', 5), ('release', 0)]:
            with self.subTest(action=action):
                events = [(1, 'claim', 'x', 'a', 10), (10, action, 'x', 'a', ttl)]
                self.assertEqual(active(events, 5), {'x': ('a', 11)})

    def test_event_formats(self):
        from job_leases_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
