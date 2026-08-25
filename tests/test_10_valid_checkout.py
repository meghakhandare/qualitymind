import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config.config import Config

from testdata.testdata import VALID_USERNAME, VALID_PASSWORD, FIRST_NAME, LAST_NAME, POSTAL_CODE

@pytest.mark.checkout
def test_checkout_with_valid_details(page):
    page.goto(Config.BASE_URL)
    login_page = LoginPage(page)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    inventory_page = InventoryPage(page)

    inventory_page.add_backpack_to_cart()

    inventory_page.open_cart()

    cart_page = CartPage(page)

    cart_page.checkout()

    checkout_page = CheckoutPage(page)

    expect(checkout_page.get_page_title()).to_have_text("Checkout: Your Information")

    checkout_page.fill_customer_details(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    
    checkout_page.continue_checkout()

    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
