"""Non-Breaking Space challenge: caption uses a NBSP (U+00A0), not a normal space."""

from playwright.sync_api import Locator

from pages.base_page import BasePage

NBSP = " "


class NonBreakingSpacePage(BasePage):
    PATH = "/nbsp"

    @property
    def my_button(self) -> Locator:
        # Caption is "My<NBSP>Button"; an XPath with a normal space would miss it.
        return self.page.locator(f"//button[text()='My{NBSP}Button']")

    def click_button(self) -> None:
        self.my_button.click()
