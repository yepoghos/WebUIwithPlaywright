import allure
import pytest

from pages.dynamic_table_page import DynamicTablePage


@allure.feature("Locators")
@allure.title("Chrome CPU cell matches the yellow label despite shuffled columns")
@pytest.mark.smoke
@pytest.mark.locators
def test_chrome_cpu_matches_label(page):
    challenge = DynamicTablePage(page)
    challenge.load()

    cell_value = challenge.cell_value("Chrome", "CPU")
    assert cell_value == challenge.label_value()
