import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config.config import Config

from testdata.testdata import (
    VALID_USERNAME,
    VALID_PASSWORD,
    LAST_NAME,
    POSTAL_CODE
)


@pytest.mark.checkout
def test_checkout_missing_first_name(page):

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

    # First name intentionally left blank
    checkout_page.fill_customer_details(
        "",
        LAST_NAME,
        POSTAL_CODE
    )

    checkout_page.continue_checkout()

    expect(
        checkout_page.get_error_message()
    ).to_be_visible()

    expect(
        checkout_page.get_error_message()
    ).to_contain_text(
        "First Name is required"
    )