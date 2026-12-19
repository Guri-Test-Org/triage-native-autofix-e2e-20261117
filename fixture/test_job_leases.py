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

    def test_concurrent_contract(self):
        """Support an optional max_ttl limiting the lifetime granted on each claim or renewal, default unlimited."""
        self.assertEqual(
            active([(0,'claim','k','q',10),(1,'renew','k','q',10)],2, max_ttl=3),
            {'k': ('q', 4)},
        )
