import unittest
from retention_buckets import retained


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            retained([(1,1,False),(2,5,False),(3,86400,False)],1),
            [3],
        )

    def test_boundary(self):
        self.assertEqual(
            retained([(1,1,True),(2,3,False)],0),
            [1],
        )
