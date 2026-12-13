# Project Analysis and Requirement Mapping

This implementation is based on the uploaded **InternCircle Task Guide - Project 01: Python Programming** (4 pages).

## What the guide asks for

- Page 1: a beginner-friendly, menu-driven command-line calculator; arithmetic; currency conversion and unit conversion; input validation with `while` loops; Python 3.10 or newer.
- Page 2: `read_number()` with `try`/`except ValueError`; separate arithmetic functions; division-by-zero handling; km-to-miles, Celsius-to-Fahrenheit, and kg-to-pounds conversion functions; a repeating menu; awkward-input testing.
- Page 3: no crash on text, empty or zero input; separate functions; conversion factors kept in one place; menu loop; at least six different inputs.
- Page 4: avoid `eval()`; convert text input before calculations; keep functions short; use clear names.

## Implementation decisions

1. **Main menu:** options 1-4 perform arithmetic, option 5 opens a dedicated unit-conversion submenu, option 6 performs currency conversion, and option 7 quits. The extra option is needed because the project overview mentions currency conversion while the worked menu example does not allocate it a menu item.
2. **Unit factors:** the guide's stated factors are preserved: `1 km = 0.621371 miles` and `1 kg = 2.20462 pounds`. Celsius conversion uses `C * 9 / 5 + 32`.
3. **Input safety:** numeric readers retry after invalid, empty, `NaN`, or infinite values. Negative values remain valid for arithmetic and temperature conversion. Currency amounts must be finite and non-negative.
4. **Currency conversion:** the guide does not name a provider, API, or rate format. This project uses Frankfurter's public v2 single-pair endpoint, does not require an API key, parses the rate with `Decimal`, uses a timeout, and handles network/API errors without terminating the calculator.
5. **No fake rates:** currency conversion does not silently use a hard-coded or stale exchange rate when the API is offline.
6. **No third-party dependencies:** Python's standard library is sufficient for the CLI, tests, HTTP request, and Decimal arithmetic.
7. **No `eval()`:** user input is parsed as numeric data or menu text and is never executed as Python code.

## Architecture

- `calculator.py`: arithmetic functions, unit conversion functions, safe input readers, and command-line menus.
- `currency.py`: currency-code validation, Frankfurter HTTP request, response validation, Decimal conversion, and friendly exceptions.
- `tests/`: offline automated tests using Python's `unittest` framework.

## Scope and limits

The app is a learning-project CLI, not a financial application. Frankfurter returns reference rates, which may differ from bank, cash-exchange, remittance, card, or trading rates. Currency conversion requires internet access. Arithmetic and unit conversions continue to work offline.

## Source references

- Learner guide: pages 1-4 of the supplied `project-1-guide.pdf`.
- Frankfurter API documentation: https://frankfurter.dev/
- Frankfurter Python integration guidance: https://frankfurter.dev/python/
