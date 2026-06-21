"""Verify Text challenge: rendered text differs from raw DOM text (nbsp/whitespace)."""

import re

from playwright.sync_api import Locator

from pages.base_page import BasePage


class VerifyTextPage(BasePage):
    PATH = "/verifytext"

    @property
    def welcome_label(self) -> Locator:
        # Scope to the playground block (.bg-primary) to avoid the example spans above.
        return self.page.locator(".bg-primary .badge-secondary")

    def normalized_text(self) -> str:
        raw = self.welcome_label.inner_text()
        return re.sub(r"\s+", " ", raw).strip()
