import re

import allure
import pytest

from pages.shadow_dom_page import ShadowDomPage

GUID_PATTERN = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)


@allure.feature("Shadow DOM")
@allure.title("Generate a GUID from a control inside an open shadow root")
@pytest.mark.smoke
@pytest.mark.locators
def test_generate_guid_in_shadow_dom(page):
    challenge = ShadowDomPage(page)
    challenge.load()

    guid = challenge.generate_guid()
    assert GUID_PATTERN.match(guid), f"Not a valid GUID: {guid!r}"
