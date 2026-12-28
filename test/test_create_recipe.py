import allure
import pytest


def card_is_visible(page, recipe):
    return page.is_card_visible()

def title_matches(page, recipe):
    return page.title() == recipe["name"]

@allure.feature("Создание рецепта")
class TestCreateRecipe:
    @pytest.mark.parametrize(
        "check",
        [
            pytest.param(card_is_visible, id="card-visible"),
            pytest.param(title_matches, id="recipe-title"),
        ],
    )
    @allure.title("Создание рецепта ({param_id})")
    def test_create_recipe_shows_card(
        self, authenticated_home, create_recipe, recipe_page, recipe, check
    ):
        authenticated_home.open_create_recipe()
        create_recipe.create(recipe)

        assert check(recipe_page, recipe)
