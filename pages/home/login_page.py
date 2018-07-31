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
    _loginFieldsValidation = '.field__error-item'
    _loginInvalidPassErrMsg = '.form-errors__error.ng-binding'
    _loginEmptyErrMsg = "//div[@class='field__error-item'][contains(text(),'This field may not be blank.')]"
    _loginInvalidErrMsg = "//div[@class='field__error-item'][contains(text(),'Enter a valid email address.')]"
    _loginExistEmailErrMsg = "//div[@class='field__error-item'][contains(text(),'This email address is already in use.')]"
    _loginSizeErrMsg = "//div[@class='field__error-item'][contains(text(),'Ensure this field has no more than 100 characters.')]"


    def getSignLink(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._sign_link)

    def getCookieConsent(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._cookie_consent)

    def getBody(self):
        return self.driver.find_element(By.TAG_NAME, 'body')

    def getYourIpIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._youripIcon)

    def scrollUp(self):
        self.getBody().send_keys(Keys.HOME)

    #Login section
    def getLoginEmail(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_email)

    def getLoginPassword(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_password)

    def getLoginButton(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_button)

    #Errors
    def getEmptyFieldErrs(self):
        return self.driver.find_elements(By.XPATH, self._loginEmptyErrMsg)

    def getInvalidEmailErrs(self):
        return self.driver.find_elements(By.XPATH, self._loginInvalidErrMsg)

    def getExistEmailErrs(self):
        return self.driver.find_elements(By.XPATH, self._loginExistEmailErrMsg)

    def getInvalidSizeErrs(self):
        return self.driver.find_elements(By.XPATH, self._loginSizeErrMsg)

    def getInvalidPassErrs(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._loginInvalidPassErrMsg)

    def getErrorMsg(self, error):
        if error == "empty":
            return self.getEmptyFieldErrs()
        if error == "invalidEmail":
            return self.getInvalidEmailErrs()
        if error == "invalidPas":
            return self.getInvalidPassErrs()
        if error == "existEmail":
            return self.getExistEmailErrs()
        if error == "size":
            return self.getInvalidSizeErrs()
        else:
            return False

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

    def submitLogin(self,  email="", password=""):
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

    def validateLogin(self, error="", Qty=0):
        if error == "":
            self.getYourIpIcon().is_displayed()
            return True
        elif error != "":
            result = self.getErrorMsg(error)
            if error != "invalidPas":
                assert len(result) == Qty
                return True
            else:
                return True
        else:
            return False

    #TODO validate registration