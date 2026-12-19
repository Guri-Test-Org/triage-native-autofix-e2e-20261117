import unittest
from retry_queue import schedule


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            schedule([('m',2,5,None,40),('a',0,1,None,10)]),
            [(6, 'a'), (25, 'm')],
        )

    def test_boundary(self):
        self.assertEqual(
            schedule([('x',8,1,None,250)]),
            [],
        )
