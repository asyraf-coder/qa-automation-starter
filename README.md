# QA Automation Starter (Playwright + Pytest + API)

A beginner-friendly, portfolio-ready QA Automation project demonstrating the core skills employers look for:
- **Page Object Model (POM)** in `pages/`
- **UI E2E tests** (positive + `@pytest.mark.parametrize` negative cases) against `saucedemo.com`
- **API tests** (`requests` + `pytest`) against `jsonplaceholder.typicode.com`
- **Automatic failure screenshots** in `conftest.py`
- **CI/CD pipeline** in `.github/workflows/tests.yml`

## Project Structure

```text
qa-automation-starter/
├── .github/workflows/tests.yml   # GitHub Actions CI pipeline
├── pages/                        # Page Object Model classes
│   ├── login_page.py
│   └── inventory_page.py
├── tests/
│   ├── ui/                       # Browser E2E tests
│   │   ├── test_login.py
│   │   └── test_cart.py
│   └── api/                      # REST API tests
│       └── test_users_api.py
├── conftest.py                   # Pytest fixtures & failure screenshots
├── pytest.ini                    # Pytest configuration & markers
└── requirements.txt
```

## Run Tests

```powershell
# Run all tests (headless by default)
pytest

# Run with visible browser
$env:HEADLESS="false"; pytest -m ui

# Run only smoke tests
pytest -m smoke

# Run only API tests
pytest -m api
```
