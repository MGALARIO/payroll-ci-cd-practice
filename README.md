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
├── docs/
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

1. **test**: checks out the repo, sets up Python 3.12, then runs three checks:
   - `pip-audit -r requirements.txt`: fails if any dependency has a known vulnerability (CVE).
   - `pytest -v --cov=payroll --cov-report=term-missing`: runs the full test suite and reports coverage (currently ~87% of `payroll.py`).
   - `needs: test` on the next job means any failed audit or test stops the pipeline here.
2. **deploy**: runs only if `test` passes and only on `main`. It publishes the `docs/` folder to GitHub Pages.

If any test fails, the deploy job is skipped and the live site keeps serving the last working version. That is the core CI/CD mechanic: broken code never reaches production.

## CI as a safeguard

CI is a safeguard: it automatically verifies that every change still works before it gets trusted. The "continuous" part means it runs on every push, so bugs get caught at the moment they are introduced, not weeks later. The tests are the specification of correct behavior: `test_overtime_gross_pay` asserts that 45 hours at 200/hr must equal 9500, so when the overtime multiplier was changed from 1.5x to 2x, the suite caught it even though the code still ran and produced a plausible-looking number (10000).

Two honest limits of the safeguard:

- It only checks what the tests check. CI does not judge correctness; it replays your assertions. Behavior nobody wrote a check for can break silently and still deploy, so the safeguard is only as strong as the test coverage.
- `needs: test` skips deployment on failure, but does not by itself block a merge to `main`. For that, add a branch protection rule requiring the `test` check to pass.

The checks a pipeline gates on are not limited to tests. The same pattern commonly also runs builds (does the code compile or package?), linters (style violations), type checkers, and security scans. A fuller "security and quality" pipeline might add dedicated jobs such as:

- **Secret scanning** (e.g., gitleaks): scans the full git history for accidentally committed API keys, passwords, or tokens.
- **Dependency auditing** (e.g., pip-audit): fails on dependencies with known vulnerabilities. Included in this project's `test` job.
- **Coverage reporting** (e.g., pytest-cov): measures what percentage of the code the tests exercise. Included in this project's `test` job.
- **Static analysis** (e.g., SonarQube): detects bugs, code smells, duplication, and security hotspots. Requires an external SonarQube server plus `SONAR_TOKEN` and `SONAR_HOST_URL` secrets, so it is not wired up here.

This was verified live in the run history: a deliberately broken commit failed the `test` job, `deploy` was skipped, and the site kept serving the last working version until the fix was pushed.

## GitHub Pages setup

The repository must be **public** (GitHub Pages requires a public repo on free accounts). Then go to **Settings → Pages** and pick a source:

- **GitHub Actions** (the CI/CD way): Pages accepts deployments only from workflow runs that use `actions/deploy-pages`. Our `deploy` job publishes `docs/` this way, gated on `test` passing. This is the mode that demonstrates broken code never reaching production.
- **Deploy from a branch** (the simple way): GitHub serves a folder directly from the branch with no pipeline in between. Select branch `main`, folder `/docs`. Every merge to `main` goes live immediately, tested or not.

Use "Deploy from a branch" if Actions is unavailable on the account. Use "GitHub Actions" for the full gated pipeline.

The live site is published at `https://<username>.github.io/payroll-ci-cd-practice/`.

## Example

```python
from payroll import calculate_gross_pay, calculate_net_pay

gross = calculate_gross_pay(45, 200)   # 9500.0 (40 regular + 5 overtime hours)
net = calculate_net_pay(gross)         # 8550.0 (after 10% tax)
```
