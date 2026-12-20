# Payroll Calculator: CI/CD Practice

A small Python project built to practice setting up a CI/CD pipeline with GitHub Actions. Every push and pull request to `main` automatically runs the unit test suite, and successful pushes to `main` deploy a live calculator page to GitHub Pages.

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
│       └── ci.yml          # GitHub Actions CI/CD pipeline
├── site/
│   └── index.html          # Calculator page deployed to GitHub Pages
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

The workflow in `.github/workflows/ci.yml` has two jobs gated by `needs`:

1. **test**: checks out the repo, sets up Python 3.12, installs pytest, and runs the full test suite with `pytest -v`.
2. **deploy**: runs only if `test` passes and only on `main`. It publishes the `site/` folder to GitHub Pages.

If any test fails, the deploy job is skipped and the live site keeps serving the last working version. That is the core CI/CD mechanic: broken code never reaches production.

## GitHub Pages setup

One-time configuration required before the deploy job can publish:

1. The repository must be **public** (GitHub Pages requires a public repo on free accounts).
2. Go to **Settings → Pages**.
3. Under "Build and deployment", set **Source: GitHub Actions**.

Do **not** select "Deploy from a branch". That option serves a branch's files directly with no pipeline in between, so nothing would gate the deployment. Choosing "GitHub Actions" tells Pages to accept deployments only from workflow runs that use `actions/deploy-pages`, which is what our `deploy` job does after tests pass.

The live site is published at `https://<username>.github.io/payroll-ci-cd-practice/`.

## Example

```python
from payroll import calculate_gross_pay, calculate_net_pay

gross = calculate_gross_pay(45, 200)   # 9500.0 (40 regular + 5 overtime hours)
net = calculate_net_pay(gross)         # 8550.0 (after 10% tax)
```
