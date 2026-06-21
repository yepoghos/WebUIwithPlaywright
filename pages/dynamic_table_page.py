"""Dynamic Table challenge: columns/rows shuffle, so resolve cells by header text."""

from playwright.sync_api import Locator

from pages.base_page import BasePage


class DynamicTablePage(BasePage):
    PATH = "/dynamictable"

    @property
    def warning_label(self) -> Locator:
        return self.page.locator("p.bg-warning")

    def _column_index(self, header: str) -> int:
        headers = self.page.get_by_role("columnheader").all_inner_texts()
        return [h.strip() for h in headers].index(header)

    def cell_value(self, process_name: str, column: str) -> str:
        """Return the cell value for a process row under a named column."""
        col = self._column_index(column)
        row = self.page.get_by_role("row").filter(has_text=process_name)
        return row.get_by_role("cell").nth(col).inner_text().strip()

    def label_value(self) -> str:
        """Return just the percentage from 'Chrome CPU: 4.2%'."""
        text = self.warning_label.inner_text()
        return text.split(":", 1)[1].strip()
