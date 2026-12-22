# pashmal_agha.py

This script solves the Quera problem "پشمال‌آقا" (problem 72877).

## What it does

It reads three numbers on one line: `n`, `k`, and `p`. The answer is `n * k * p`. The problem says the answer is a natural number.

The script uses `Decimal` from the standard library. This keeps decimal math exact. For example, `0.29 * 100` is `29`, not `28.999999999999996`.

## Input

`n`, `k`, and `p`, separated by spaces. `k` is a decimal number.

## Run

```bash
printf '1 1.5 500\n' | python3 pashmal_agha.py
```

## Output

```text
750
```

## Test

The test file is in the `test_pashmal_agha` folder. Run it from the repo root:

```bash
python3 -m unittest discover -s test_pashmal_agha -v
```
