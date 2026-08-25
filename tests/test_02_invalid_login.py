import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from locators.login_locators import LoginLocators
from config.config import Config
from testdata.testdata import (INVALID_USERNAME, INVALID_PASSWORD)


@pytest.mark.login
def test_invalid_login(page):

    page.goto(Config.BASE_URL)

    login_page = LoginPage(page)

    login_page.login(INVALID_USERNAME, INVALID_PASSWORD)

    expect(page.locator(LoginLocators.LOGIN_ERROR)).to_be_visible()

    expect(page.locator(LoginLocators.LOGIN_ERROR)).to_contain_text("Username and password do not match")