from pages.base_page import BasePage
from locators.product_details_locators import ProductDetailsLocators


class ProductDetailsPage(BasePage):

    def get_product_name(self):

        return self.page.locator(
            ProductDetailsLocators.PRODUCT_NAME
        )

    def get_product_description(self):

        return self.page.locator(
            ProductDetailsLocators.PRODUCT_DESCRIPTION
        )

    def get_product_price(self):

        return self.page.locator(
            ProductDetailsLocators.PRODUCT_PRICE
        )

    def add_to_cart(self):

        self.click(
            ProductDetailsLocators.ADD_TO_CART
        )