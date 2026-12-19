import unittest
from cache_policy import remaining


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            remaining('public, max-age=100', 40),
            60,
        )

    def test_boundary(self):
        self.assertEqual(
            remaining('max-age=bad', 0),
            0,
        )

    def test_directive_names_are_case_insensitive_and_exact(self):
        for directive in ('PRIVATE', 'No-Store', 'nO-cAcHe'):
            with self.subTest(directive=directive):
                self.assertEqual(remaining(f'max-age=100, {directive}', 0), 0)
        self.assertEqual(remaining('x-private, MAX-AGE=100', 40), 60)

    def test_invalid_lifetime_syntax(self):
        for key in ('max-age', 's-maxage'):
            for value in ('', '+60', '-60', '6_0', '６０'):
                with self.subTest(key=key, value=value):
                    self.assertEqual(
                        remaining(f's-maxage=100, {key}={value}, max-age=100', 0),
                        0,
                    )

    def test_shared_lifetime_overrides_max_age(self):
        self.assertEqual(remaining('S-MAXAGE=10, max-age=100', 5), 5)
        self.assertEqual(remaining('max-age=100, s-maxage=10', 5), 5)
        self.assertEqual(remaining('s-maxage=0, max-age=100', 0), 0)

    def test_negative_age_does_not_increase_freshness(self):
        self.assertEqual(remaining('max-age=100', -5), 100)
        self.assertEqual(remaining('', -5), 0)

    def test_fractional_age_leaves_only_complete_seconds(self):
        seconds = remaining('max-age=100', 40.5)
        self.assertEqual(seconds, 59)
        self.assertIsInstance(seconds, int)

    def test_tiny_positive_age_leaves_less_than_a_full_second(self):
        self.assertEqual(remaining('max-age=1', 2**-54), 0)

    def test_expired_age_returns_zero(self):
        for age in (1, 1.5, float('inf')):
            with self.subTest(age=age):
                self.assertEqual(remaining('max-age=1', age), 0)
