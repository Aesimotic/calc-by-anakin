# Test Plan

**Program:** Calc by Anakin (`CalcByAnakin.py`)  
**Test types:** Manual functional testing, automated in [`tests/test_calc_by_anakin.py`](../tests/test_calc_by_anakin.py)

Each case was designed to cover valid input, boundary values and invalid input for every menu option. The automated suite runs the unmodified program, enters the same test data and checks the output.

| ID | Test data type | Test data | Reason selected | Expected output | Automated test |
|---|---|---|---|---|---|
| TC01 | Startup / menu | Start `CalcByAnakin.py` | Verify the program opens and presents its available options. | Loading message finishes; menu choices 0–8 are displayed. | `test_tc01_startup_shows_menu` |
| TC02 | Valid positive numbers | Choose 1; enter `8`, `3` | Verify addition with two whole numbers. | `8.0 plus 3.0 = 11.0`; calculation is saved to history. | `test_tc02_addition` |
| TC03 | Valid positive numbers | Choose 2; enter `8`, `3` | Verify subtraction with two whole numbers. | `8.0 minus 3.0 = 5.0`; calculation is saved to history. | `test_tc03_subtraction` |
| TC04 | Valid integer and decimal | Choose 3; enter `4`, `2.5` | Verify multiplication accepts a decimal input. | `4.0 times 2.5 = 10.0`; calculation is saved to history. | `test_tc04_multiplication_with_decimal` |
| TC05 | Valid positive numbers | Choose 4; enter `9`, `3` | Verify division with a non-zero divisor. | `9.0 divided by 3.0 = 3.0`; calculation is saved to history. | `test_tc05_division` |
| TC06 | Boundary / zero divisor | Choose 4; enter `9`, `0` | Verify that division by zero is rejected. | `Cannot divide by zero.` is displayed and the program asks for numbers again. | `test_tc06_divide_by_zero_rejected` |
| TC07 | Valid non-negative integer | Choose 5; enter `5` | Verify factorial calculation for a positive integer. | `Factorial of 5 = 120`; result is saved to history. | `test_tc07_factorial` |
| TC08 | Boundary integer | Choose 5; enter `0` | Verify the factorial boundary value. | `Factorial of 0 = 1`; result is saved to history. | `test_tc08_factorial_of_zero` |
| TC09 | Invalid negative integer | Choose 5; enter `-1` | Verify negative factorial input is rejected. | `Factorial is not defined for negative numbers.` is displayed; input is requested again. | `test_tc09_negative_factorial_rejected` |
| TC10 | Valid non-negative number | Choose 6; enter `16` | Verify square root of a positive number. | `Square root of 16.0 = 4.0`; result is saved to history. | `test_tc10_square_root` |
| TC11 | Boundary number | Choose 6; enter `0` | Verify the square-root boundary value. | `Square root of 0.0 = 0.0`; result is saved to history. | `test_tc11_square_root_of_zero` |
| TC12 | Invalid negative number | Choose 6; enter `-4` | Verify negative square-root input is rejected. | `Square root is not defined for negative numbers.` is displayed; input is requested again. | `test_tc12_negative_square_root_rejected` |
| TC13 | Valid positive numbers | Choose 7; enter `2`, `3` | Verify exponentiation with a positive integer exponent. | `2.0 to the power of 3.0 = 8.0`; calculation is saved to history. | `test_tc13_power` |
| TC14 | Invalid text input | Choose 1; enter `hello` | Verify non-numeric input is handled without terminating the program. | A numeric-input error is displayed and the program asks for numbers again. | `test_tc14_text_input_handled` |
| TC15 | Valid history option | Choose 8, then 1 | Verify saved calculations can be viewed. | Previously saved entries are displayed, or `History is empty.` if no entries exist. | `test_tc15_view_history` |
| TC16 | Valid history option | Choose 8, then 2; then choose 8 and 1 | Verify saved calculations can be cleared. | `History cleared.` is displayed; reading history then shows `History is empty.` | `test_tc16_clear_history` |
| TC17 | Invalid history option | Choose 8, then `9` | Verify invalid history-menu input is rejected. | `Invalid history option.` is displayed and the main menu returns. | `test_tc17_invalid_history_option` |
| TC18 | Invalid menu choice | Enter `9` at the main menu | Verify invalid main-menu input is rejected. | An invalid-choice message is displayed and the main menu returns. | `test_tc18_invalid_menu_choice` |
| TC19 | Valid exit option | Choose 0 | Verify the user can close the calculator. | `Exiting the calculator. Goodbye!` is displayed and the program ends. | `test_tc19_exit` |

## Data Table

| Variable Name | Type | Comment |
|---|---|---|
| `x` | `float` | First numeric operand; also used for square-root input. |
| `y` | `float` | Second numeric operand for two-number operations. |
| `n` | `int` | Whole-number input used by the factorial operation. |
| `result` | `int` or `float` | Stores the result returned by the selected calculation. |
| `choice` | `str` | Main-menu selection entered by the user. |
| `history_choice` | `str` | Selection entered in the history submenu. |
| `label` | `str` | Text description of a two-number operation, such as `plus`. |
| `function` | function | The selected calculation function from `two_number_operations`. |
| `menu` | `list` of `tuple[str, str]` | Main-menu operation names and their input keys. |
| `two_number_operations` | `dict` | Maps menu keys to operation labels and calculation functions. |
| `single_number_operations` | `dict` | Maps menu keys to single-number operation labels and functions. |
| `history_file` | text file object | File handle used when writing or reading `calchistory.txt`. |
| `history` | `str` | Contents read from the history file. |
| `entry` | `str` | One calculation record appended to the history file. |
| `separator` | `str` | Repeated hyphen characters used to format the display. |
| `RED`, `GREEN`, `YELLOW`, `BLUE`, `RESET` | `str` | ANSI escape codes used for terminal text colours and reset. |
