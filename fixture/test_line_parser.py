import unittest
from line_parser import lines


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            lines([b'a\r',b'\n\nend']),
            ['a', '', 'end'],
        )

    def test_boundary(self):
        with self.assertRaises(UnicodeDecodeError):
            lines([b'\xff'])

    def test_incomplete_utf8_at_end(self):
        with self.assertRaises(UnicodeDecodeError):
            lines([b'first\n\xe2', b'\x82'])

    def test_regression(self):
        self.assertEqual(
            lines([b'\xe2',b'\x82\xac\n']),
            ['€'],
        )

    def test_interaction(self):
        self.assertEqual(
            lines([b'a\r\r\n']),
            ['a\r'],
        )

    def test_preserves_cr_in_unterminated_fragment(self):
        self.assertEqual(lines([b'end\r']), ['end\r'])

    def test_concurrent_contract(self):
        """Add optional keepends=True to retain each original line terminator. Default stays False."""
        self.assertEqual(
            lines([b'one\ntwo\n'], keepends=True),
            ['one\n', 'two\n'],
        )

    def test_keepends_preserves_split_crlf_and_final_fragment(self):
        self.assertEqual(
            lines([b'one\r', b'\n\nend\r'], keepends=True),
            ['one\r\n', '\n', 'end\r'],
        )
