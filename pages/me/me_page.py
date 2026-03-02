import re
import time

from selenium.common.exceptions import TimeoutException

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.join.locators import *
from pages.me.locators import MeLocators
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.support import expected_conditions as EC

from pages.wizard.locators import WizardLocators
from pages.your_ip.yourip_page import YourIPPage


class MePage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        self.wizard_locator = WizardLocators
        self.join_page = JoinPage(self.driver)
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators
        self.me_locator = MeLocators

    def get_firstname(self):
        return self.wait.until(EC.visibility_of_element_located(self.me_locator.FIRST_NAME))

    def get_lastname(self):
        return self.wait.until(EC.visibility_of_element_located(self.me_locator.LAST_NAME))

    def get_change_pwd(self):
        return self.wait.until(EC.visibility_of_element_located(self.me_locator.CHANGE_PWD_LINK))

    def get_old_pwd(self):
        return self.wait.until(EC.visibility_of_element_located(self.me_locator.OLD_PWD))

    def get_new_pwd(self):
        return self.wait.until(EC.visibility_of_element_located(self.me_locator.NEW_PWD))

    def get_repeat_pwd(self):
        return self.wait.until(EC.visibility_of_element_located(self.me_locator.REPEAT_PWD))

    def get_save_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.me_locator.SAVE_BTN))

    def get_save_pwd_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.me_locator.SAVE_NEW_PWD_BTN))

    def enter_firstname(self, firstname=''):
        self.get_firstname().clear()
        self.get_firstname().send_keys(firstname)

    def enter_lastname(self, lastname=''):
        self.get_lastname().clear()
        self.get_lastname().send_keys(lastname)

    def click_save_name(self):
        self.get_save_btn().click()
        self.wait_for_btn_spinner()

    def enter_old_pwd(self, pwd=''):
        self.get_old_pwd().clear()
        self.get_old_pwd().send_keys(pwd)

    def enter_new_pwd(self, pwd=''):
        self.get_new_pwd().clear()
        self.get_new_pwd().send_keys(pwd)

    def enter_rep_pwd(self, pwd=''):
        self.get_repeat_pwd().clear()
        self.get_repeat_pwd().send_keys(pwd)

    def click_save_pwd(self):
        self.get_save_pwd_btn().click()
        self.wait_for_btn_spinner()

    def click_change_pwd(self):
        self.get_change_pwd().click()