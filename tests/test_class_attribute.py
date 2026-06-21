import allure
import pytest

from pages.class_attribute_page import ClassAttributePage


@allure.feature("Locators")
@allure.title("Primary button is selected by the btn-primary class token")
@pytest.mark.locators
def test_primary_button_raises_alert(page):
    challenge = ClassAttributePage(page)
    challenge.load()

    message = challenge.click_primary_and_capture_alert()
    assert "primary" in message.lower(), f"Unexpected alert message: {message!r}"
