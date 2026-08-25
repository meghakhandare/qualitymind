import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from config.config import Config
from testdata.testdata import VALID_USERNAME, VALID_PASSWORD


@pytest.mark.cart
def test_verify_cart(page):

    page.goto(Config.BASE_URL)
    login_page = LoginPage(page)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    inventory_page = InventoryPage(page)

    inventory_page.add_backpack_to_cart()

    inventory_page.open_cart()

    cart_page = CartPage(page)

    expect(cart_page.get_page_title()).to_have_text("Your Cart")

    expect(cart_page.get_cart_items()).to_have_count(1)

    # Verify correct product
    expect(cart_page.get_backpack()).to_have_text("Sauce Labs Backpack")