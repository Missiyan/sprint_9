import allure
import pytest
from pages.signin import SignInPage


@allure.feature("Создание аккаунта")
class TestSignUp:
    @pytest.mark.parametrize(
        "check",
        [
            pytest.param(SignInPage.is_open, id="signin-url"),
            pytest.param(SignInPage.is_form_visible, id="signin-form"),
        ],
    )
    @allure.title("Регистрация ведёт к форме входа ({param_id})")
    def test_registration_opens_signin(self, home, signup, signin, account, check):
        home.open_signup()
        signup.register(account)

        assert check(signin)
