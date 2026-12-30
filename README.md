# MyeKids360 Test Automation

[![UI tests](https://github.com/Lifat007/myekids360-playwright-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/Lifat007/myekids360-playwright-automation/actions/workflows/tests.yml)

UI and HTTP tests for [myekids360.com](https://www.myekids360.com/), written in **Python** with **Playwright** and **pytest**.

220 test cases, 8 of which document an open defect. See the [test plan](docs/TEST_PLAN.md), the [requirements coverage](docs/TRACEABILITY.md) and the [bug report](docs/BUG_REPORT.md).

## What is tested

- Navigation, English/Bangla switch and mobile menu
- Age selector and course filters, with boundary values
- Site guide, robot challenge and feature filter
- Login and trial form validation, field labels, phone layout
- Protected pages, HTTPS, security headers, CSRF and broken links
- Family area with a real test account: pages, menu, permissions, logout
- Child area with a real test account: lessons, unpaid courses, permissions
- Teacher, daycare staff and support roles with real test accounts: own records and permissions

## Design

- **Page Object Model:** locators and actions live in `pages/`, assertions live in `tests/`.
- **Safe on production:** `utils/safety.py` blocks real submissions, so no test creates a lead or an account.
- **Data-driven:** boundary values and invalid inputs use `pytest.mark.parametrize`.
- **Defects as strict `xfail`:** a known defect does not break the build, but the test fails as soon as the defect is fixed, as a reminder to update it.
- **Evidence on failure:** screenshot, Playwright trace and a self-contained HTML report.

```
pages/         page objects
tests/         tests
utils/         configuration, write guard and login sessions
test_data/     test data
docs/          test plan, requirements coverage and bug report
conftest.py    shared fixtures and report setup
```

## Setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Run

```bash
pytest                          # everything
pytest -m smoke                 # critical checks only
pytest -m known_defect          # open defects only
pytest --headed --slowmo 500    # watch the browser
pytest --browser firefox        # after: playwright install firefox
```

The tests after login are read-only and use real test accounts. A role is skipped unless its login is set: `MYEKIDS_USER` and `MYEKIDS_PASSWORD` for the family, and the same names with `CHILD`, `TEACHER`, `STAFF` or `SUPPORT`, for example `MYEKIDS_TEACHER_USER`.

```bash
pytest -m live --tracing=off --screenshot=off
```

The HTML report is saved in `reports/`. Open a failure trace with `playwright show-trace test-results/<test>/trace.zip`.

To test another environment, set `BASE_URL`.

## Continuous integration

GitHub Actions runs lint and all tests on every push, on pull requests and once a day. The report is attached to each run.
