from selenium.common.exceptions import UnexpectedAlertPresentException
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 15)

    def open(self, path):
        self.driver.get(f"{self.base_url}{path}")

    def current_url(self):
        return self.driver.current_url

    def on_path(self, path):
        return self.wait_for_navigation(ec.url_to_be(f"{self.base_url}{path}"))

    def wait_for_navigation(self, expected_url):
        result = self.wait.until(ec.any_of(ec.alert_is_present(), expected_url))
        if result is not True:
            message = result.text
            result.dismiss()
            raise UnexpectedAlertPresentException(
                "Foodgram отклонил действие", alert_text=message
            )
        return result

    def visible(self, locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(ec.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        self.visible(locator).send_keys(value)

    def upload_file(self, locator, path):
        field = self.wait.until(ec.presence_of_element_located(locator))
        field.send_keys(str(path.resolve(strict=True)))
