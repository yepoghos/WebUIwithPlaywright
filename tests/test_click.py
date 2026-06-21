import re

import allure
import pytest
from playwright.sync_api import expect

from pages.click_page import ClickPage


@allure.feature("Interactions")
@allure.title("A trusted physical click is accepted where DOM-event clicks are ignored")
@pytest.mark.smoke
def test_button_turns_green_on_real_click(page):
    challenge = ClickPage(page)
    challenge.load()

    challenge.click_button()
    expect(challenge.bad_button).to_have_class(re.compile(r"btn-success"))
