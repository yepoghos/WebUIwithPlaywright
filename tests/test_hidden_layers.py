import allure
import pytest
from playwright.sync_api import Error

from pages.hidden_layers_page import HiddenLayersPage


@allure.feature("Hidden / overlapped elements")
@allure.title("Green button cannot be clicked twice once it is covered")
@pytest.mark.locators
def test_green_button_cannot_be_clicked_twice(page):
    challenge = HiddenLayersPage(page)
    challenge.load()

    challenge.click_green()  # first click succeeds
    with pytest.raises(Error):
        challenge.click_green(timeout=3000)  # now covered by another layer
