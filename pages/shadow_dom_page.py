"""Shadow DOM challenge: controls live inside an open shadow root."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class ShadowDomPage(BasePage):
    PATH = "/shadowdom"

    # Playwright's CSS engine pierces open shadow roots, so #id selectors work.
    @property
    def edit_field(self) -> Locator:
        return self.page.locator("#editField")

    @property
    def generate_button(self) -> Locator:
        return self.page.locator("#buttonGenerate")

    @property
    def copy_button(self) -> Locator:
        return self.page.locator("#buttonCopy")

    def generate_guid(self) -> str:
        self.generate_button.click()
        return self.edit_field.input_value()
