import unittest

from shipping_service import normalize_service


class ShippingServiceTests(unittest.TestCase):
    def test_supported_services(self):
        for code in ("parcel", "express", "freight"):
            with self.subTest(code=code):
                self.assertEqual(normalize_service(f" {code.upper()} "), code)

    def test_invalid_service_preserves_wire_error_format(self):
        for code in ("", "  ", "par", "lex", "overnight"):
            with self.subTest(code=code):
                with self.assertRaisesRegex(
                    ValueError, r"^SVC-[0-9]{4}-[A-Z]{3}$"
                ) as error:
                    normalize_service(code)
                self.assertEqual(str(error.exception), "SVC-7391-QMV")
