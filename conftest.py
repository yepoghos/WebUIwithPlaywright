"""Global fixtures: base URL, timeouts, and auto trace/screenshot-on-failure -> Allure."""

from pathlib import Path

import allure
import pytest
from playwright.sync_api import BrowserContext, Page

from config.settings import settings

TRACE_DIR = Path("traces")


@pytest.fixture(scope="session")
def base_url() -> str:
    """Override pytest-base-url so Page Objects can navigate by path."""
    return settings.base_url


@pytest.fixture(autouse=True)
def _configure_page(page: Page) -> None:
    page.set_default_timeout(settings.default_timeout)


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Expose each phase's result on the item so fixtures can detect failure."""
    report = yield
    setattr(item, f"rep_{report.when}", report)
    return report


@pytest.fixture(autouse=True)
def _capture_on_failure(context: BrowserContext, request: pytest.FixtureRequest):
    """Record a Playwright trace for every test; attach trace + screenshot on failure."""
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield

    failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
    if not failed:
        context.tracing.stop()
        return

    TRACE_DIR.mkdir(exist_ok=True)
    trace_path = TRACE_DIR / f"{request.node.name}.zip"
    context.tracing.stop(path=str(trace_path))
    allure.attach.file(str(trace_path), name="playwright-trace", extension="zip")
    for idx, open_page in enumerate(context.pages):
        allure.attach(
            open_page.screenshot(),
            name=f"failure-screenshot-{request.node.name}-{idx}",
            attachment_type=allure.attachment_type.PNG,
        )
