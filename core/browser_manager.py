from playwright.sync_api import sync_playwright
from config.config import Config
from utils.logger import get_logger

class BrowserManager:

    def __init__(self):
        self.logger = get_logger(self.__class__.__name__)
        self.logger.info("Starting browser manager")
        self.playwright = sync_playwright().start()
        browser_type = getattr(self.playwright, Config.BROWSER)
        self.browser = browser_type.launch(headless=Config.HEADLESS, slow_mo=Config.SLOW_MO)
        self.logger.info(f"Launching browser: {Config.BROWSER}")
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.logger.info("Browser, context and page created")

    def get_page(self):
        return self.page

    def close_browser(self):
        self.logger.info("Closing browser")
        self.context.close()
        self.browser.close()
        self.playwright.stop()
        self.logger.info("Browser closed successfully")