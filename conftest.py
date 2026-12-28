import json
from urllib.request import Request, urlopen
from uuid import uuid4
import allure
import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.remote.file_detector import LocalFileDetector
from pages.create_recipe import CreateRecipePage
from pages.home import HomePage
from pages.recipe import RecipePage
from pages.signin import SignInPage
from pages.signup import SignUpPage
from test_data import ACCOUNT_DATA, API_URL, BASE_URL, RECIPE_DATA


def pytest_addoption(parser):
    parser.addoption("--base-url", default=BASE_URL)
    parser.addoption("--api-url", default=API_URL)
    parser.addoption("--selenoid-uri")
    parser.addoption("--headless", action="store_true")


@pytest.fixture
def base_url(request):
    return request.config.getoption("--base-url").rstrip("/")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.set_capability("unhandledPromptBehavior", "ignore")
    options.add_argument("--window-size=1440,1000")
    remote_uri = request.config.getoption("--selenoid-uri")
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    if remote_uri:
        options.browser_version = "128.0"
        browser = webdriver.Remote(
            command_executor=remote_uri, options=options,
            file_detector=LocalFileDetector(),
        )
    else:
        browser = webdriver.Chrome(options=options)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    result = yield
    report = result.get_result()
    browser = item.funcargs.get("driver")
    if report.failed and report.when in {"setup", "call"} and browser is not None:
        try:
            screenshot = browser.get_screenshot_as_png()
        except WebDriverException:
            return
        allure.attach(screenshot, "Состояние страницы", allure.attachment_type.PNG)


@pytest.fixture
def account():
    username = f"qa_{uuid4().hex[:16]}"
    return {
        **ACCOUNT_DATA,
        "username": username,
        "email": f"{username}@example.com",
        "password": f"Qa!{uuid4().hex}",
    }


@pytest.fixture
def registered_account(pytestconfig, account):
    api_url = pytestconfig.getoption("--api-url").rstrip("/")
    request = Request(
        f"{api_url}/api/users/",
        data=json.dumps(account).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=25):
        return account


@pytest.fixture
def recipe(pytestconfig, recipe_page, registered_account):
    yield {**RECIPE_DATA, "name": f"{RECIPE_DATA['name']} {uuid4().hex[:10]}"}

    recipe_id = recipe_page.recipe_id()
    if recipe_id is None:
        return

    api_url = pytestconfig.getoption("--api-url").rstrip("/")
    credentials = {
        "email": registered_account["username"],
        "password": registered_account["password"],
    }
    login_request = Request(
        f"{api_url}/api/auth/token/login/",
        data=json.dumps(credentials).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(login_request, timeout=25) as response:
        token = json.load(response)["auth_token"]

    delete_request = Request(
        f"{api_url}/api/recipes/{recipe_id}/",
        headers={"Authorization": f"Token {token}"},
        method="DELETE",
    )
    with urlopen(delete_request, timeout=25):
        pass


@pytest.fixture
def home(driver, base_url):
    page = HomePage(driver, base_url)
    page.open_recipes()
    return page


@pytest.fixture
def signup(driver, base_url):
    return SignUpPage(driver, base_url)


@pytest.fixture
def signin(driver, base_url):
    return SignInPage(driver, base_url)


@pytest.fixture
def create_recipe(driver, base_url):
    return CreateRecipePage(driver, base_url)


@pytest.fixture
def recipe_page(driver, base_url):
    return RecipePage(driver, base_url)


@pytest.fixture
def authenticated_home(home, signin, registered_account):
    home.open_signin()
    signin.sign_in(registered_account)
    home.is_recipes_open()
    home.is_logout_visible()
    return home
