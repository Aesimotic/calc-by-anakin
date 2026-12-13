"""Automated version of the 19-case manual test plan in docs/TEST_PLAN.md.

Each test runs CalcByAnakin.py as a real subprocess, types the test data into
stdin and checks the printed output, so the program itself is not modified.
"""

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "CalcByAnakin.py"
ANSI = re.compile(r"\x1b\[[0-9;]*m")

# Disables the loading/retry delays so the suite runs in seconds.
RUNNER = (
    "import runpy, sys, time; time.sleep = lambda s: None; "
    "runpy.run_path(sys.argv[1], run_name='__main__')"
)


def run_calc(keystrokes, workdir):
    result = subprocess.run(
        [sys.executable, "-c", RUNNER, str(SCRIPT)],
        input="\n".join(keystrokes) + "\n",
        capture_output=True,
        text=True,
        cwd=workdir,
        timeout=20,
    )
    return result.returncode, ANSI.sub("", result.stdout), result.stderr


class CalculatorTestPlan(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.workdir = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def run_ok(self, *keystrokes):
        code, out, err = run_calc(keystrokes, self.workdir)
        self.assertEqual(code, 0, f"program crashed:\n{err}")
        return out

    def history(self):
        path = os.path.join(self.workdir, "calchistory.txt")
        if not os.path.exists(path):
            return ""
        with open(path, encoding="utf-8") as f:
            return f.read()

    def test_tc01_startup_shows_menu(self):
        out = self.run_ok("0")
        self.assertIn("Loading..........", out)
        self.assertIn("Calc by Anakin", out)
        for item in ["1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Factorial",
                     "6. Square Root", "7. Power", "8. History", "0. Exit"]:
            self.assertIn(item, out)

    def test_tc02_addition(self):
        out = self.run_ok("1", "8", "3", "0")
        self.assertIn("8.0 plus 3.0 = 11.0", out)
        self.assertIn("8.0 plus 3.0 = 11.0", self.history())

    def test_tc03_subtraction(self):
        out = self.run_ok("2", "8", "3", "0")
        self.assertIn("8.0 minus 3.0 = 5.0", out)
        self.assertIn("8.0 minus 3.0 = 5.0", self.history())

    def test_tc04_multiplication_with_decimal(self):
        out = self.run_ok("3", "4", "2.5", "0")
        self.assertIn("4.0 times 2.5 = 10.0", out)
        self.assertIn("4.0 times 2.5 = 10.0", self.history())

    def test_tc05_division(self):
        out = self.run_ok("4", "9", "3", "0")
        self.assertIn("9.0 divided by 3.0 = 3.0", out)
        self.assertIn("9.0 divided by 3.0 = 3.0", self.history())

    def test_tc06_divide_by_zero_rejected(self):
        out = self.run_ok("4", "9", "0", "9", "3", "0")
        self.assertIn("Cannot divide by zero.", out)
        self.assertIn("Please try again...", out)
        self.assertIn("9.0 divided by 3.0 = 3.0", out)
        self.assertNotIn("divided by 0.0", self.history())

    def test_tc07_factorial(self):
        out = self.run_ok("5", "5", "0")
        self.assertIn("Factorial of 5 = 120", out)
        self.assertIn("Factorial of 5 = 120", self.history())

    def test_tc08_factorial_of_zero(self):
        out = self.run_ok("5", "0", "0")
        self.assertIn("Factorial of 0 = 1", out)
        self.assertIn("Factorial of 0 = 1", self.history())

    def test_tc09_negative_factorial_rejected(self):
        out = self.run_ok("5", "-1", "5", "0")
        self.assertIn("Factorial is not defined for negative numbers.", out)
        self.assertIn("Factorial of 5 = 120", out)

    def test_tc10_square_root(self):
        out = self.run_ok("6", "16", "0")
        self.assertIn("Square root of 16.0 = 4.0", out)
        self.assertIn("Square root of 16.0 = 4.0", self.history())

    def test_tc11_square_root_of_zero(self):
        out = self.run_ok("6", "0", "0")
        self.assertIn("Square root of 0.0 = 0.0", out)

    def test_tc12_negative_square_root_rejected(self):
        out = self.run_ok("6", "-4", "16", "0")
        self.assertIn("Square root is not defined for negative numbers.", out)
        self.assertIn("Square root of 16.0 = 4.0", out)

    def test_tc13_power(self):
        out = self.run_ok("7", "2", "3", "0")
        self.assertIn("2.0 to the power of 3.0 = 8.0", out)
        self.assertIn("2.0 to the power of 3.0 = 8.0", self.history())

    def test_tc14_text_input_handled(self):
        out = self.run_ok("1", "hello", "8", "3", "0")
        self.assertIn("could not convert string to float", out)
        self.assertIn("Please try again...", out)
        self.assertIn("8.0 plus 3.0 = 11.0", out)

    def test_tc15_view_history(self):
        empty = self.run_ok("8", "1", "0")
        self.assertIn("History is empty.", empty)
        out = self.run_ok("1", "8", "3", "8", "1", "0")
        self.assertEqual(out.count("8.0 plus 3.0 = 11.0"), 2)

    def test_tc16_clear_history(self):
        out = self.run_ok("1", "8", "3", "8", "2", "8", "1", "0")
        self.assertIn("History cleared.", out)
        self.assertIn("History is empty.", out)
        self.assertEqual(self.history(), "")

    def test_tc17_invalid_history_option(self):
        out = self.run_ok("8", "9", "0")
        self.assertIn("Invalid history option.", out)
        self.assertGreaterEqual(out.count("Please select an operation:"), 2)

    def test_tc18_invalid_menu_choice(self):
        out = self.run_ok("9", "0")
        self.assertIn("Invalid choice. Please try again.", out)
        self.assertGreaterEqual(out.count("Please select an operation:"), 2)

    def test_tc19_exit(self):
        code, out, _ = run_calc(["0"], self.workdir)
        self.assertEqual(code, 0)
        self.assertTrue(out.rstrip().endswith("Exiting the calculator. Goodbye!"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
