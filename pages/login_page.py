from pages.base_page import BasePage
from locators.login_locators import LoginLocators


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.locators = LoginLocators()

    def login(self, username, password):
        self.fill(self.locators.USERNAME, username)
        self.fill(self.locators.PASSWORD, password)
        self.click(self.locators.LOGIN_BUTTON)
       

    