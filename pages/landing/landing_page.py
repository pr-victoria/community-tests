from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.landing.locators import LandingLocators
from pages.navigation_on_page import NavigationOnPage


class LandingPage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.landing_locator = LandingLocators

    def get_searchbox(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.SEARCHBOX))

    def get_search_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.landing_locator.SEARCHBTN))

    def click_search_btn(self):
        self.get_search_btn().click()

    def get_request_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.REQUEST_FULL_IP_BTN))

    def get_blurred_block(self):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.content-table__tbody_blur')))

    def get_autocomplete(self):
        return self.driver.find_elements(*self.landing_locator.AUTOCOMPLETE)

    def get_autocomplete_items(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.landing_locator.AUTOCOMPLETE_ITEMS))

    def get_first_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.FIRST_NAME))

    def get_last_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.LAST_NAME))

    def get_company(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.COMPANY))

    def get_email(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.EMAIL))

    def get_ok(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.OK_BTN))

    def get_cancel(self):
        return self.wait.until(EC.visibility_of_element_located(self.landing_locator.CANCEL))

    def get_request_modal(self):
        return self.driver.find_elements_by_css_selector('.modal')

    def get_nf_email(self):
        return self.wait.until(EC.element_to_be_clickable(self.landing_locator.NOT_FOUND_EMAIL))

    def get_find_my_ip(self):
        return self.wait.until(EC.element_to_be_clickable(self.landing_locator.NOT_FOUND_FIND_MY_IP_BTN))

    def search(self, query):
        self.get_searchbox().send_keys(query)

    def click_autocomplete_item(self):
        self.get_autocomplete_items()[1].click()

    def click_request_btn(self):
        self.get_request_btn().click()

    def enter_firstname(self, firstname):
        self.get_first_name().send_keys(firstname)

    def enter_lastname(self, lastname):
        self.get_last_name().send_keys(lastname)

    def enter_company(self, company):
        self.get_company().clear()
        self.get_company().send_keys(company)

    def enter_email(self, email):
        self.get_email().send_keys(email)

    def click_ok(self):
        self.get_ok().click()
        self.wait_for_btn_spinner()

    def click_ok_confirm(self):
        self.wait.until(EC.element_to_be_clickable(self.landing_locator.CONFIRM_OK_BTN)).click()

    def fill_in_all_fields(self, firstname='', lastname='', company=None, email=''):
        self.enter_firstname(firstname)
        self.enter_lastname(lastname)
        if not company == None:
            self.enter_company(company)
        self.enter_email(email)

    def enter_email_address(self, email):
        self.get_nf_email().send_keys(email)

    def click_find_my_ip(self):
        self.get_find_my_ip().click()
        self.wait_for_btn_spinner()