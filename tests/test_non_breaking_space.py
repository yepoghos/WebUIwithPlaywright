import allure
import pytest
from playwright.sync_api import expect

from pages.non_breaking_space_page import NonBreakingSpacePage


@allure.feature("Locators")
@allure.title("Button with a non-breaking space in its caption is located and clicked")
@pytest.mark.locators
def test_nbsp_button_is_clickable(page):
    challenge = NonBreakingSpacePage(page)
    challenge.load()

    expect(challenge.my_button).to_be_visible()
    challenge.click_button()
