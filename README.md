# Interactive Calculator & Unit Converter

A beginner-friendly, menu-driven Python command-line project based on the **InternCircle Project 01 - Python Programming** learner guide.

## Features

- Addition, subtraction, multiplication and division.
- Division-by-zero handling with a friendly message.
- Unit conversion: kilometres to miles, Celsius to Fahrenheit, and kilograms to pounds.
- Currency conversion using current reference rates from the Frankfurter API (no API key required).
- Input validation: invalid, empty, `NaN` and infinite numeric values are rejected and prompted again.
- A menu that continues until the user selects **Quit**.
- No third-party Python packages are required. No `eval()` is used.

## Requirements

- Python 3.10 or newer.
- Internet access only for currency conversion. Arithmetic and unit conversions work offline.

Check Python:

```bash
python --version
```

On some systems, use `python3` instead of `python`.

## Run the project

Open a terminal in this project folder and run:

```bash
python calculator.py
```

On Android with Termux:

```bash
pkg update
pkg install python
cd ~/interactive_calculator_unit_converter
python calculator.py
```

If you extracted the ZIP into another folder, change the `cd` path to that folder.

## Menu

```text
1) Add
2) Subtract
3) Multiply
4) Divide
5) Unit conversions
6) Currency conversion (online rates)
7) Quit
```

The unit-conversion submenu includes:

1. Kilometres to miles
2. Celsius to Fahrenheit
3. Kilograms to pounds
4. Back to main menu

For currency conversion, enter an amount and two three-letter currency codes, for example `USD` and `INR`.

## Currency-rate source and limitations

Currency conversion uses the Frankfurter v2 pair endpoint:

```text
https://api.frankfurter.dev/v2/rate/{base}/{quote}
```

The service is publicly accessible without an API key. The app uses Python's built-in `urllib` and `json` modules, parses the rate as `Decimal`, applies an eight-second request timeout, and shows the observation date returned by the service.

**Important:** These are reference/middle rates, not guaranteed bank, cash-exchange, card, remittance, or live-trading rates. The API can be unavailable or a currency pair may not be supported. If the request fails, the app displays an error and returns to the main menu; offline arithmetic and unit conversion remain available. Check your provider's actual rate and fees before making a financial transaction.

API documentation: <https://frankfurter.dev/>
Python integration notes: <https://frankfurter.dev/python/>

## Run automated tests

From the project folder:

```bash
python -m unittest discover -s tests -v
```

The test suite uses Python's built-in `unittest` framework. Currency calculations are tested with a stubbed rate provider so the automated tests do not depend on internet access or changing exchange rates.

## Project structure

```text
interactive_calculator_unit_converter/
├── calculator.py          # Arithmetic, unit conversions, input handling and CLI menus
├── currency.py            # Frankfurter API integration and Decimal currency calculations
├── tests/
│   ├── __init__.py
│   ├── test_calculator.py
│   └── test_currency.py
├── README.md
├── TEST_REPORT.md
├── requirements.txt
├── run.sh
├── run.bat
└── .gitignore
```

## How this matches the learner guide

| Learner-guide item | Implementation |
|---|---|
| Add, subtract, multiply, divide | Four separate functions in `calculator.py` |
| km to miles | `kilometers_to_miles()` |
| Celsius to Fahrenheit | `celsius_to_fahrenheit()` |
| kg to pounds | `kilograms_to_pounds()` |
| Input validation with loops | `read_number()` and `read_non_negative_decimal()` |
| Friendly invalid-input handling | `try`/`except` and retry messages |
| Menu repeats until Quit | `main()` uses `while True` and exits only on option 7 |
| Keep factors in one place | `CONVERSION_FACTORS` dictionary |
| No unsafe `eval()` | No dynamic expression evaluation is used |
| Test awkward input | Automated tests cover bad/empty/non-finite input, negative arithmetic and division by zero |

Currency conversion is included because the guide's project overview explicitly mentions it, although the detailed required-conversions list does not define a provider or interface for it.

## Troubleshooting

- **`python: command not found`**: install Python or try `python3`.
- **Currency conversion fails**: check internet access, then retry. The free public service does not provide an uptime guarantee.
- **Invalid currency pair**: use a supported three-letter code such as `USD`, `INR`, `EUR` or `GBP`.
- **No package installation needed**: this project uses only the Python standard library.

## Learning note

This is a working reference implementation. Read each function, change the menu or add another conversion, and rerun the tests so the submitted work reflects your own understanding.
