"""AJAX Data challenge: a label appears ~15s after an AJAX request completes."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class AjaxDataPage(BasePage):
    PATH = "/ajax"

    @property
    def trigger_button(self) -> Locator:
        return self.page.locator("#ajaxButton")

    @property
    def loaded_label(self) -> Locator:
        return self.page.locator("#content .bg-success")

    def trigger(self) -> None:
        self.trigger_button.click()
