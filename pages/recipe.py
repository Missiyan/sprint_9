import re
from selenium.webdriver.support import expected_conditions as ec
from locators import foodgram as locators
from pages.base import BasePage
from test_data import RECIPE_DETAILS_URL_PATTERN


class RecipePage(BasePage):
    def is_card_visible(self):
        self.wait_for_navigation(ec.url_matches(RECIPE_DETAILS_URL_PATTERN))
        self.wait.until(ec.element_attribute_to_include(locators.RECIPE_PHOTO, "src"))
        return self.visible(locators.RECIPE_CARD).is_displayed()

    def recipe_id(self):
        match = re.search(RECIPE_DETAILS_URL_PATTERN, self.current_url())
        return match["recipe_id"] if match else None

    def title(self):
        return self.visible(locators.RECIPE_TITLE).text
