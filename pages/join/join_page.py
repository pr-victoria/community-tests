import time

from selenium.common.exceptions import NoSuchElementException

from pages.join.locators import *
from pages.navigation_on_page import NavigationOnPage
from pages.join.emailVerifyImap import EmailChecking
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class JoinPage():

    def __init__(self, driver):
        self.driver = driver
        self.nav_page = NavigationOnPage(self.driver)
        self.email_check = EmailChecking()
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators

    def find_element_by_model(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)

    def find_elements_by_model(self, selector):
        return self.driver.find_elements(*(By.CSS_SELECTOR, "[ng-model='%s']" % selector))

    def get_hubspot(self):
        return self.driver.find_element(*self.sf_locator.HUBSPOT)

    # Login section
    def get_login_email(self):
        return self.find_element_by_model(self.lf_locator.EMAIL)

    def get_login_password(self):
        return self.find_element_by_model(self.lf_locator.PASSWORD)

    def get_login_btn(self):
        return self.driver.find_element(*self.lf_locator.SUBMIT)

    # Errors
    def get_empty_field_errors(self):
        return self.driver.find_elements(*self.lf_locator.EMPTY_ERR)

    def get_invalid_email_errors(self):
        return self.driver.find_elements(*self.lf_locator.INVALID_ERR)

    def get_exist_email_error(self):
        return self.driver.find_element(*self.lf_locator.EXIST_EMAIL_ERR)

    def get_invalid_size_errors(self):
        return self.driver.find_elements(*self.lf_locator.SIZE_ERR)

    def get_invalid_password_error(self):
        return self.driver.find_element(*self.lf_locator.INVALID_PSW_ERR)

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
        else:
            return False

    def enter_email(self, email, type):
        if type == "login":
            self.get_login_email().clear()
            self.get_login_email().send_keys(email)
        elif type == "signup":
            self.get_signup_email().clear()
            self.get_signup_email().send_keys(email)
        elif type == "reset":
            self.get_reset_email().clear()
            self.get_reset_email().send_keys(email)
        else:
            return False

    def enter_password(self, password, type):
        if type == "login":
            self.get_login_password().clear()
            self.get_login_password().send_keys(password)
        elif type == "signup":
            self.get_signup_password().clear()
            self.get_signup_password().send_keys(password)
        else:
            return False

    def click_login(self):
        self.get_login_btn().click()

    def logout(self):
        self.nav_page.navigate_to_me()
        self.nav_page.click_signout()

    def submit_login(self, email="", type="", password=""):
        self.nav_page.click_sign_link()
        self.enter_email(email, type)
        self.enter_password(password, type)
        self.click_login()

    def ensure_logged_in(self):
        print('login ', len(self.nav_page.get_sign_link()))
        if len(self.nav_page.get_sign_link()) > 0:
            self.submit_login(email="test03@historyca.info", type="login", password="1234")

    def ensure_logged_out(self):
        if len(self.nav_page.get_me_icon()) > 0:
            self.logout()

    # Restoration form
    def get_link_to_forgot_password_form(self):
        return self.driver.find_element(*self.lf_locator.RESET_PSW_LINK)

    def get_reset_email(self):
        return self.find_element_by_model(self.rf_locator.EMAIL)

    def get_back_btn(self):
        return self.driver.find_element(*self.rf_locator.BACK_BTN)

    def get_submit_btn(self):
        return self.driver.find_element(*self.rf_locator.SUBMIT)

    def get_email_is_sent_success_msg(self):
        return self.driver.find_element(*self.rf_locator.SUCCESS_MSG)

    def get_passwords_dont_match_error(self):
        return self.driver.find_element(*self.npf_locator.PASSWORD_MATCH_ERR)

    def click_submit_btn(self):
        self.get_submit_btn().click()

    def open_forgot_password_form(self):
        self.nav_page.click_sign_link()
        self.get_link_to_forgot_password_form().click()

    def close_forgot_password_form(self):
        self.get_back_btn().click()

    def submit_forgot_password_form(self, email="", type=""):
        self.open_forgot_password_form()
        self.enter_email(email, type)
        self.click_submit_btn()

    # New password setting form
    def get_new_password_field(self):
        return self.find_element_by_model(self.npf_locator.NEW_PASS)

    def get_repeat_password_field(self):
        return self.find_element_by_model(self.npf_locator.REPEAT_PASS)

    def get_reset_btn(self):
        return self.driver.find_element(*self.npf_locator.SUBMIT_NEW_PASS)

    def get_link_from_the_email(self, username, regex_url):
        self.url = self.email_check.get_url_from_email_imap(username, regex_url)
        return self.url

    def follow_the_link(self, username, regex_url):
        time.sleep(5)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.CONTROL + 't')
        # WebDriverWait(self.driver, 10).until('https' in self.getLinkFromTheEmail(regex_url))
        self.driver.get(self.get_link_from_the_email(username, regex_url))
        # time.sleep(3)
        # self.driver.windows = self.driver.window_handles
        # self.driver.switch_to_window(self.driver.windows[1])

    def fill_new_password(self, new_password):
        self.get_new_password_field().clear()
        self.get_new_password_field().send_keys(new_password)

    def fill_repeat_password(self, repeat_password):
        self.get_repeat_password_field().clear()
        self.get_repeat_password_field().send_keys(repeat_password)

    def click_reset_btn(self):
        self.get_reset_btn().click()

    def submit_reset_form(self, new_password="", repeat_password=""):
        self.fill_new_password(new_password)
        self.fill_repeat_password(repeat_password)
        self.click_reset_btn()

    # SignUp form
    def get_firstname(self):
        return self.find_element_by_model(self.sf_locator.FIRST_NAME)

    def get_lastname(self):
        return self.find_element_by_model(self.sf_locator.LAST_NAME)

    def get_company(self):
        return self.find_element_by_model(self.sf_locator.COMPANY)

    def get_signup_email(self):
        return self.find_element_by_model(self.sf_locator.EMAIL)

    def get_signup_password(self):
        return self.find_element_by_model(self.sf_locator.PASSWORD)

    def get_terms_chbox(self):
        return self.driver.find_element(*self.sf_locator.TERMS_CHBOX)

    def get_signup_submit_btn(self):
        return self.driver.find_element(*self.sf_locator.SUBMIT_BTN)

    def enter_firstname(self, firstname):
        self.get_firstname().clear()
        self.get_firstname().send_keys(firstname)

    def enter_lastname(self, lastname):
        self.get_lastname().clear()
        self.get_lastname().send_keys(lastname)

    def enter_company(self, company):
        self.get_company().clear()
        self.get_company().send_keys(company)

    def click_agree(self):
        self.get_terms_chbox().click()

    def click_submit(self):
        self.get_signup_submit_btn().click()

    def submit_signup_form(self, firstname="", lastname="", company="", email="", type="", password=""):
        self.nav_page.click_sign_link()
        self.enter_firstname(firstname)
        self.enter_lastname(lastname)
        self.enter_company(company)
        self.enter_email(email, type)
        self.enter_password(password, type)
        self.click_agree()
        self.click_submit()

    def validate_btn_state(self):
        if not self.get_terms_chbox().is_selected():
            return self.get_signup_submit_btn().is_enabled()
        else:
            return False

    def get_signup_success_msg(self):
        return self.driver.find_element(*self.sf_locator.SUCCESS_MSG)

    def get_terms_link(self):
        return self.driver.find_element(*self.sf_locator.TERMS_LINK)

    def get_terms_block(self):
        return self.driver.find_element(*self.sf_locator.TERMS_BLOCK)

    def click_terms_link(self):
        self.get_terms_link().click()

    def open_tou_window(self):
        self.nav_page.click_sign_link()
        self.click_terms_link()
        time.sleep(3)
        self.driver.windows = self.driver.window_handles
        self.driver.switch_to_window(self.driver.windows[1])


