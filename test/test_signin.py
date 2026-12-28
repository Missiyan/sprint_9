import allure
import pytest
from pages.home import HomePage


@allure.feature("Авторизация")
class TestSignIn:
    @pytest.mark.parametrize(
        "check",
        [
            pytest.param(HomePage.is_recipes_open, id="recipes-url"),
            pytest.param(HomePage.is_logout_visible, id="logout-visible"),
        ],
    )
    @allure.title("Успешный вход ({param_id})")
    def test_signin_opens_recipes(self, home, signin, registered_account, check):
        home.open_signin()
        signin.sign_in(registered_account)

        assert check(home)
