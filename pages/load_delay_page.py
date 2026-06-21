"""Load Delay challenge: button is present only after a slow page load."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class LoadDelayPage(BasePage):
    PATH = "/loaddelay"

    @property
    def button(self) -> Locator:
        return self.page.get_by_role("button", name="Button Appearing After Delay")

    def click_button(self) -> None:
        self.button.click()
