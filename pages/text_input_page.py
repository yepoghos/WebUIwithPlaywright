"""Text Input challenge: button caption updates from typed input value."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class TextInputPage(BasePage):
    PATH = "/textinput"

    @property
    def name_field(self) -> Locator:
        return self.page.locator("#newButtonName")

    @property
    def updating_button(self) -> Locator:
        return self.page.locator("#updatingButton")

    def set_button_name(self, name: str) -> None:
        self.name_field.fill(name)
        self.updating_button.click()
