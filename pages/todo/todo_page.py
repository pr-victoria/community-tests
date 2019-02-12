import time
import re

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.todo.locators import TodoLocators
from pages.wizard.locators import WizardLocators
from pages.your_ip.locators import *


class ToDoPage(BasePage):
    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.yourip_locator = YourIPLocators
        self.wizard_locator = WizardLocators
        self.todo_locator = TodoLocators
        self.search_page = SearchPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)

    def get_timeframe(self):
        pass

    def set_timeframe(self):
        pass

    def get_show_tasks_chbx(self):
        return self.wait.until(EC.visibility_of_element_located(self.todo_locator.SHOW_TASKS))

    def click_show_tasks(self):
        self.get_show_tasks_chbx().click()