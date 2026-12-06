"""
Project 01 - Calculator
Learn: functions, if/elif, loops, input validation, error handling, dictionaries.

Run:  python calculator.py
"""

import math

# Number of decimal places shown in results - change this to 2, 6, etc.
DECIMALS = 4


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("You can't divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("You can't take modulus by zero.")
    return a % b


# A dictionary maps each menu choice to (symbol, function).
# Add your own operation here, e.g. "7": ("max", max)
OPERATIONS = {
    "1": ("+", add),
    "2": ("-", subtract),
    "3": ("*", multiply),
    "4": ("/", divide),
    "5": ("^", power),
    "6": ("%", modulus),
}


def read_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print(f"  '{text}' is not a number. Try again.")


def show_menu():
    print("\n=== Python Calculator ===")
    for key, (symbol, func) in OPERATIONS.items():
        print(f"  {key}. {func.__name__.title():<10} ({symbol})")
    print("  7. Square root")
    print("  h. History")
    print("  q. Quit")


def main():
    history = []  # every calculation is stored here as a string

    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        if choice == "h":
            print("\n--- History ---")
            print("\n".join(history) if history else "  No calculations yet.")
            continue

        if choice == "7":
            n = read_number("Enter a number: ")
            if n < 0:
                print("  Square root of a negative number isn't a real number.")
                continue
            result = round(math.sqrt(n), DECIMALS)
            line = f"sqrt({n}) = {result}"
            print("  Result:", line)
            history.append(line)
            continue

        if choice not in OPERATIONS:
            print("  Invalid choice. Pick from the menu.")
            continue

        symbol, func = OPERATIONS[choice]
        a = read_number("First number: ")
        b = read_number("Second number: ")

        try:
            result = round(func(a, b), DECIMALS)
        except ZeroDivisionError as err:
            print("  Error:", err)
            continue

        line = f"{a} {symbol} {b} = {result}"
        print("  Result:", line)
        history.append(line)


if __name__ == "__main__":
    main()
