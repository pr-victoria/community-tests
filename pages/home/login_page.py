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
    _login_fieldsValidation = '.field__error-item'
    _login_invalidPassErrMsg = '.form-errors__error.ng-binding'
    _login_emptyErrMsg = "//div[@class='field__error-item'][contains(text(),'This field may not be blank.')]"
    _login_invalidErrMsg = "//div[@class='field__error-item'][contains(text(),'Enter a valid email address.')]"
    _login_existEmailErrMsg = "//div[@class='field__error-item'][contains(text(),'This email address is already in use.')]"
    _login_sizeErrMsg = "//div[@class='field__error-item'][contains(text(),'Ensure this field has no more than 100 characters.')]"
    _login_rememberMe = '[ng-model="vm.rememberMe"]'
    _login_resetPasswordLink = '.form-actions__link'
    #Restoration form
    _reset_email = '[ng-model="vm.resetEmail"]'
    _reset_back = '[ng-click="vm.showLoginForm()"]'
    _reset_button = '[cmnt-spinner-action="vm.resetPassword(resetPasswordForm)"]'
    _reset_message = "//div[@class='ng-scope'][contains(text(),'The password restoration instructions has been sent to your email address, please check your inbox.')]"

    #SignUp form locators
    _signUp_firstName = '[ng-model="vm.firstName"]'
    _signUp_lastName = '[ng-model="vm.lastName"]'
    _signUp_company = '[ng-model="vm.company"]'
    _signUp_email = '[ng-model="vm.newEmail"]'
    _signUp_password = '[ng-model="vm.newPassword"]'
    _signUp_agreeTerms = '[ng-model="vm.agreeToYou"]'
    _signUp_termsLink = 'Terms of'
    _signUp_button = '[cmnt-spinner-action="vm.signUp(signUpForm)"]'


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
        return self.driver.find_elements(By.XPATH, self._login_emptyErrMsg)

    def getInvalidEmailErrs(self):
        return self.driver.find_elements(By.XPATH, self._login_invalidErrMsg)

    def getExistEmailErrs(self):
        return self.driver.find_elements(By.XPATH, self._login_existEmailErrMsg)

    def getInvalidSizeErrs(self):
        return self.driver.find_elements(By.XPATH, self._login_sizeErrMsg)

    def getInvalidPassErrs(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_invalidPassErrMsg)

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

    def enterEmail(self, email, type):
        if type == "login":
            self.getLoginEmail().send_keys(email)
        elif type == "signup":
            pass
        elif type == "reset":
            self.getResetEmail().send_keys(email)
        else:
            return False

    def enterPassword(self, password):
        self.getLoginPassword().send_keys(password)

    def clickLogin(self):
        self.getLoginButton().click()

    def logout(self):
        self.np.navigateToMe()
        self.np.clickSignOut()

    def submitLogin(self,  email = "", type = "", password = ""):
        time.sleep(3)
        # self.applyCookie()
        # time.sleep(3)
        # self.scrollUp()
        self.clickSignLink()
        self.getLoginEmail().clear()
        self.enterEmail(email, type)
        self.getLoginPassword().clear()
        self.enterPassword(password)
        self.clickLogin()

    def validateLogin(self, error = "", Qty = 0):
        if error == "":
            assert self.getYourIpIcon().is_displayed(), "The element is not found"
            return True
        elif error != "":
            result = self.getErrorMsg(error)
            if error == "invalidPas":
                return True
            else:
                assert len(result) == Qty
                return True
        else:
            return False

    #Restoration form
    def getResetPassword(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_resetPasswordLink)

    def getResetEmail(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._reset_email)

    def getResetBack(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._reset_back)

    def getResetSubmit(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._reset_button)

    def getResetMessage(self):
        return self.driver.find_element(By.XPATH, self._reset_message)

    def clickReset(self):
        self.getResetSubmit().click()

    def openResetForm(self):
        self.clickSignLink()
        self.getResetPassword().click()
        self.getResetEmail().is_displayed()

    def closeResetForm(self):
        self.getResetBack().click()

    def submitResetForm(self, email = "", type = ""):
        self.openResetForm()
        self.getResetEmail().clear()
        self.enterEmail(email,type)
        self.clickReset()

    def validateResetForm(self, error = ""):
        if error == "":
            assert self.getResetMessage().is_displayed(), "The element is not found"
            return True
        elif error != "":
            assert self.getErrorMsg(error).is_displayed(), "The element is not found"
            return True
        else:
            return False



    #TODO validate registration