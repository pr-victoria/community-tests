from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchPage():

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    SEARCH_FIELD = 'vm.query'
    VIEW_MY_IP_BTN = (By.CSS_SELECTOR, '.button_size_s.button_color_blue.sub-header__button')
    SEARCH_BY_SELECTOR = 'vm.searchField'
    SEARCH_BTN = (By.CSS_SELECTOR, '.search__button')
    SHOW_SAVED_CHBOX = 'vm.showSaved'
    ORDERING_SELECT = 'vm.ordering'
    SAVE_TO_MY_IP_BTNS = (By.CSS_SELECTOR, '.family-header__add')
    SAVE_WITH_BORDER = (By.CSS_SELECTOR, '.ui-tour-active-step')

    def getSaveToMyIP(self):
        return self.driver.find_elements(self.SAVE_TO_MY_IP_BTNS)

    def getSaveToMyIPWithTourBorder(self):
        return self.wait.until(EC.presence_of_element_located(self.SAVE_WITH_BORDER))

    def clickSaveFamilyInTour(self):
        self.getSaveToMyIPWithTourBorder().click()