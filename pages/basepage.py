import random
import string

import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from pages.join.locators import SignUpFormLocators as sf_locator
from pages.wizard.locators import WizardLocators as wizard_locator
from pages.profile.locators import ProfileLocators as profile_locator
from pages.join.locators import LoginFormLocators as lf_locator
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC


class BasePage(object):

    domains = ["hotmail.com", "gmail.com", "aol.com", "mail.com", "yahoo.com"]
    letters = string.ascii_lowercase[:12]
    millis = str(round(time.time() * 1000))
    # Locators
    WIZARD_URL = '/wizard?preserveInput'
    PROFILE_URL = '/profile/team'
    SERVICES_URL = '/profile/services'
    MEMBERS_URL = '/profile/members'
    ATTORNEYS_URL = '/profile/attorneys'
    CONFIRM_MODAL_YES_BTN = By.CSS_SELECTOR, '[ng-click="save()"]'
    CONFIRM_MODAL_NO_BTN = By.CSS_SELECTOR, '[ng-click="close()"]'
    SELECT_TOGGLE = " .ui-select-toggle"
    ITEM = By.CSS_SELECTOR, '.ui-select-choices-row-inner'
    SPINNER = By.CSS_SELECTOR, '[infinite-scroll] [ng-repeat] .icon-spinner'
    BUTTON_SPINNER = By.CSS_SELECTOR, '.icon-spinner'

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.wait_two_sec = WebDriverWait(driver, 2)

    def find_element_by_model(self, selector):
        return self.driver.find_element(*(By.CSS_SELECTOR, "[ng-model='%s']" % selector))

    def find_elements_by_model(self, selector):
        return self.driver.find_elements(*(By.CSS_SELECTOR, "[ng-model='%s']" % selector))

    def wait_for_element_visibility_by_model(self, selector):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[ng-model='%s']" % selector)))

    def get_hubspot(self):
        return self.driver.find_element(sf_locator.HUBSPOT)

    def get_random_domain(self, domains):
        return random.choice(domains)

    def get_random_name(self, length):
        return ''.join(random.choice(self.letters) for i in range(length))

    def generate_random_email(self, length):
        return self.get_random_name(length) + '@' + self.get_random_domain(self.domains)

    def wait_for_spinner(self):
        return self.wait.until_not(EC.visibility_of_element_located(self.SPINNER))

    def wait_for_btn_spinner(self):
        return self.wait.until_not(EC.visibility_of_element_located(self.BUTTON_SPINNER))

    def click_menu_item(self, menu, item_name):
        for item in menu:
            print('item',item)
            print('item text ', item.text)
            if item_name in item.text:
                print('item text matched',item.text)
                item.click()
                break

    def click_exact_matching_item(self, menu, item_name):
        for item in menu:
            print('item',item)
            print('item text ', item.text)
            if item_name == item.text:
                print('item text matched',item.text)
                item.click()
                break

    # Errors
    def get_empty_field_errors(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(lf_locator.EMPTY_ERR))
        except TimeoutException:
            return []

    def get_wrong_old_pwd(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(lf_locator.WRONG_PWD_ERR))
        except TimeoutException:
            return []

    def get_invalid_email_errors(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(lf_locator.INVALID_ERR))
        except TimeoutException:
            return []

    def get_exist_email_error(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(lf_locator.EXIST_EMAIL_ERR))
        except TimeoutException:
            return []

    def get_invalid_size_errors(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(lf_locator.SIZE_ERR))
        except TimeoutException:
            return []

    def get_invalid_password_error(self):
        return self.wait.until(EC.visibility_of_all_elements_located(lf_locator.INVALID_PSW_ERR))

    def get_invalid_URL_error(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(profile_locator.INVALID_URL_ERROR))
        except TimeoutException:
            return []

    def get_error_msg(self, error):
        if error == "empty":
            return self.get_empty_field_errors()
        if error == "invalidEmail":
            return self.get_invalid_email_errors()
        if error == "invalidPas":
            return self.get_invalid_password_error()
        if error == "existEmail":
            return self.get_exist_email_error()
        if error == "size":
            return self.get_invalid_size_errors()
        if error == "invalidURL":
            return self.get_invalid_URL_error()
        else:
            return False

    def get_yes_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.CONFIRM_MODAL_YES_BTN))

    def get_no_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.CONFIRM_MODAL_NO_BTN))

    def click_yes_btn(self):
        self.get_yes_btn().click()

    def click_no_btn(self):
        self.get_no_btn().click()

    def number_of_elements_to_be_less_than(self, locator, number):
        return lambda d: len(d.find_elements(*locator)) < number

    def number_of_elements_to_be_more_than(self, locator, number):
        return lambda d: len(d.find_elements(*locator)) > number

    def number_of_elements_to_be(self, locator, number):
        return lambda d: len(d.find_elements(*locator)) == number

    def get_select_type(self, select_type):
        return self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, (select_type + self.SELECT_TOGGLE))))

    def choose_item(self, select_type, item_name):
        self.get_select_type(select_type).click()
        self.get_select_type(select_type).send_keys(item_name)
        self.get_item().click()

    def get_item(self):
        return self.wait.until(EC.visibility_of_element_located(self.ITEM))

    def get_all_droplist_items(self):
        return self.wait_two_sec.until(EC.visibility_of_all_elements_located(self.ITEM))
