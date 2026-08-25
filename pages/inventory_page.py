from pages.base_page import BasePage
from locators.inventory_locators import InventoryLocators


class InventoryPage(BasePage):

    def get_page_title(self):
        return self.page.locator(InventoryLocators.PAGE_TITLE)

    def get_products(self):
        return self.page.locator(InventoryLocators.PRODUCTS)

    def add_backpack_to_cart(self):
        self.click(InventoryLocators.ADD_BACKPACK)

    def add_bike_light_to_cart(self):
        self.click(InventoryLocators.ADD_BIKE_LIGHT)

    def add_bolt_t_shirt_to_cart(self):
        self.click(InventoryLocators.ADD_BOLT_T_SHIRT)

    def open_cart(self):
        self.click(InventoryLocators.CART)

    def sort_products(self, value):
        self.page.locator(InventoryLocators.SORT_DROPDOWN).select_option(value)

    def get_product_names(self):
        return self.page.locator(InventoryLocators.PRODUCT_NAMES)

    def get_product_prices(self):
        return self.page.locator(InventoryLocators.PRODUCT_PRICES)

    def open_backpack(self):
        self.click(InventoryLocators.BACKPACK_LINK)