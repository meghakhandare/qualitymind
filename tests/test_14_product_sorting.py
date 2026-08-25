import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import Config

from testdata.testdata import (
    VALID_USERNAME,
    VALID_PASSWORD
)


@pytest.mark.products
def test_sort_products_price_low_to_high(page):

    page.goto(Config.BASE_URL)

    login_page = LoginPage(page)

    login_page.login(
        VALID_USERNAME,
        VALID_PASSWORD
    )

    inventory_page = InventoryPage(page)

    inventory_page.sort_products("lohi")

    prices = inventory_page.get_product_prices()

    price_values = []

    for i in range(prices.count()):

        price_text = prices.nth(i).inner_text()

        price_value = float(
            price_text.replace("$", "")
        )

        price_values.append(price_value)

    assert price_values == sorted(price_values)