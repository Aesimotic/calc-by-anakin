# Calc by Anakin

[![Tests](https://github.com/Aesimotic/calc-by-anakin/actions/workflows/tests.yml/badge.svg)](https://github.com/Aesimotic/calc-by-anakin/actions/workflows/tests.yml)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

A menu-driven command-line calculator written in Python. It validates every input, recovers from errors without crashing, and keeps a saved history of calculations between sessions.

Built for **ICTPRG302 – Apply introductory programming techniques** as part of my ICT30120 Certificate III in Information Technology.

## Features

- **Seven operations:** add, subtract, multiply, divide, power, factorial and square root
- **Input validation:** non-numeric text, division by zero, and negative values for factorial or square root are rejected with a clear message, and the user is asked again
- **Calculation history:** every successful result is saved to `calchistory.txt` and can be viewed or cleared from the menu
- **Colour-coded output:** prompts, results and errors use different terminal colours
- **No dependencies:** uses only the Python standard library

## Example session

Real output with the user's input shown. The menu, which repeats after each calculation, is trimmed after the first one.

```text
----------------------------
       Calc by Anakin
----------------------------
Please select an operation:
1. Add
2. Subtract
3. Multiply
4. Divide
5. Factorial
6. Square Root
7. Power
8. History
0. Exit
Enter your choice (0-8): 1
Enter first number: 8
Enter second number: 3
8.0 plus 3.0 = 11.0

Enter your choice (0-8): 6
Enter a non-negative number: -4
Square root is not defined for negative numbers.
Please try again...

Enter a non-negative number: 16
Square root of 16.0 = 4.0
```

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Aesimotic/calc-by-anakin.git
cd calc-by-anakin
python CalcByAnakin.py
```

On Windows, use `py CalcByAnakin.py` if `python` isn't on your PATH. History is saved to `calchistory.txt` in the folder you run the program from.

## How it works

The program was planned with a flowchart before any code was written. A single menu loop dispatches to two-number operations, single-number operations, the history submenu or exit. Each operation retries until it gets valid input, and every successful result is saved before returning to the menu.

![Program flowchart](docs/flowchart.png)

The editable source is [`docs/flowchart.drawio`](docs/flowchart.drawio) (open it at [app.diagrams.net](https://app.diagrams.net)).

## Testing

The program was tested against a [19-case test plan](docs/TEST_PLAN.md) covering valid input, boundary values (such as `0!` and `√0`) and invalid input for every menu option.

The same 19 cases are automated in [`tests/test_calc_by_anakin.py`](tests/test_calc_by_anakin.py). Each test runs the unmodified program, types in the test data and checks the output and history file. They run on every push through GitHub Actions on Linux and Windows.

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
calc-by-anakin/
├── CalcByAnakin.py           # The calculator
├── tests/
│   └── test_calc_by_anakin.py  # Automated 19-case test plan
├── docs/
│   ├── TEST_PLAN.md          # Test plan and data table
│   ├── flowchart.png         # Program flowchart
│   ├── flowchart.drawio      # Editable flowchart source
│   └── social-preview.png    # Image for the GitHub link preview
└── .github/workflows/tests.yml
```

## Author

**Anakin Carroll** – IT support and web development, Bendigo, Victoria

- Portfolio: [aesimotic.cc](https://aesimotic.cc/)
- LinkedIn: [anakin-carroll](https://www.linkedin.com/in/anakin-carroll-6679232b1/)

## Licence

Released under the [MIT Licence](LICENSE).
