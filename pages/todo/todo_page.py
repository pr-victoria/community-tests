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

    def get_timeframe(self, value):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(
                (By.XPATH, "//button[@ng-click='vm.setTimeframe(option.value)' and contains(., '%s')]" %value)))
        except TimeoutException:
            return []

    def set_timeframe(self, value):
        self.get_timeframe(value).click()

    def get_task_by_name(self, name=''):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(
                (By.XPATH, "//div[@class='task-item__head' and contains(.,'%s')]" %name)))
        except TimeoutException:
            return []

    def click_the_task(self, name):
        self.get_task_by_name(name).click()

    def get_start_talking_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.todo_locator.START_TALKING))

    def click_start_talking(self):
        self.get_start_talking_btn().click()

    def get_discard_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.todo_locator.DISCARD_TASK))

    def click_discard_task(self):
        self.get_discard_btn().click()

    def get_search_filter(self):
        return self.wait.until(EC.element_to_be_clickable(self.todo_locator.SEARCH_FIELD))

    def enter_search_string(self, value):
        self.get_search_filter().send_keys(value)
        self.get_search_filter().send_keys(Keys.ENTER)
        self.wait.until(self.number_of_elements_to_be(self.todo_locator.TASK, 1))

    def get_action_select(self):
        return self.wait.until(EC.visibility_of_element_located(self.todo_locator.ACTION))

    def select_action(self, action_type):
        self.get_action_select().click()
        if action_type == 'pekama':
            self.get_all_droplist_items()[0].click()
        if action_type == 'attorney':
            self.get_all_droplist_items()[1].click()
        self.click_start_talking()
