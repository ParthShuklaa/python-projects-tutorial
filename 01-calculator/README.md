# 01 · Calculator: master programming logic

**Goal:** a menu-driven calculator that never crashes on bad input and remembers your history.

## Step-by-step build

1. **Write one function per operation** (`add`, `subtract`, `multiply`, `divide`, `power`, `modulus`). In `divide`, raise `ZeroDivisionError` when `b == 0`.
2. **Map menu choices to functions** in a dictionary: `OPERATIONS = {"1": ("+", add), ...}`. This replaces a long chain of `if/elif`.
3. **Write `read_number()`**: a `while True` loop that calls `float(input())` inside `try/except ValueError`, so typing "abc" asks again instead of crashing.
4. **Build the main loop**: show the menu, read a choice, handle `q` (quit) and `h` (history), look up the function, call it.
5. **Catch errors** from the operation with `try/except ZeroDivisionError` and print a friendly message.
6. **Store history** by appending each result string to a list.

## Run it

```bash
python calculator.py
```

```
=== Python Calculator ===
  1. Add        (+)
  ...
Choose an option: 4
First number: 10
Second number: 0
  Error: You can't divide by zero.
```

Change `DECIMALS` at the top of the file to control rounding.

## Level up

1. Add a new operation (e.g. percentage) by adding **one line** to `OPERATIONS`.
2. Save history to `history.txt` so it survives restarts.
3. Accept a whole expression like `12 * (3 + 4)` safely using the `ast` module (never use `eval`).
