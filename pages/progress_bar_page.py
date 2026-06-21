"""Progress Bar challenge: start, wait until >= target, then stop accurately."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class ProgressBarPage(BasePage):
    PATH = "/progressbar"

    @property
    def start_button(self) -> Locator:
        return self.page.locator("#startButton")

    @property
    def stop_button(self) -> Locator:
        return self.page.locator("#stopButton")

    @property
    def progress_bar(self) -> Locator:
        return self.page.locator("#progressBar")

    @property
    def result(self) -> Locator:
        return self.page.locator("#result")

    def current_value(self) -> int:
        return int(self.progress_bar.get_attribute("aria-valuenow"))

    def start(self) -> None:
        self.start_button.click()

    def stop(self) -> None:
        self.stop_button.click()

    def wait_until_at_least(self, target: int, timeout_ms: int = 60_000) -> None:
        self.page.wait_for_function(
            "target => parseInt(document.querySelector('#progressBar')"
            ".getAttribute('aria-valuenow')) >= target",
            arg=target,
            timeout=timeout_ms,
        )
