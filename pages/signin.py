import allure

from locators import foodgram as locators
from pages.base import BasePage
from test_data import SIGNIN_PATH


class SignInPage(BasePage):
    @allure.step("Заполнить и отправить форму входа")
    def sign_in(self, account):
        self.fill(locators.SIGNIN_EMAIL, account["username"])
        self.fill(locators.SIGNIN_PASSWORD, account["password"])
        self.click(locators.SIGNIN_SUBMIT)

    def is_open(self):
        return self.on_path(SIGNIN_PATH)

    def is_form_visible(self):
        return all(self.visible(field).is_displayed()
                   for field in (locators.SIGNIN_EMAIL, locators.SIGNIN_PASSWORD, locators.SIGNIN_SUBMIT))
