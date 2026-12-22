# test_pashmal_agha.py

This file tests `pashmal_agha.py`.

## What it does

It runs the script with three inputs and checks the output:

1. `1 1.5 500` gives `750`.
2. `5 0.5 120` gives `300`.
3. `1 0.29 100` gives `29`. This checks exact decimal math.

The test uses the standard `unittest` library and `subprocess`.

## Run

From the repo root:

```bash
python3 -m unittest discover -s test_pashmal_agha -v
```
