import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from config.config import Config
from testdata.testdata import VALID_USERNAME, VALID_PASSWORD


@pytest.mark.login
def test_logout(page):

    page.goto(Config.BASE_URL)

    login_page = LoginPage(page)

    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    # Assert
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    page.get_by_role("button", name="Open Menu").click()

    page.get_by_text("Logout", exact=True).click()

    expect(page).to_have_url("https://www.saucedemo.com/")

    expect(page.locator("#login-button")).to_be_visible()