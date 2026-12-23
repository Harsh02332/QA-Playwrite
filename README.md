# QA-Playwright

My practice project for learning test automation with Playwright and pytest.

## What is in here

- `PythonBasics/`: Python basics, plus Playwright tests in `test_demo.py` that check a page title and a link
- `PytestPython/`: pytest practice with module and session fixtures
- `playwright/`: browser tests using locators and the `page` fixture
- `tests/`: the Playwright sample tests (TypeScript)
- `.github/workflows/playwright.yml`: GitHub Actions workflow that runs the tests in `tests/` on every push and pull request to `main`

## Run the Python tests

```
python -m venv .venv
.venv\Scripts\activate
pip install pytest pytest-playwright
playwright install
pytest PythonBasics
```

On macOS or Linux, activate with `source .venv/bin/activate`.

The login test in `playwright/` is skipped unless `ZESTYGO_EMAIL`, `ZESTYGO_PASSWORD` and `ZESTYGO_OTP` are set as environment variables.
