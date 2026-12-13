"""Currency conversion using the public Frankfurter v2 reference-rate API."""

from __future__ import annotations

import json
import re
from decimal import Decimal, InvalidOperation
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_BASE_URL = "https://api.frankfurter.dev/v2"
DEFAULT_TIMEOUT_SECONDS = 8
_CURRENCY_CODE = re.compile(r"^[A-Z]{3}$")


class CurrencyConversionError(Exception):
    """Raised when a currency code, API response, or network request is invalid."""


def _validate_currency_code(code: str, label: str) -> str:
    """Normalise and validate a three-letter ISO-style currency code."""
    if not isinstance(code, str):
        raise CurrencyConversionError(f"{label} currency code must be text.")
    normalised = code.strip().upper()
    if not _CURRENCY_CODE.fullmatch(normalised):
        raise CurrencyConversionError(
            f"Invalid {label} currency code '{code}'. Use a 3-letter code such as USD or INR."
        )
    return normalised


def get_exchange_rate(
    base: str,
    quote: str,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
) -> tuple[Decimal, str]:
    """Return (rate, observation date) for one currency pair.

    The endpoint returns reference rates. A same-currency request is handled
    locally and does not require an internet connection.
    """
    base_code = _validate_currency_code(base, "source")
    quote_code = _validate_currency_code(quote, "target")

    if base_code == quote_code:
        return Decimal("1"), "same currency"

    url = f"{API_BASE_URL}/rate/{base_code.lower()}/{quote_code.lower()}"
    request = Request(url, headers={"User-Agent": "InteractiveCalculatorUnitConverter/1.0"})

    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read().decode("utf-8")
        data = json.loads(payload, parse_float=Decimal, parse_int=Decimal)
    except HTTPError as exc:
        if exc.code in (400, 404, 422):
            message = f"The API rejected the currency pair ({exc.code}). Check the currency codes."
        else:
            message = f"The exchange-rate service returned HTTP {exc.code}."
        raise CurrencyConversionError(message) from exc
    except (URLError, TimeoutError, OSError) as exc:
        raise CurrencyConversionError(
            "Could not reach the exchange-rate service. Check your internet connection and try again."
        ) from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CurrencyConversionError("The exchange-rate service returned invalid data.") from exc

    try:
        if not isinstance(data, dict):
            raise TypeError
        returned_base = str(data["base"]).upper()
        returned_quote = str(data["quote"]).upper()
        rate = Decimal(data["rate"])
        rate_date = str(data["date"])
        if returned_base != base_code or returned_quote != quote_code:
            raise ValueError
        if not rate.is_finite() or rate <= 0:
            raise ValueError
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", rate_date):
            raise ValueError
    except (KeyError, TypeError, ValueError, InvalidOperation) as exc:
        raise CurrencyConversionError("The exchange-rate service returned an unexpected response.") from exc

    return rate, rate_date


def convert_currency(
    amount: Decimal | int | float | str,
    base: str,
    quote: str,
    rate_lookup: Callable[[str, str], tuple[Decimal, str]] = get_exchange_rate,
) -> tuple[Decimal, Decimal, str]:
    """Convert a non-negative amount; return (converted amount, rate, rate date)."""
    try:
        decimal_amount = amount if isinstance(amount, Decimal) else Decimal(str(amount))
    except (InvalidOperation, ValueError) as exc:
        raise CurrencyConversionError("Amount must be a valid number.") from exc

    if not decimal_amount.is_finite() or decimal_amount < 0:
        raise CurrencyConversionError("Amount must be finite and zero or greater.")

    base_code = _validate_currency_code(base, "source")
    quote_code = _validate_currency_code(quote, "target")
    rate, rate_date = rate_lookup(base_code, quote_code)

    if not isinstance(rate, Decimal) or not rate.is_finite() or rate <= 0:
        raise CurrencyConversionError("The exchange-rate service returned an invalid rate.")

    return decimal_amount * rate, rate, rate_date
