from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.your_ip.locators import *


class SearchPage():

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.yourip_locator = YourIPLocators

    # Locators
    SEARCH_FIELD = 'vm.query'
    VIEW_MY_IP_BTN = (By.CSS_SELECTOR, '.button_size_s.button_color_blue.sub-header__button')
    SEARCH_BY_SELECTOR = 'vm.searchField'
    SEARCH_BTN = (By.CSS_SELECTOR, '.search__button')
    SHOW_SAVED_CHBOX = 'vm.showSaved'
    ORDERING_SELECT = 'vm.ordering'
    SAVE_TO_MY_IP_BTN = (By.CSS_SELECTOR, '.family-header__add')

    def get_save_to_myip(self):
        return self.driver.find_element(*self.SAVE_TO_MY_IP_BTN)

    def get_save_to_myip_tour_border(self):
        return self.wait.until(EC.presence_of_element_located(*self.yourip_locator.BORDERED_STEP))

    def get_search_btn(self):
        return self.driver.find_element(*self.SEARCH_BTN)

    def click_save_family_in_tour(self):
        self.get_save_to_myip_tour_border().click()
