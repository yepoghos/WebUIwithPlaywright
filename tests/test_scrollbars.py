import allure
from playwright.sync_api import expect

from pages.scrollbars_page import ScrollbarsPage


@allure.feature("Interactions")
@allure.title("Off-screen button is scrolled into view and clicked")
def test_scroll_into_view_and_click(page):
    challenge = ScrollbarsPage(page)
    challenge.load()

    challenge.click_hiding_button()
    expect(challenge.hiding_button).to_be_visible()
