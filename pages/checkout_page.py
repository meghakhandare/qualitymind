from pages.base_page import BasePage
from locators.checkout_locators import CheckoutLocators


class CheckoutPage(BasePage):

    def get_page_title(self):
        return self.page.locator(CheckoutLocators.PAGE_TITLE)

    def fill_customer_details(self, first_name, last_name,postal_code):
        self.fill(CheckoutLocators.FIRST_NAME, first_name)
        self.fill(CheckoutLocators.LAST_NAME, last_name)
        self.fill(CheckoutLocators.POSTAL_CODE,postal_code)

    def continue_checkout(self):
        self.click(CheckoutLocators.CONTINUE_BUTTON)

    def get_error_message(self):
        return self.page.locator(CheckoutLocators.ERROR_MESSAGE)