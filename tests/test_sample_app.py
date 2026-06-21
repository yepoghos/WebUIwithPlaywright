import allure
import pytest
from playwright.sync_api import expect

from pages.sample_app_page import SampleAppPage


@allure.feature("Sample App / login")
@allure.title("Successful login greets the user")
@pytest.mark.smoke
def test_login_success(page):
    challenge = SampleAppPage(page)
    challenge.load()

    challenge.login("qa_engineer", SampleAppPage.VALID_PASSWORD)
    expect(challenge.status_label).to_have_text("Welcome, qa_engineer!")


@allure.feature("Sample App / login")
@allure.title("Login with a wrong password is rejected")
def test_login_invalid_password(page):
    challenge = SampleAppPage(page)
    challenge.load()

    challenge.login("qa_engineer", "wrong_password")
    expect(challenge.status_label).to_contain_text("Invalid")
