"""Hidden Layers challenge: a covered element must not be clickable a second time."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class HiddenLayersPage(BasePage):
    PATH = "/hiddenlayers"

    @property
    def green_button(self) -> Locator:
        return self.page.locator("#greenButton")

    def click_green(self, timeout: int | None = None) -> None:
        self.green_button.click(timeout=timeout) if timeout else self.green_button.click()
