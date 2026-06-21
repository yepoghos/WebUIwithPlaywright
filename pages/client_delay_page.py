"""Client Side Delay challenge: label appears after heavy client-side JS (~15s)."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class ClientDelayPage(BasePage):
    PATH = "/clientdelay"

    @property
    def trigger_button(self) -> Locator:
        return self.page.locator("#ajaxButton")

    @property
    def loaded_label(self) -> Locator:
        return self.page.locator("#content .bg-success")

    def trigger(self) -> None:
        self.trigger_button.click()
