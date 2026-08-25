import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import Config
from testdata.testdata import VALID_USERNAME, VALID_PASSWORD


@pytest.mark.products
def test_products_page(page):
    page.goto(Config.BASE_URL)

    login_page = LoginPage(page)

    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    inventory_page = InventoryPage(page)

    expect(inventory_page.get_page_title()).to_have_text("Products")

    expect(inventory_page.get_products()).to_have_count(6)

