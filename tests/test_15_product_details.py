import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetailsPage
from config.config import Config

from testdata.testdata import (
    VALID_USERNAME,
    VALID_PASSWORD
)


@pytest.mark.products
def test_product_details(page):

    page.goto(Config.BASE_URL)

    login_page = LoginPage(page)

    login_page.login(
        VALID_USERNAME,
        VALID_PASSWORD
    )

    inventory_page = InventoryPage(page)

    inventory_page.open_backpack()

    product_page = ProductDetailsPage(page)

    expect(
        product_page.get_product_name()
    ).to_have_text(
        "Sauce Labs Backpack"
    )

    expect(
        product_page.get_product_description()
    ).to_be_visible()

    expect(
        product_page.get_product_price()
    ).to_have_text(
        "$29.99"
    )

    expect(
        product_page.get_product_price()
    ).to_be_visible()