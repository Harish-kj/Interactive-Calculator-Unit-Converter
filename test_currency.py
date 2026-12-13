import unittest
from decimal import Decimal

from currency import (
    CurrencyConversionError,
    convert_currency,
    get_exchange_rate,
)


class CurrencyConversionTests(unittest.TestCase):
    def test_convert_uses_injected_rate_provider(self):
        def fake_lookup(base, quote):
            self.assertEqual((base, quote), ("USD", "INR"))
            return Decimal("83.125"), "2026-12-03"

        converted, rate, rate_date = convert_currency("10.00", "usd", "inr", fake_lookup)
        self.assertEqual(converted, Decimal("831.2500"))
        self.assertEqual(rate, Decimal("83.125"))
        self.assertEqual(rate_date, "2026-12-03")

    def test_same_currency_is_one_to_one_without_network(self):
        converted, rate, rate_date = convert_currency("12.50", "inr", "INR")
        self.assertEqual(converted, Decimal("12.50"))
        self.assertEqual(rate, Decimal("1"))
        self.assertEqual(rate_date, "same currency")

    def test_rejects_invalid_currency_code(self):
        with self.assertRaises(CurrencyConversionError):
            convert_currency("10", "US", "INR", lambda *_: (Decimal("1"), "2026-12-03"))

    def test_rejects_negative_amount(self):
        with self.assertRaises(CurrencyConversionError):
            convert_currency("-1", "USD", "INR", lambda *_: (Decimal("1"), "2026-12-03"))

    def test_rejects_unparseable_amount(self):
        with self.assertRaises(CurrencyConversionError):
            convert_currency("not-money", "USD", "INR", lambda *_: (Decimal("1"), "2026-12-03"))

    def test_rejects_non_finite_amount(self):
        with self.assertRaises(CurrencyConversionError):
            convert_currency("NaN", "USD", "INR", lambda *_: (Decimal("1"), "2026-12-03"))

    def test_rejects_bad_rate_from_provider(self):
        with self.assertRaises(CurrencyConversionError):
            convert_currency("10", "USD", "INR", lambda *_: (Decimal("0"), "2026-12-03"))

    def test_same_currency_rate_function(self):
        rate, rate_date = get_exchange_rate("eur", "EUR")
        self.assertEqual(rate, Decimal("1"))
        self.assertEqual(rate_date, "same currency")


if __name__ == "__main__":
    unittest.main()
