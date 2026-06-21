import allure
from playwright.sync_api import expect

from pages.text_input_page import TextInputPage


@allure.feature("Interactions")
@allure.title("Button caption reflects typed input value")
def test_button_name_updates_from_input(page):
    challenge = TextInputPage(page)
    challenge.load()

    new_name = "QA Automation"
    challenge.set_button_name(new_name)
    expect(challenge.updating_button).to_have_text(new_name)
