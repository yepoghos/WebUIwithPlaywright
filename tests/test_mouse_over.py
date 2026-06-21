import allure
import pytest
from playwright.sync_api import expect

from pages.mouse_over_page import MouseOverPage


@allure.feature("Interactions")
@allure.title("Two clicks on a hover-replaced link increment the counter by 2")
@pytest.mark.locators
def test_click_count_increases_by_two(page):
    challenge = MouseOverPage(page)
    challenge.load()

    challenge.click_link(times=2)
    expect(challenge.click_count).to_have_text("2")
