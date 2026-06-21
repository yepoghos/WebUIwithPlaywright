"""Scrollbars challenge: target button sits outside the visible scroll area."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class ScrollbarsPage(BasePage):
    PATH = "/scrollbars"

    @property
    def hiding_button(self) -> Locator:
        return self.page.locator("#hidingButton")

    def click_hiding_button(self) -> None:
        self.scroll_into_view(self.hiding_button).click()
