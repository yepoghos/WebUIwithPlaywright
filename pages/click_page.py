"""Click challenge: the button ignores DOM-event clicks; needs a real mouse click."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class ClickPage(BasePage):
    PATH = "/click"

    @property
    def bad_button(self) -> Locator:
        return self.page.locator("#badButton")

    def click_button(self) -> None:
        # Playwright issues a trusted physical click, so this succeeds.
        self.bad_button.click()
