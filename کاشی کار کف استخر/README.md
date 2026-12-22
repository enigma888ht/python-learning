# کاشی کار کف استخر.py

This script solves the Quera problem "کاشی کار کف استخر".

## What it does

It reads the length `n` and width `m` of a pool floor in meters. It converts both values to centimeters. Each tile is 5 cm by 4 cm.

It prints how many tiles are needed: `(n // 5) * (m // 4)` after the conversion. The script uses integer division, so the result is exact.

## Input

Two integers separated by spaces: `n` and `m` in meters.

## Run

```bash
printf '2 3\n' | python3 "کاشی کار کف استخر.py"
```

## Output

```text
3000
```
