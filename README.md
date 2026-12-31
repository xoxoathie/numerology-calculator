# Numerology Calculator

CS50P final project: a Python numerology calculator for Life Path, Expression, and Soul Urge numbers.

#### Video Demo: [YouTube](https://youtu.be/Q1WkT_0pN1o?si=QZvV4Xa9XbK2xWwE)

#### Description:
This project is a **Numerology Calculator** built in Python as my final project for Harvard's CS50 Programming with Python (CS50P). The program prompts the user for their full name and birth date, validates the input, and then calculates three core numerology numbers:

- **Life Path Number** — derived from the birth date (YYYY-MM-DD). All digits are summed and reduced to a single digit, preserving master numbers 11, 22, and 33.
- **Expression (Destiny) Number** — derived from all letters in the full name using the Pythagorean system (A=1 … I=9, J=1, etc.), reduced in the same way.
- **Soul Urge Number** — derived from the vowels (A, E, I, O, U) in the full name.

The program also includes a `get_meaning` function that returns a brief interpretation for each number (1–9, 11, 22, 33).

## How to run

```bash
python project.py
```

Then enter your full name and birth date in YYYY-MM-DD format when prompted.

## How to test

```bash
pytest test_project.py
```

The test suite covers date parsing (valid, wrong format, and invalid calendar dates), number reduction including master numbers, and the Life Path, Expression, and Soul Urge calculations.

## Files
- `project.py` — main program and calculation functions
- `test_project.py` — pytest unit tests

Built for Harvard's CS50 Programming with Python (CS50P).
