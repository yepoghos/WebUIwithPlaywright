import allure
import pytest
from playwright.sync_api import Page, expect

from pages.dynamic_id_page import DynamicIdPage


@allure.feature("Locators")
@allure.title("Button with a dynamic id is located by stable attributes")
@pytest.mark.smoke
@pytest.mark.locators
def test_dynamic_id_button_is_clickable(page: Page):
    challenge = DynamicIdPage(page)
    challenge.load()

    expect(challenge.button).to_be_visible()
    challenge.click_button()
    expect(challenge.button).to_be_enabled()
