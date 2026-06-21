import allure
import pytest
from playwright.sync_api import expect

from pages.visibility_page import VisibilityPage


@allure.feature("Hidden / overlapped elements")
@allure.title("Buttons hidden via removal/size/visibility/display are reported hidden")
@pytest.mark.locators
def test_hidden_buttons_are_not_visible(page):
    challenge = VisibilityPage(page)
    challenge.load()

    challenge.hide()
    for button_id in challenge.HIDDEN_BUTTON_IDS:
        expect(challenge.button(button_id)).to_be_hidden()
