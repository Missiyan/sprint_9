from pathlib import Path

BASE_URL = "https://foodgram-frontend-1.foodgram.education-services.ru"
API_URL = "https://foodgram-backend-1.foodgram.education-services.ru"
RECIPES_PATH = "/recipes"
SIGNIN_PATH = "/signin"
RECIPE_DETAILS_URL_PATTERN = r"/recipes/(?P<recipe_id>\d+)/?$"
ASSETS_DIR = "assets"
RECIPE_IMAGE_NAME = "recipe.png"

ACCOUNT_DATA = {
    "first_name": "Анна",
    "last_name": "Бортич",
}

RECIPE_DATA = {
    "name": "Картофельное пюре",
    "ingredient_query": "карто",
    "ingredient": "картофель",
    "amount": "300",
    "cooking_time": "25",
    "description": "Отварить картофель, слить воду и размять.",
    "image": Path(__file__).resolve().parent / ASSETS_DIR / RECIPE_IMAGE_NAME,
}
