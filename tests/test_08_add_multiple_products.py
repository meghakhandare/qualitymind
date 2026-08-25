import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from config.config import Config

from testdata.testdata import VALID_USERNAME, VALID_PASSWORD


@pytest.mark.cart
def test_add_multiple_products_to_cart(page):
    page.goto(Config.BASE_URL)
    login_page = LoginPage(page)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    inventory_page = InventoryPage(page)

    inventory_page.add_backpack_to_cart()

    inventory_page.add_bike_light_to_cart()

    inventory_page.add_bolt_t_shirt_to_cart()

    inventory_page.open_cart()

    cart_page = CartPage(page)

    # Verify product is in cart
    expect(cart_page.get_cart_items()).to_have_count(3)

    expect(cart_page.get_backpack()).to_be_visible()
    expect(cart_page.get_bike_light()).to_be_visible()
    expect(cart_page.get_bolt_t_shirt()).to_be_visible()