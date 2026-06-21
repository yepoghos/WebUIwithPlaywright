"""Dynamic ID challenge: locate a button whose id is randomised on each load."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class DynamicIdPage(BasePage):
    PATH = "/dynamicid"

    @property
    def button(self) -> Locator:
        # Locate by stable role/text, never by the random id.
        return self.page.get_by_role("button", name="Button with Dynamic ID")

    def click_button(self) -> None:
        self.button.click()
