from pages.base_page import BasePage
from locators.cart_locators import CartLocators


class CartPage(BasePage):

    def get_page_title(self):
        return self.page.locator(CartLocators.PAGE_TITLE)

    def get_cart_items(self):
        return self.page.locator(CartLocators.CART_ITEM)

    def get_cart_quantities(self):
        return self.page.locator(CartLocators.CART_QUANTITY)

    def get_backpack(self):
        return self.page.locator(CartLocators.BACKPACK)

    def get_bike_light(self):
        return self.page.locator(CartLocators.BIKE_LIGHT)

    def get_bolt_t_shirt(self):
        return self.page.locator(CartLocators.BOLT_T_SHIRT)

    def remove_backpack(self):
        self.click(CartLocators.REMOVE_BACKPACK)

    def checkout(self):
        self.click(CartLocators.CHECKOUT_BUTTON)