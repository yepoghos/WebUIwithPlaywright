import allure
import pytest
from playwright.sync_api import expect

from pages.progress_bar_page import ProgressBarPage


@allure.feature("Synchronization / waits")
@allure.title("Stop the progress bar at or just past 75%")
@pytest.mark.waits
def test_stop_progress_bar_near_target(page):
    challenge = ProgressBarPage(page)
    challenge.load()

    challenge.start()
    challenge.wait_until_at_least(75)
    challenge.stop()

    value = challenge.current_value()
    assert value >= 75, f"Stopped too early at {value}%"
    assert value <= 80, f"Stopped too late at {value}%"
    expect(challenge.result).to_contain_text("Result")
