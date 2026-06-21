import allure
import pytest

from pages.verify_text_page import VerifyTextPage


@allure.feature("Text verification")
@allure.title("Welcome text matches after whitespace/nbsp normalization")
@pytest.mark.locators
def test_welcome_text_normalized(page):
    challenge = VerifyTextPage(page)
    challenge.load()

    assert challenge.normalized_text() == "Welcome UserName!"
