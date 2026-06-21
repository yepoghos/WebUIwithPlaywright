import allure
import pytest
from playwright.sync_api import expect

from pages.ajax_data_page import AjaxDataPage


@allure.feature("Synchronization / waits")
@allure.title("Label appears ~15s after an AJAX request")
@pytest.mark.smoke
@pytest.mark.waits
def test_ajax_label_appears(page):
    challenge = AjaxDataPage(page)
    challenge.load()

    challenge.trigger()
    expect(challenge.loaded_label).to_be_visible(timeout=20_000)
    expect(challenge.loaded_label).to_contain_text("Data loaded")
