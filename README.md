# My Python & Quera Learning Journey

A collection of small Python exercises from my first steps in Python, plus solutions to a few [Quera](https://quera.org) problems.

Each script lives in its own folder with a short README that explains what the script does and how to run it.

## Requirements

- Python 3 (only the standard library is used)

## Contents

### Python basics

| Folder | Topic |
| --- | --- |
| `first` | First script: `print("hello quera college")` |
| `second` | `print()` with commas and `end` |
| `variables1` | Variables and basic types |
| `type_casting1` | Type conversion with `int()` and `round()` |
| `input1`, `input2` | Reading input with `input()`, `split()`, and `map()` |
| `int and str together` | `+` and `*` with strings |
| `special_operators` | Compound assignment: `+=`, `-=`, `%=` |
| `variables_in_output` | Formatting: `%`, `.format()`, f-strings |
| `ascii1` | ASCII codes with `ord()` and `chr()` |
| `triangle` | Printing a triangle with `print()` |
| `tidy up` | Code style: spaces around operators |

### Common errors

| Folder | Topic |
| --- | --- |
| `uppercaseprinterror` | `NameError`: Python is case-sensitive |
| `indentation_error` | `IndentationError`: unexpected spaces |
| `2printnexttoeachothererror` | `SyntaxError`: two statements on one line |
| `runtime_error` | `ZeroDivisionError` and other runtime errors |

### Quera problems

| Folder | Problem |
| --- | --- |
| `behruz broken printer` | Behrooz's broken printer |
| `pashmal_agha` | پشمال‌آقا (exact decimal math with `Decimal`) |
| `شطرنج حرفه‌ای` | Professional chess pieces |
| `کاشی کار کف استخر` | Pool floor tiler |

### Tests

| Folder | Topic |
| --- | --- |
| `test_pashmal_agha` | Unit tests for `pashmal_agha` using `unittest` |

## Running a script

Change into the script's folder and run it with Python 3:

```bash
cd triangle
python3 triangle.py
```

Some scripts read input. See the README in each folder for an example input.

## Running the tests

From the repo root:

```bash
python3 -m unittest discover -s test_pashmal_agha -v
```
