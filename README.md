# Playwright QA (Python + pytest)

Small Playwright test suite against SauceDemo.
- ✅ Positive login
- ✅ Negative login (error banner)
- Auto-waits, cross-browser ready.

## Run locally
```bash
py -m venv .venv
. .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m playwright install
pytest -q
