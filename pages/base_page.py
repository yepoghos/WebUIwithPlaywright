"""BasePage: navigation, waits, and logging shared by every Page Object."""

from __future__ import annotations

from playwright.sync_api import Locator, Page

from config.settings import settings
from utils.logger import get_logger


class BasePage:
    """Common behaviour for all pages. Subclasses set ``PATH``."""

    PATH: str = "/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.log = get_logger(self.__class__.__name__)

    @property
    def url(self) -> str:
        return f"{settings.base_url}{self.PATH}"

    def load(self) -> BasePage:
        self.log.info("Navigating to %s", self.url)
        self.page.goto(self.url, wait_until="domcontentloaded")
        return self

    def scroll_into_view(self, locator: Locator) -> Locator:
        locator.scroll_into_view_if_needed()
        return locator
