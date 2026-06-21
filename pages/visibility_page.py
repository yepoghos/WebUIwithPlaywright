"""Visibility challenge: one button hides others via several techniques."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class VisibilityPage(BasePage):
    PATH = "/visibility"

    # Buttons that Playwright reliably reports as hidden after "Hide".
    HIDDEN_BUTTON_IDS = (
        "removedButton",  # removed from DOM
        "zeroWidthButton",  # zero width
        "invisibleButton",  # visibility: hidden
        "notdisplayedButton",  # display: none
    )

    @property
    def hide_button(self) -> Locator:
        return self.page.locator("#hideButton")

    def button(self, button_id: str) -> Locator:
        return self.page.locator(f"#{button_id}")

    def hide(self) -> None:
        self.hide_button.click()
