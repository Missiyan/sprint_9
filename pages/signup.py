import allure
from locators import foodgram as locators
from pages.base import BasePage


class SignUpPage(BasePage):
    @allure.step("Заполнить и отправить форму регистрации")
    def register(self, account):
        self.fill(locators.SIGNUP_FIRST_NAME, account["first_name"])
        self.fill(locators.SIGNUP_LAST_NAME, account["last_name"])
        self.fill(locators.SIGNUP_USERNAME, account["username"])
        self.fill(locators.SIGNUP_EMAIL, account["email"])
        self.fill(locators.SIGNUP_PASSWORD, account["password"])
        self.click(locators.SIGNUP_SUBMIT)
