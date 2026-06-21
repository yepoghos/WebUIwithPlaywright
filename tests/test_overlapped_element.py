import allure
import pytest

from pages.overlapped_element_page import OverlappedElementPage


@allure.feature("Hidden / overlapped elements")
@allure.title("Text is entered into a partially overlapped input after scrolling")
@pytest.mark.locators
def test_enter_text_into_overlapped_input(page):
    challenge = OverlappedElementPage(page)
    challenge.load()

    value = "automation@qa"
    challenge.enter_name(value)
    assert challenge.name_value() == value
