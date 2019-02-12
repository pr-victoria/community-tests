import time

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait

from pages.basepage import BasePage
from pages.experts.locators import ExpertsLocators
from pages.join.join_page import JoinPage
from pages.join.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.profile.locators import ProfileLocators
from pages.profile.profile_page import ProfilePage
from pages.wizard.locators import WizardLocators
from pages.wizard.wizard_page import WizardPage
from pages.your_ip.yourip_page import YourIPPage


class ExpertsPage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        self.wizard_locator = WizardLocators
        self.join_page = JoinPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.profile_page = ProfilePage(self.driver)
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators
        self.profile_locator = ProfileLocators
        self.experts_locator = ExpertsLocators
        self.wait_7 = WebDriverWait(driver, 7)

    def get_iptype_select(self):
        return self.wait.until(EC.element_to_be_clickable(self.experts_locator.IP_TYPE))

    def get_practices_select(self):
        return self.wait.until(EC.element_to_be_clickable(self.experts_locator.PRACTICES_IN))

    def get_sends_to_select(self):
        return self.wait.until(EC.element_to_be_clickable(self.experts_locator.SENDS_TO))

    def get_search_field(self):
        return self.wait.until(EC.visibility_of_element_located(self.experts_locator.SEARCH_FIELD))

    def fill_in_free_text(self, value):
        self.get_search_field().send_keys(value)
        self.get_search_field().send_keys(Keys.ENTER)

    def choose_iptype(self, iptype):
        self.get_iptype_select().click()
        self.get_iptype_select().send_keys(iptype)
        self.profile_page.get_item().click()

    def choose_practices_in(self, practices):
        self.get_practices_select().click()
        self.get_practices_select().send_keys(practices)
        self.profile_page.get_item().click()

    def choose_sends_cases(self, jurisdiction):
        self.get_sends_to_select().click()
        self.get_sends_to_select().send_keys(jurisdiction)
        self.profile_page.get_item().click()

    def search_for_an_expert(self, iptype, practices, value, jurisdiction=None):
        self.choose_iptype(iptype)
        self.choose_practices_in(practices)
        if jurisdiction is not None:
            self.choose_sends_cases(jurisdiction)
        self.fill_in_free_text(value)
        self.get_search_field().send_keys(Keys.ENTER)
        self.get_experts_tile_invisibility()
        self.get_experts_tile_visibility()

    def get_experts_tile_visibility(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.experts_locator.EXPERTS_TILE))

    def get_experts_tile_invisibility(self):
        return self.wait.until(EC.invisibility_of_element_located(self.experts_locator.EXPERTS_TILE))

    def get_discuss_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.experts_locator.START_DISCUSSING_BTN))

    def get_selected_number(self):
        return int(self.wait.until(EC.visibility_of_element_located(self.experts_locator.SELECTED_NUMBER)).text)

    def click_discuss(self):
        self.get_discuss_btn().click()

    def get_empty_like_btn(self):
        try:
            return self.wait_7.until(EC.visibility_of_all_elements_located(self.experts_locator.EMPTY_LIKE))
        except TimeoutException:
            return []

    def get_active_like_btn(self):
        try:
            return self.wait_7.until(EC.visibility_of_all_elements_located(self.experts_locator.ACTIVE_LIKE))
        except TimeoutException:
            return []

    def is_liked(self):
        if len(self.get_empty_like_btn()) == 1:
            return False
        elif len(self.get_active_like_btn()) == 1:
            return True

    def click_like_btn(self):
        if not self.is_liked():
            self.get_empty_like_btn()[0].click()
            self.wait_for_spinner()
            self.get_filled_like_btn()
        elif self.is_liked():
            self.get_active_like_btn()[0].click()
            self.wait_for_spinner()
            self.get_filled_like_btn()

    def get_filled_like_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.experts_locator.FILLED_LIKE))
