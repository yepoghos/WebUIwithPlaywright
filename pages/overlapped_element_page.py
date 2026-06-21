"""Overlapped Element challenge: input is partly covered; scroll before typing."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class OverlappedElementPage(BasePage):
    PATH = "/overlapped"

    @property
    def name_field(self) -> Locator:
        return self.page.locator("#name")

    def enter_name(self, value: str) -> None:
        # This input ignores DOM-event value setting (fill leaves it empty),
        # so scroll it into view and send real keystrokes.
        field = self.scroll_into_view(self.name_field)
        field.click()
        field.press_sequentially(value)

    def name_value(self) -> str:
        return self.name_field.input_value()
