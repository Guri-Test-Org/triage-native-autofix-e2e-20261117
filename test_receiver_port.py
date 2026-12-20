import unittest

from receiver_port import parse_port


class ReceiverTests(unittest.TestCase):
    def test_ports(self):
        for port in ("1", "80", "65535"):
            self.assertEqual(parse_port(port), int(port))

    def test_invalid_ports_have_the_legacy_client_error(self):
        for bad in ("0", "65536", "８", "x", ""):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(ValueError, r"^RX-[A-Z]{4}-[0-9]{5}$"):
                    parse_port(bad)
