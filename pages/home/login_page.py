from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class LoginPage():

    def __init__(self, driver):
        self.driver = driver

    # Locators
    _youripIcon = ".icon-light"
    _sign_link = ".button.button_size_s.button_color_blue"
    _login_email = '[ng-model="vm.email"]'
    _login_password = '[ng-model="vm.password"]'
    _login_button = '[cmnt-spinner-action="vm.logIn(logInForm)"]'
    _cookie_consent = ".cc_btn"
    _loginCommonErrmsg = (By.CLASS_NAME, 'form-errors__error ng-binding ng-scope')
    _loginFieldsValidation = (By.CLASS_NAME, 'field__error-item')

    def getSignLink(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._sign_link)

    def getLoginEmail(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_email)

    def getLoginPassword(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_password)

    def getLoginButton(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_button)

    def getCookieConsent(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._cookie_consent)

    def applyCookie(self):
        self.getCookieConsent().click()

    def clickSignLink(self):
        self.getSignLink().click()

    def enterEmail(self, email):
        self.getLoginEmail().send_keys(email)

    def enterPassword(self, password):
        self.getLoginPassword().send_keys(password)

    def clickLogin(self):
        self.getLoginButton().click()

    def getYourIpIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._youripIcon)

    def scrollUp(self):
        self.getBody().send_keys(Keys.HOME)

    def validLogin(self, email, password):
        time.sleep(3)
        self.applyCookie()
        # time.sleep(3)
        # self.scrollUp()
        self.clickSignLink()
        self.enterEmail(email)
        self.enterPassword(password)
        self.clickLogin()

    def verifySuccessfulLogin(self):
        if self.getYourIpIcon().is_displayed():
            return True
        else:
            return False

