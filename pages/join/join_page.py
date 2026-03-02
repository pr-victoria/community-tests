import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from pages.basepage import BasePage
from pages.join.locators import *
from pages.navigation_on_page import NavigationOnPage
from utilities.verify_email_imap import EmailChecking


class JoinPage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.email_check = EmailChecking()
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators

    # Login section
    def get_login_email(self):
        return self.wait_for_element_visibility_by_model(self.lf_locator.EMAIL)

    def get_login_password(self):
        return self.find_element_by_model(self.lf_locator.PASSWORD)

    def get_login_btn(self):
        return self.driver.find_element(*self.lf_locator.SUBMIT)

    def enter_login_email(self, email):
        self.get_login_email().clear()
        self.get_login_email().send_keys(email)

    def enter_signup_email(self, email):
        self.get_signup_email().clear()
        self.get_signup_email().send_keys(email)

    def enter_reset_email(self, email):
        self.get_reset_email().clear()
        self.get_reset_email().send_keys(email)

    def enter_login_password(self, password):
        self.get_login_password().clear()
        self.get_login_password().send_keys(password)

    def enter_signup_password(self, password):
        self.get_signup_password().clear()
        self.get_signup_password().send_keys(password)

    def click_login(self):
        self.get_login_btn().click()

    def logout(self):
        self.nav_page.navigate_to_me()
        self.nav_page.click_signout()

    def submit_login_form(self, email="", password=""):
        self.nav_page.click_signin_btn()
        self.enter_login_email(email)
        self.enter_login_password(password)
        self.click_login()

    def ensure_logged_in(self):
        print('login ', len(self.nav_page.get_signin_btn()))
        if len(self.nav_page.get_signin_btn()) > 0:
            self.submit_login_form(email="test03@historyca.info", password="1234")

    def ensure_logged_out(self):
        if len(self.nav_page.get_me_icon()) == 1:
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
        return self.wait.until(EC.visibility_of_all_elements_located(self.rf_locator.SUCCESS_MSG))

    def get_passwords_dont_match_error(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.npf_locator.PASSWORD_MATCH_ERR))
        except TimeoutException:
            return []

    def click_submit_btn(self):
        self.get_submit_btn().click()

    def open_forgot_password_form(self):
        self.nav_page.click_signin_btn()
        self.get_link_to_forgot_password_form().click()

    def close_forgot_password_form(self):
        self.get_back_btn().click()

    def submit_forgot_password_form(self, email=""):
        self.open_forgot_password_form()
        self.enter_reset_email(email)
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
        time.sleep(3)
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

    def submit_signup_form(self, firstname="", lastname="", company="", email="", password=""):
        self.nav_page.click_signin_btn()
        self.enter_firstname(firstname)
        self.enter_lastname(lastname)
        self.enter_company(company)
        self.enter_signup_email(email)
        self.enter_signup_password(password)
        self.click_agree()
        self.click_submit()

    def is_join_btn_disabled(self):
        if not self.get_signup_submit_btn().is_enabled():
            return True
        else:
            return False

    def get_signup_success_msg(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.sf_locator.SUCCESS_MSG))

    def get_terms_link(self):
        return self.driver.find_element(*self.sf_locator.TERMS_LINK)

    def get_terms_block(self):
        return self.driver.find_element(*self.sf_locator.TERMS_BLOCK)

    def click_terms_link(self):
        self.get_terms_link().click()

    def open_tou_window(self):
        self.nav_page.click_signin_btn()
        self.click_terms_link()
        time.sleep(3)
        self.driver.windows = self.driver.window_handles
        self.driver.switch_to_window(self.driver.windows[1])
