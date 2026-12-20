import unittest

from pool_retries import retry_delay_ms


class RetryDelayTests(unittest.TestCase):
    def test_exponential_backoff(self):
        self.assertEqual(retry_delay_ms(1, 250, 900), 250)
        self.assertEqual(retry_delay_ms(2, 250, 900), 500)

    def test_saturation(self):
        self.assertEqual(retry_delay_ms(3, 250, 900), 900)
        self.assertEqual(retry_delay_ms(1, 250, 200), 200)
        self.assertEqual(retry_delay_ms(10000, 250, 900), 900)

    def test_invalid(self):
        for settings in [(0, 5, 10), (2, 0, 5), (1, 2, 0)]:
            with self.assertRaises(ValueError):
                retry_delay_ms(*settings)
