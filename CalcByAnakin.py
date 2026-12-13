import math
import time

RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
RESET = '\033[0m'

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)

def square_root(x):
    if x < 0:
        raise ValueError("Square root is not defined for negative numbers.")
    return math.sqrt(x)

def power(x, y):
    return x ** y

def append_history(entry):
    with open("calchistory.txt", "a", encoding="utf-8") as history_file:
        history_file.write(entry + "\n")

def show_history():
    try:
        with open("calchistory.txt", "r", encoding="utf-8") as history_file:
            history = history_file.read()
        print(f"{history if history else 'History is empty.'}")
    except FileNotFoundError:
        print("History is empty.")

def clear_history():
    with open("calchistory.txt", "w", encoding="utf-8"):
        pass
    print(f"{GREEN}History cleared.{RESET}")

def show_retry_message():
    print("Please try again", end="", flush=True)
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)
    print("\n")

print("Loading", end="", flush=True)
for _ in range(10):
    time.sleep(0.5)
    print(".", end="", flush=True)
print()

separator = "-" * 28
print(separator, "Calc by Anakin".center(28), separator, sep="\n")

menu = [
    ("Add", "1"),
    ("Subtract", "2"),
    ("Multiply", "3"),
    ("Divide", "4"),
    ("Factorial", "5"),
    ("Square Root", "6"),
    ("Power", "7"),
    ("History", "8"),
    ("Exit", "0"),
]
two_number_operations = {
    "1": ("plus", add),
    "2": ("minus", subtract),
    "3": ("times", multiply),
    "4": ("divided by", divide),
    "7": ("to the power of", power),
}
single_number_operations = {"5": ("Factorial", factorial), "6": ("Square root", square_root)}

while True:
    print("Please select an operation:")
    for label, number in menu:
        print(f"{BLUE}{number}.{RESET} {label}")

    choice = input(f"{YELLOW}Enter your choice (0-8): {RESET}")

    if choice == "0":
        print(f"{GREEN}Exiting the calculator. Goodbye!{RESET}")
        break

    if choice == "8":
        print(f"{BLUE}1.{RESET} Read history")
        print(f"{BLUE}2.{RESET} Clear history")
        history_choice = input(f"{YELLOW}Select an option: {RESET}")
        if history_choice == "1":
            print("-" * 28)
            show_history()
            print("-" * 28)
        elif history_choice == "2":
            clear_history()
        else:
            print(f"{RED}Invalid history option.{RESET}")
        print()
        continue

    if choice in two_number_operations:
        label, function = two_number_operations[choice]
        while True:
            try:
                x = float(input(f"{YELLOW}Enter first number: {RESET}"))
                y = float(input(f"{YELLOW}Enter second number: {RESET}"))
                result = function(x, y)
                print(f"{GREEN}{x} {label} {y} = {result}{RESET}\n")
                append_history(f"{x} {label} {y} = {result}")
                break
            except ValueError as e:
                print(f"{RED}Please enter valid numeric values.{RESET}" if not str(e) else f"{RED}{e}{RESET}")
                show_retry_message()

    elif choice in single_number_operations:
        while True:
            try:
                if choice == "5":
                    n = int(input(f"{YELLOW}Enter a non-negative integer: {RESET}"))
                    result = factorial(n)
                    print(f"{GREEN}Factorial of {n} = {result}{RESET}\n")
                    append_history(f"Factorial of {n} = {result}")
                else:
                    x = float(input(f"{YELLOW}Enter a non-negative number: {RESET}"))
                    result = square_root(x)
                    print(f"{GREEN}Square root of {x} = {result}{RESET}\n")
                    append_history(f"Square root of {x} = {result}")
                break
            except ValueError as e:
                print(f"{RED}{e}{RESET}")
                show_retry_message()

    else:
        print(f"{RED}Invalid choice. Please try again.{RESET}\n")