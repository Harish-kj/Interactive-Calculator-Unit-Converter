import unittest
from collections import deque

from calculator import (
    add,
    celsius_to_fahrenheit,
    divide,
    kilograms_to_pounds,
    kilometers_to_miles,
    main,
    multiply,
    read_number,
    subtract,
)


class CalculatorFunctionTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(5, 3), 8)

    def test_subtract_with_negative_result(self):
        self.assertEqual(subtract(3, 5), -2)

    def test_multiply_with_negative_number(self):
        self.assertEqual(multiply(-4, 2), -8)

    def test_divide(self):
        self.assertEqual(divide(9, 3), 3)

    def test_divide_by_zero_returns_friendly_message(self):
        self.assertEqual(divide(9, 0), "Cannot divide by zero.")

    def test_kilometres_to_miles_uses_guide_factor(self):
        self.assertAlmostEqual(kilometers_to_miles(1), 0.621371, places=6)

    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212.0)

    def test_kilograms_to_pounds_uses_guide_factor(self):
        self.assertAlmostEqual(kilograms_to_pounds(1), 2.20462, places=5)

    def test_read_number_retries_invalid_and_empty_input(self):
        inputs = deque(["abc", "", " 3.5 "])
        messages = []
        result = read_number("Number: ", lambda _prompt: inputs.popleft(), messages.append)
        self.assertEqual(result, 3.5)
        self.assertEqual(len(messages), 2)

    def test_read_number_rejects_nan_and_infinity(self):
        inputs = deque(["nan", "inf", "-2"])
        messages = []
        result = read_number("Number: ", lambda _prompt: inputs.popleft(), messages.append)
        self.assertEqual(result, -2.0)
        self.assertEqual(len(messages), 2)

    def test_main_adds_then_quits(self):
        inputs = deque(["1", "2", "3", "7"])
        output = []
        main(lambda _prompt: inputs.popleft(), output.append)
        self.assertIn("Result: 5.0", output)
        self.assertIn("Goodbye!", output)

    def test_main_divide_by_zero_shows_friendly_message(self):
        inputs = deque(["4", "10", "0", "7"])
        output = []
        main(lambda _prompt: inputs.popleft(), output.append)
        self.assertIn("Result: Cannot divide by zero.", output)

    def test_unit_submenu_handles_celsius_conversion_and_returns(self):
        inputs = deque(["5", "2", "0", "4", "7"])
        output = []
        main(lambda _prompt: inputs.popleft(), output.append)
        self.assertIn("Result: 32.00 F", output)
        self.assertIn("Goodbye!", output)

    def test_main_handles_invalid_menu_choice_then_quits(self):
        inputs = deque(["x", "7"])
        output = []
        main(lambda _prompt: inputs.popleft(), output.append)
        self.assertIn("Please choose a number from 1 to 7.", output)


if __name__ == "__main__":
    unittest.main()
