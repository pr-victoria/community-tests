from selenium.webdriver.support import expected_conditions as EC

from pages.basepage import BasePage
from pages.your_ip.locators import *


class SearchPage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.yourip_locator = YourIPLocators

    # Locators
    SEARCH_FIELD = By.CSS_SELECTOR, '[ng-model="vm.query"]'
    VIEW_MY_IP_BTN = (By.CSS_SELECTOR, '.button_size_s.button_color_blue.sub-header__button')
    SEARCH_BY_SELECTOR = 'vm.searchField'
    SEARCH_BTN = By.CSS_SELECTOR, '.search__button'
    SHOW_SAVED_CHBOX = 'vm.showSaved'
    ORDERING_SELECT = 'vm.ordering'
    SAVE_TO_MY_IP_BTN = '.family-header__add.ng-scope'
    ALL_SAVE_BTNS = By.CSS_SELECTOR, '.family-header__add'


    def get_save_to_myip_tour_border(self):
        return self.wait.until(EC.presence_of_element_located(*self.yourip_locator.BORDERED_STEP))

    def get_search_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.SEARCH_BTN))

    def click_save_family_in_tour(self):
        self.get_save_to_myip_tour_border().click()

    def get_search_field(self):
        return self.wait.until(EC.visibility_of_element_located(self.SEARCH_FIELD))

    def search_patents(self, value):
        self.get_search_field().clear()
        self.get_search_field().send_keys(value)
        self.get_search_btn().click()
        self.wait_for_spinner()

    def get_all_save_btns(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.ALL_SAVE_BTNS))
