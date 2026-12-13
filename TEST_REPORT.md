# Test and Validation Report

**Project:** Interactive Calculator & Unit Converter  
**Validation date:** 4 December 2026  
**Runtime used:** CPython 3.13.5  
**Dependencies:** Python standard library only

## Result summary

| Check | Result | Notes |
|---|---|---|
| Python compilation | PASS | `compileall` completed without syntax errors. |
| Automated unit tests | PASS | 22 tests passed; 0 failures and 0 errors. |
| Arithmetic CLI smoke test | PASS | Addition returned 5.0 for 2 + 3. |
| Invalid input recovery | PASS | A letter input was rejected and the program prompted again. |
| Unit-conversion CLI smoke test | PASS | 1 km returned 0.621371 miles. |
| Celsius conversion CLI test | PASS | 0 C returned 32.00 F. |
| Division by zero | PASS | Function and CLI return a friendly message instead of crashing. |
| Quit/menu flow | PASS | The menu returned after operations and exited on Quit. |
| Currency calculation logic | PASS | Decimal calculation, amount validation, code validation, and mocked-rate handling passed. |
| Live currency API connection from this build environment | NOT VERIFIED | DNS lookup for `api.frankfurter.dev` failed in this execution environment (curl HTTP status 000). This is an environment/network limitation, not a successful live API test. |

## Automated test coverage

The 22 tests cover:

- Addition, subtraction (including a negative result), multiplication, and division.
- Division by zero.
- Kilometres-to-miles, Celsius-to-Fahrenheit, and kilograms-to-pounds conversions.
- Invalid text, empty input, `NaN`, and infinity handling.
- Main-menu behavior, quit behavior, the unit-conversion submenu, and a full addition flow.
- Currency conversion with an injected test rate, same-currency conversion, malformed/negative/non-finite amounts, invalid currency codes, and invalid rates.

Run the tests again with:

```bash
python -m unittest discover -s tests -v
```

## Live currency API verification

The implementation follows the official Frankfurter v2 single-pair endpoint format:

```text
https://api.frankfurter.dev/v2/rate/{base}/{quote}
```

The official documentation describes this endpoint, says that no API key is required, and describes the returned values as reference rates. The actual HTTP request could not be completed from this build environment because the host could not be resolved. Therefore the project is **locally tested**, but external connectivity must be checked on the computer or phone where it will run.

To check it on a connected device, start the app, select option `6`, then enter an amount and a supported pair such as `USD` to `INR`. The app displays the rate date, rate, and converted amount. If the service is unreachable, it displays a friendly error and returns to the main menu.

## Reproduction commands

```bash
python --version
python -m compileall -q calculator.py currency.py tests
python -m unittest discover -s tests -v
python calculator.py
```

No third-party package installation is required.
