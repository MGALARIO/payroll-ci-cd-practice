# Payroll Calculator: CI/CD Practice

A small Python project built to practice setting up a CI/CD pipeline with GitHub Actions. Every push and pull request to `main` automatically runs the unit test suite on an Ubuntu runner.

## What it does

The `payroll.py` module provides two functions:

- `calculate_gross_pay(hours_worked, hourly_rate)`: computes gross pay with 1.5x overtime for any hours worked beyond 40.
- `calculate_net_pay(gross_pay, tax_rate=0.10)`: computes net pay after deducting a flat tax rate (10% by default).

Both functions validate their inputs and raise `ValueError` on negative values or invalid tax rates.

## Project structure

```
payroll-ci-cd-practice/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI pipeline
├── tests/
│   └── test_payroll.py     # Unit tests (pytest)
├── payroll.py              # Payroll calculation logic
├── pytest.ini              # pytest configuration
├── requirements.txt        # Project dependencies
└── README.md
```

## Running locally

```bash
pip install -r requirements.txt
pytest -v
```

## CI/CD pipeline

The workflow in `.github/workflows/ci.yml` triggers on every push and pull request to `main` and performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs pytest.
4. Runs the full test suite with `pytest -v`.

If any test fails, the pipeline fails and the commit is flagged on GitHub, which keeps broken code out of `main`.

## Example

```python
from payroll import calculate_gross_pay, calculate_net_pay

gross = calculate_gross_pay(45, 200)   # 9500.0 (40 regular + 5 overtime hours)
net = calculate_net_pay(gross)         # 8550.0 (after 10% tax)
```
