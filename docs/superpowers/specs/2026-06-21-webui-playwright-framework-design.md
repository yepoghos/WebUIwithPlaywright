# WebUIwithPlaywright — UI Test Automation Framework Design

**Date:** 2026-06-21
**Author:** QA Engineering
**Status:** Approved

## Purpose

A maintainable, CI-ready UI test automation framework demonstrating senior-level QA
practices, targeting [uitestingplayground.com](http://uitestingplayground.com/) — a site
purpose-built to exercise hard automation scenarios (dynamic locators, AJAX waits,
hidden/overlapped elements, shadow DOM, etc.). Runs daily in Jenkins.

## Stack

- **Language:** Python 3.12+ (3.14 on dev machine)
- **Runner:** `pytest` + `pytest-playwright` (sync API)
- **Browser automation:** Playwright (Chromium default; Firefox/WebKit supported via `--browser`)
- **Reporting:** `allure-pytest` + Allure CLI (requires JDK 17)
- **Parallelism:** `pytest-xdist`
- **Flaky-page retries:** `pytest-rerunfailures`
- **Lint/format:** `ruff` + `pre-commit`
- **Config:** `python-dotenv` (`.env`), `config/settings.py`

## Architecture — Page Object Model

```
WebUIwithPlaywright/
├── pages/            # BasePage + one Page Object per challenge
├── tests/            # one test module per challenge (test_*.py)
├── config/           # settings.py reads .env (base_url, timeouts, browser, headless)
├── utils/            # logger and shared helpers
├── conftest.py       # fixtures: context/page, auto screenshot+trace on failure -> Allure
├── pytest.ini        # markers, addopts, allure results dir
├── requirements.txt
├── Jenkinsfile       # daily cron, install, run, publish Allure
├── ruff.toml, .pre-commit-config.yaml, .gitignore, .env.example
└── README.md
```

### Principles
- **BasePage** owns navigation, explicit-wait wrappers, and logging. Each challenge page
  subclasses it and exposes intent-revealing methods (e.g. `DynamicIdPage.click_button()`).
- **Tests are thin:** arrange through Page Objects, assert with Playwright web-first
  assertions (`expect`). No raw selectors in tests.
- **Auto-artifacts on failure:** screenshot + Playwright trace attached to the Allure report.
- **One clear purpose per unit;** small focused files.

## Coverage — all 18 UITestingPlayground scenarios

Dynamic ID, Class Attribute, Hidden Layers, Load Delay, AJAX Data, Client Side Delay,
Click, Text Input, Scrollbars, Dynamic Table, Verify Text, Progress Bar, Visibility,
Sample App (login), Mouse Over, Non-Breaking Space, Overlapped Element, Shadow DOM.

A critical subset is tagged `@pytest.mark.smoke` for fast CI feedback.

## CI — Jenkins

Declarative `Jenkinsfile`:
- `triggers { cron('H 6 * * *') }` — runs daily ~06:00.
- Stages: checkout → Python venv → `pip install` → `playwright install --with-deps chromium`
  → `pytest` (xdist + allure results) → publish Allure report + archive traces.
- `post { always { ... } }` publishes the report even when tests fail.
- README documents required Jenkins plugins (Allure, Pipeline) and global tool config (JDK, Allure).

## GitHub

Repo: `https://github.com/yepoghos/WebUIwithPlaywright` (public). Pushed via `gh` CLI.

## Roadmap (documented, not built now)

GitHub Actions PR gate, cross-browser matrix, visual regression, API setup/teardown,
test-data factories, flaky-test dashboard, Slack/email failure alerts, parallel sharding,
Dockerization.

## Success criteria

- All 18 tests pass locally against the live site (Chromium, headless).
- `allure generate` produces a report from a run.
- Pushed to GitHub; `Jenkinsfile` present with daily trigger and Allure publish.
