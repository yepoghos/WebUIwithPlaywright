"""Sample App challenge: login form (any user, password must be 'pwd')."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class SampleAppPage(BasePage):
    PATH = "/sampleapp"
    VALID_PASSWORD = "pwd"

    @property
    def username_field(self) -> Locator:
        return self.page.locator("input[name='UserName']")

    @property
    def password_field(self) -> Locator:
        return self.page.locator("input[name='Password']")

    @property
    def login_button(self) -> Locator:
        return self.page.locator("#login")

    @property
    def status_label(self) -> Locator:
        return self.page.locator("#loginstatus")

    def login(self, username: str, password: str) -> None:
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.login_button.click()

    def status_text(self) -> str:
        return self.status_label.inner_text().strip()
