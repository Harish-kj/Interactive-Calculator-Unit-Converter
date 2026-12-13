"""Interactive calculator and unit converter (Python 3.10+)."""

from __future__ import annotations

import math
from collections.abc import Callable
from decimal import Decimal, InvalidOperation
from typing import TypeAlias

from currency import CurrencyConversionError, convert_currency

Number: TypeAlias = int | float

# Keep conversion factors in one place, as requested in the learner guide.
CONVERSION_FACTORS: dict[str, float] = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}


# ----------------------------- Arithmetic ---------------------------------

def add(a: Number, b: Number) -> Number:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference between two numbers."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of two numbers."""
    return a * b


def divide(a: Number, b: Number) -> Number | str:
    """Divide a by b, returning a friendly message when b is zero."""
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# ----------------------------- Unit conversion -----------------------------

def kilometers_to_miles(kilometers: Number) -> float:
    """Convert kilometres to miles."""
    return float(kilometers) * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius: Number) -> float:
    """Convert Celsius to Fahrenheit."""
    return float(celsius) * 9 / 5 + 32


def kilograms_to_pounds(kilograms: Number) -> float:
    """Convert kilograms to pounds."""
    return float(kilograms) * CONVERSION_FACTORS["kg_to_pounds"]


# ----------------------------- Safe input ----------------------------------

def read_number(
    prompt: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> float:
    """Keep asking until the user enters a finite number."""
    while True:
        raw_value = input_fn(prompt).strip()
        try:
            value = float(raw_value)
            if not math.isfinite(value):
                raise ValueError
            return value
        except ValueError:
            output_fn("Please enter a valid number, for example 12 or 3.5.")


def read_non_negative_decimal(
    prompt: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> Decimal:
    """Read a finite, non-negative decimal amount for currency conversion."""
    while True:
        raw_value = input_fn(prompt).strip()
        try:
            value = Decimal(raw_value)
            if not value.is_finite() or value < 0:
                raise InvalidOperation
            return value
        except (InvalidOperation, ValueError):
            output_fn("Please enter a valid amount that is zero or greater.")


# ----------------------------- Menu helpers --------------------------------

def show_main_menu(output_fn: Callable[[str], None] = print) -> None:
    """Display the main application menu."""
    output_fn("\n========== INTERACTIVE CALCULATOR ==========")
    output_fn("1) Add")
    output_fn("2) Subtract")
    output_fn("3) Multiply")
    output_fn("4) Divide")
    output_fn("5) Unit conversions")
    output_fn("6) Currency conversion (online rates)")
    output_fn("7) Quit")


def unit_conversion_menu(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run the unit conversion submenu until the user returns to the main menu."""
    while True:
        output_fn("\n------------- UNIT CONVERTER -------------")
        output_fn("1) Kilometres to miles")
        output_fn("2) Celsius to Fahrenheit")
        output_fn("3) Kilograms to pounds")
        output_fn("4) Back to main menu")
        choice = input_fn("Choose a conversion: ").strip()

        if choice == "1":
            value = read_number("Distance in kilometres: ", input_fn, output_fn)
            output_fn(f"Result: {kilometers_to_miles(value):.6f} miles")
        elif choice == "2":
            value = read_number("Temperature in Celsius: ", input_fn, output_fn)
            output_fn(f"Result: {celsius_to_fahrenheit(value):.2f} F")
        elif choice == "3":
            value = read_number("Mass in kilograms: ", input_fn, output_fn)
            output_fn(f"Result: {kilograms_to_pounds(value):.6f} pounds")
        elif choice == "4":
            return
        else:
            output_fn("Please choose an option from 1 to 4.")


def currency_conversion_menu(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Prompt for currency details and convert using the online reference rate."""
    amount = read_non_negative_decimal("Amount: ", input_fn, output_fn)
    base = input_fn("From currency (3-letter code, e.g. USD): ").strip().upper()
    quote = input_fn("To currency (3-letter code, e.g. INR): ").strip().upper()

    try:
        result, rate, rate_date = convert_currency(amount, base, quote)
    except CurrencyConversionError as exc:
        output_fn(f"Currency conversion unavailable: {exc}")
        return

    output_fn(f"Rate date: {rate_date}")
    output_fn(f"Exchange rate: 1 {base} = {rate:.8f} {quote}")
    output_fn(f"Converted amount: {amount:.2f} {base} = {result:.2f} {quote}")
    output_fn("Note: these are reference rates, not cash-exchange or trading quotes.")


def main(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Start the menu-driven calculator and keep running until Quit is selected."""
    operations: dict[str, Callable[[Number, Number], Number | str]] = {
        "1": add,
        "2": subtract,
        "3": multiply,
        "4": divide,
    }

    while True:
        show_main_menu(output_fn)
        choice = input_fn("Choose an option: ").strip()

        if choice == "7":
            output_fn("Goodbye!")
            break

        if choice in operations:
            first = read_number("First number: ", input_fn, output_fn)
            second = read_number("Second number: ", input_fn, output_fn)
            result = operations[choice](first, second)
            output_fn(f"Result: {result}")
        elif choice == "5":
            unit_conversion_menu(input_fn, output_fn)
        elif choice == "6":
            currency_conversion_menu(input_fn, output_fn)
        else:
            output_fn("Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()
