from pages.base_page import BasePage
from locators.checkout_overview_locators import CheckoutOverviewLocators


class CheckoutOverviewPage(BasePage):

    def get_page_title(self):

        return self.page.locator(
            CheckoutOverviewLocators.PAGE_TITLE
        )

    def get_cart_items(self):

        return self.page.locator(
            CheckoutOverviewLocators.CART_ITEM
        )

    def get_item_price(self):

        return self.page.locator(
            CheckoutOverviewLocators.ITEM_PRICE
        )

    def get_subtotal(self):

        return self.page.locator(
            CheckoutOverviewLocators.SUBTOTAL
        )

    def get_tax(self):

        return self.page.locator(
            CheckoutOverviewLocators.TAX
        )

    def get_total(self):

        return self.page.locator(
            CheckoutOverviewLocators.TOTAL
        )

    def finish_purchase(self):

        self.click(
            CheckoutOverviewLocators.FINISH_BUTTON
        )