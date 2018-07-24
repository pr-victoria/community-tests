from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.home.navigation_on_page import NavigationOnPage


class LoginPage():

    def __init__(self, driver):
        self.driver = driver
        self.np = NavigationOnPage(self.driver)

    # Locators
    _youripIcon = ".icon-light"
    _sign_link = ".button.button_size_s.button_color_blue"
    _login_email = '[ng-model="vm.email"]'
    _login_password = '[ng-model="vm.password"]'
    _login_button = '[cmnt-spinner-action="vm.logIn(logInForm)"]'
    _cookie_consent = ".cc_btn"
    _loginIncorrectValueErrorMsg = 'form-errors__error ng-binding ng-scope'
    _loginFieldsValidation = '.field__error-item'
    _loginUnderFieldValidation = "//div[@class='field__error-item'][contains(text(),'This field may not be blank.')]"

    def getSignLink(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._sign_link)

    def getLoginEmail(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_email)

    def getLoginPassword(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_password)

    def getLoginButton(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_button)

    def getCommonValidation(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._loginIncorrectValueErrorMsg)

    def getFieldValidation(self):
        return self.driver.find_elements(By.CSS_SELECTOR, self._loginFieldsValidation)

    def getCookieConsent(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._cookie_consent)

    def getBody(self):
        return self.driver.find_element(By.TAG_NAME, 'body')

    def getErrorMsgText(self):
        return self.getFieldValidation().text

    def getErrorMsg(self):
        return self.driver.find_elements(By.XPATH, self._loginUnderFieldValidation)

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

    def logout(self):
        self.np.navigateToMe()
        self.np.clickSignOut()

    def getYourIpIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._youripIcon)

    def scrollUp(self):
        self.getBody().send_keys(Keys.HOME)

    def validateLogin(self, email="", password=""):
        time.sleep(3)
        # self.applyCookie()
        # time.sleep(3)
        # self.scrollUp()
        self.clickSignLink()
        self.getLoginEmail().clear()
        self.enterEmail(email)
        self.getLoginPassword().clear()
        self.enterPassword(password)
        self.clickLogin()

    def verifySuccessfulLogin(self):
        if self.getYourIpIcon().is_displayed():
            return True
        else:
            return False

    def verifyCommonValidation(self):
        if self.getCommonValidation().is_displayed():
            return True
        else:
            return False
    #TODO
        #  def verifyFieldErrorMessage(self):