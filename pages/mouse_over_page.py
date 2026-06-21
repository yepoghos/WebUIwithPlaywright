"""Mouse Over challenge: the link is replaced on hover (stale-element problem)."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class MouseOverPage(BasePage):
    PATH = "/mouseover"

    @property
    def click_me_link(self) -> Locator:
        # Match by text: it survives the on-hover replacement (only title/class change).
        return self.page.get_by_text("Click me", exact=True)

    @property
    def click_count(self) -> Locator:
        return self.page.locator("#clickCount")

    def click_link(self, times: int) -> None:
        for _ in range(times):
            self.click_me_link.click()

    def count(self) -> int:
        return int(self.click_count.inner_text().strip())
