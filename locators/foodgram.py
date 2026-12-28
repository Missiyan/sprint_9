from selenium.webdriver.common.by import By


HOME_SIGN_UP = (By.CSS_SELECTOR, "a[href='/signup']")
HOME_SIGN_IN = (By.CSS_SELECTOR, "a[href='/signin']")
HOME_CREATE_RECIPE = (By.CSS_SELECTOR, "nav a[href='/recipes/create']")
HOME_LOGOUT = (By.XPATH, "//a[normalize-space()='Выход']")

SIGNUP_FIRST_NAME = (By.NAME, "first_name")
SIGNUP_LAST_NAME = (By.NAME, "last_name")
SIGNUP_USERNAME = (By.NAME, "username")
SIGNUP_EMAIL = (By.NAME, "email")
SIGNUP_PASSWORD = (By.NAME, "password")
SIGNUP_SUBMIT = (By.XPATH, "//form//button[normalize-space()='Создать аккаунт']")

SIGNIN_EMAIL = (By.NAME, "email")
SIGNIN_PASSWORD = (By.NAME, "password")
SIGNIN_SUBMIT = (By.XPATH, "//form//button[normalize-space()='Войти']")

CREATE_RECIPE_NAME = (By.XPATH, "//label[div[normalize-space()='Название рецепта']]/input")
CREATE_RECIPE_TAG = (By.CSS_SELECTOR, "form div[class*='checkboxGroupTags'] button svg")
CREATE_RECIPE_INGREDIENT = (By.XPATH, "//label[div[normalize-space()='Ингредиенты']]/input")
CREATE_RECIPE_AMOUNT = (By.CSS_SELECTOR, "input[class*='ingredientsAmountValue']")
CREATE_RECIPE_ADD = (By.XPATH, "//form//div[normalize-space(text())='Добавить ингредиент']")
CREATE_RECIPE_ADDED = (By.CSS_SELECTOR, "span[class*='ingredientsAddedItemTitle']")
CREATE_RECIPE_TIME = (By.XPATH, "//label[div[normalize-space()='Время приготовления']]/input")
CREATE_RECIPE_DESCRIPTION = (By.CSS_SELECTOR, "form textarea")
CREATE_RECIPE_PHOTO = (By.CSS_SELECTOR, "form input[type='file']")
CREATE_RECIPE_SUBMIT = (By.XPATH, "//form//button[normalize-space()='Создать рецепт']")
CREATE_RECIPE_SUGGESTION = (By.XPATH, "//form//div[normalize-space(text())='{name}']")

RECIPE_CARD = (By.CSS_SELECTOR, "div[class*='styles_single-card__']")
RECIPE_TITLE = (By.CSS_SELECTOR, "h1[class*='single-card__title']")
RECIPE_PHOTO = (By.CSS_SELECTOR, "img[class*='single-card__image']")