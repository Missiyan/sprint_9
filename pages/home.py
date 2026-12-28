import allure
from locators import foodgram as locators
from pages.base import BasePage
from test_data import RECIPES_PATH


class HomePage(BasePage):
    def open_recipes(self):
        self.open(RECIPES_PATH)

    @allure.step("Открыть форму регистрации")
    def open_signup(self):
        self.click(locators.HOME_SIGN_UP)

    @allure.step("Открыть форму входа")
    def open_signin(self):
        self.click(locators.HOME_SIGN_IN)

    @allure.step("Открыть страницу создания рецепта")
    def open_create_recipe(self):
        self.click(locators.HOME_CREATE_RECIPE)

    def is_recipes_open(self):
        return self.on_path(RECIPES_PATH)

    def is_logout_visible(self):
        return self.visible(locators.HOME_LOGOUT).is_displayed()
