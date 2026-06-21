# WebUIwithPlaywright

UI test automation framework for [uitestingplayground.com](http://uitestingplayground.com/),
built with **Python + Playwright + pytest**, using the **Page Object Model**, **Allure**
reporting, and a **Jenkins** pipeline that runs the suite daily.

The target site is purpose-built to exercise hard automation problems — dynamic IDs,
AJAX/client-side waits, hidden & overlapped elements, shuffled tables, non-breaking
spaces, shadow DOM, and more. Every challenge has a dedicated, self-documenting test.

---

## Highlights

- **Page Object Model** — one `BasePage` + one Page Object per challenge; tests stay thin.
- **Web-first assertions** — Playwright `expect()` with auto-waiting; no manual sleeps.
- **All 18 challenges covered** (19 tests, incl. a negative login case).
- **Parallel execution** via `pytest-xdist`; **flaky-page retries** via `pytest-rerunfailures`.
- **Allure reporting** with **trace + screenshot auto-attached on failure**.
- **Cross-browser**: Chromium (default), Firefox, WebKit via `--browser`.
- **Config via `.env`**; **lint/format** via `ruff` + `pre-commit`.
- **Jenkinsfile** with a daily cron trigger and Allure publishing.

---

## Project structure

```
WebUIwithPlaywright/
├── pages/                  # BasePage + one Page Object per challenge
│   ├── base_page.py
│   ├── dynamic_id_page.py
│   └── ... (18 page objects)
├── tests/                  # one test module per challenge (test_*.py)
├── config/
│   └── settings.py         # reads .env: base_url, browser, headless, timeout
├── utils/
│   └── logger.py
├── conftest.py             # fixtures: base_url, timeout, trace/screenshot-on-failure
├── pytest.ini              # markers, addopts (allure dir), logging
├── requirements.txt        # pinned dependencies
├── Jenkinsfile             # daily CI pipeline + Allure publish
├── ruff.toml               # lint/format config
├── .pre-commit-config.yaml
├── .env.example
└── docs/superpowers/specs/ # design document
```

---

## Prerequisites

| Tool | Version | Notes |
|------|---------|-------|
| Python | 3.12+ | 3.14 verified on the dev machine |
| Node.js | any LTS | only needed if installing Allure CLI via npm |
| JDK | 17 | required by the Allure CLI to render reports |
| Allure CLI | 2.x | `npm i -g allure-commandline`, scoop, or [releases](https://github.com/allure-framework/allure2/releases) |

---

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

# 2. Install dependencies + browser binaries
pip install -r requirements.txt
python -m playwright install --with-deps chromium

# 3. (optional) configure environment
cp .env.example .env        # then edit as needed

# 4. (optional) enable pre-commit hooks
pre-commit install
```

---

## Running the tests

```bash
# All tests (headless Chromium)
pytest

# In parallel (recommended — several tests have ~15s server-side waits)
pytest -n auto --dist loadscope

# Smoke subset only
pytest -m smoke

# A specific challenge
pytest tests/test_shadow_dom.py

# Headed / different browser
pytest --headed --browser firefox

# With auto-retry for flaky-by-design pages
pytest --reruns 1 --reruns-delay 2
```

### Markers

| Marker | Meaning |
|--------|---------|
| `smoke` | critical subset for fast CI feedback |
| `waits` | scenarios exercising synchronization/waits |
| `locators` | scenarios exercising dynamic/tricky locators |

---

## Reporting (Allure)

The suite writes results to `allure-results/` automatically (configured in `pytest.ini`).

```bash
# Open an interactive report (spins up a local server)
allure serve allure-results

# Or generate a static HTML report
allure generate allure-results -o allure-report --clean
```

On failure, the Playwright **trace** (`traces/<test>.zip`) and a **screenshot** are
attached to the corresponding Allure test. Open a trace with:

```bash
playwright show-trace traces/<test>.zip
```

---

## Configuration

All settings come from environment variables (see `.env.example`), read by
`config/settings.py`:

| Variable | Default | Description |
|----------|---------|-------------|
| `BASE_URL` | `http://uitestingplayground.com` | Target base URL |
| `BROWSER` | `chromium` | Default browser (overridable with `--browser`) |
| `HEADLESS` | `true` | Headless mode |
| `DEFAULT_TIMEOUT` | `30000` | Default Playwright timeout (ms) |

---

## CI / Jenkins

The `Jenkinsfile` is a declarative pipeline that runs the suite **daily** and publishes
an Allure report.

### One-time Jenkins setup

1. **Install plugins:** *Pipeline*, *Allure*, *Timestamper*.
2. **Global Tool Configuration:**
   - Add a **JDK 17** installation (name it e.g. `jdk-17`).
   - Add an **Allure Commandline** installation (auto-install latest 2.x).
3. **Agent prerequisites:** Python 3.12+ available as `python3`. The pipeline installs
   browser OS dependencies via `playwright install --with-deps`.
4. **Create the job:** *New Item → Pipeline* (or *Multibranch Pipeline*), point it at this
   repository, and set the script path to `Jenkinsfile`.
5. **First run:** trigger manually once so Jenkins registers the `cron` trigger.

### What the pipeline does

| Stage | Action |
|-------|--------|
| Checkout | Clones the repo |
| Setup | Creates venv, installs deps + the selected browser |
| Test | Runs `pytest` in parallel with 1 retry, writing Allure results |
| post → always | Publishes the Allure report and archives Playwright traces |

The daily trigger is `cron('H 6 * * *')` (~06:00). A `BROWSER` parameter lets you run
ad-hoc builds against Firefox or WebKit.

> **Windows agents:** replace the `sh` steps with `bat` and activate the venv via
> `.\.venv\Scripts\activate.bat`.

---

## What else this project would include at production scale

Built now: the core framework, full coverage, reporting, and daily CI. The natural next
steps for a production QA platform:

- **GitHub Actions PR gate** — run smoke tests on every pull request (complements the
  nightly Jenkins full run).
- **Cross-browser matrix** — schedule Chromium/Firefox/WebKit in parallel CI lanes.
- **Dockerization** — `mcr.microsoft.com/playwright/python` image for reproducible agents.
- **Test-data factories & API setup/teardown** — seed state via API to keep UI tests fast
  and isolated.
- **Visual regression** — Playwright screenshot comparisons for key views.
- **Flaky-test tracking** — Allure history + a quarantine marker and dashboard.
- **Failure notifications** — Slack/email on red builds.
- **Parallel sharding** across multiple agents for large suites.
- **Secrets management** for any authenticated environments (Jenkins credentials).

---

## Tech stack

`Python` · `Playwright` · `pytest` · `pytest-playwright` · `pytest-xdist` ·
`pytest-rerunfailures` · `Allure` · `ruff` · `pre-commit` · `Jenkins`
