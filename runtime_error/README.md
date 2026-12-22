# runtime_error.py

This file shows examples of runtime errors.

## What it does

- It divides by zero, which gives a `ZeroDivisionError`.
- It reads two numbers with `input()` inside an expression. If you type `2 3` on one line, Python gives an error.
- It has a `print()` call with no closing parenthesis, which gives a `SyntaxError`.

Because some lines fail, the script stops at the first error.

## Run

```bash
python3 runtime_error.py
```

## Expected result

Python shows an error message.
