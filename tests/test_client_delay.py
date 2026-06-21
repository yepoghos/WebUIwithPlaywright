import allure
import pytest
from playwright.sync_api import expect

from pages.client_delay_page import ClientDelayPage


@allure.feature("Synchronization / waits")
@allure.title("Label appears after client-side processing (~15s)")
@pytest.mark.waits
def test_client_side_label_appears(page):
    challenge = ClientDelayPage(page)
    challenge.load()

    challenge.trigger()
    expect(challenge.loaded_label).to_be_visible(timeout=20_000)
    expect(challenge.loaded_label).to_contain_text("Data calculated")
