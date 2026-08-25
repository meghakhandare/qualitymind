import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from testdata.testdata import VALID_USERNAME, VALID_PASSWORD
from config.config import Config

@pytest.mark.smoke
@pytest.mark.login
def test_valid_login(page):
    page.goto(Config.BASE_URL)

    login_page = LoginPage(page)

    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    # Assert
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

