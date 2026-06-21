"""Class Attribute challenge: pick the primary button by a single class token."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class ClassAttributePage(BasePage):
    PATH = "/classattr"

    @property
    def primary_button(self) -> Locator:
        # Three buttons share "btn ... btn-test"; select the blue one by btn-primary.
        return self.page.locator("button.btn-primary")

    def click_primary_and_capture_alert(self) -> str:
        """Click the blue button and return the dialog message it raises."""
        messages: list[str] = []

        def _handle(dialog) -> None:
            messages.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", _handle)
        self.primary_button.click()
        self.page.wait_for_timeout(200)
        return messages[0] if messages else ""
