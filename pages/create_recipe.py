import allure
from selenium.webdriver.support import expected_conditions as ec
from locators import foodgram as locators
from pages.base import BasePage


class CreateRecipePage(BasePage):
    @allure.step("Выбрать ингредиент из подсказок и указать количество")
    def add_ingredient(self, recipe):
        self.fill(locators.CREATE_RECIPE_INGREDIENT, recipe["ingredient_query"])
        strategy, suggestion = locators.CREATE_RECIPE_SUGGESTION
        self.click((strategy, suggestion.format(name=recipe["ingredient"])))
        self.fill(locators.CREATE_RECIPE_AMOUNT, recipe["amount"])
        self.click(locators.CREATE_RECIPE_ADD)
        self.wait.until(ec.text_to_be_present_in_element(locators.CREATE_RECIPE_ADDED, recipe["ingredient"]))

    @allure.step("Загрузить фото рецепта")
    def upload_photo(self, image):
        self.upload_file(locators.CREATE_RECIPE_PHOTO, image)

    @allure.step("Заполнить и отправить форму рецепта")
    def create(self, recipe):
        self.fill(locators.CREATE_RECIPE_NAME, recipe["name"])
        self.wait.until(ec.presence_of_element_located(locators.CREATE_RECIPE_TAG))
        self.add_ingredient(recipe)
        self.fill(locators.CREATE_RECIPE_TIME, recipe["cooking_time"])
        self.fill(locators.CREATE_RECIPE_DESCRIPTION, recipe["description"])
        self.upload_photo(recipe["image"])
        self.click(locators.CREATE_RECIPE_SUBMIT)
