from playwright.sync_api import Page
from utils.logger import get_logger

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = get_logger(self.__class__.__name__)


    def click(self, selector:str):
        self.logger.info(f"Clicking element: {selector}")
        try:
            self.page.locator(selector).click()

        except Exception as error:
            self.logger.error(f"Failed to click element: {selector}")

            self.logger.error(f"Error: {error}")

            raise
        

    def fill(self, selector:str, text:str):
        self.logger.info(f"Filling element: {selector}")
        try:
            self.page.locator(selector).fill(text)

        except Exception as error:
            self.logger.error(f"Failed to fill element: {selector}")

            self.logger.error(f"Error: {error}")

            raise

    def get_text(self, selector):
        self.logger.info(f"Getting text from: {selector}")
        try:
            return self.page.locator(selector).inner_text()

        except Exception as error:
            self.logger.error(f"Failed to get text from element: {selector}")

            self.logger.error(f"Error: {error}")

            raise