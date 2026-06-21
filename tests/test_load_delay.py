import allure
import pytest
from playwright.sync_api import expect

from pages.load_delay_page import LoadDelayPage


@allure.feature("Synchronization / waits")
@allure.title("Button is interactable after a slow page load")
@pytest.mark.waits
def test_button_appears_after_load_delay(page):
    challenge = LoadDelayPage(page)
    challenge.load()

    expect(challenge.button).to_be_visible()
    challenge.click_button()
