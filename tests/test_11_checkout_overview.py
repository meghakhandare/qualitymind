import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage
from config.config import Config

from testdata.testdata import (
    VALID_USERNAME,
    VALID_PASSWORD,
    FIRST_NAME,
    LAST_NAME,
    POSTAL_CODE
)


@pytest.mark.checkout
def test_checkout_overview(page):

    page.goto(Config.BASE_URL)

    login_page = LoginPage(page)

    login_page.login(
        VALID_USERNAME,
        VALID_PASSWORD
    )

    inventory_page = InventoryPage(page)

    inventory_page.add_backpack_to_cart()

    inventory_page.open_cart()

    cart_page = CartPage(page)

    cart_page.checkout()

    checkout_page = CheckoutPage(page)

    checkout_page.fill_customer_details(
        FIRST_NAME,
        LAST_NAME,
        POSTAL_CODE
    )

    checkout_page.continue_checkout()

    overview_page = CheckoutOverviewPage(page)

    expect(
        overview_page.get_page_title()
    ).to_have_text("Checkout: Overview")

    expect(
        overview_page.get_cart_items()
    ).to_have_count(1)

    expect(
        overview_page.get_item_price()
    ).to_have_text("$29.99")

    expect(
        overview_page.get_subtotal()
    ).to_contain_text("29.99")

    expect(
        overview_page.get_total()
    ).to_contain_text("$")