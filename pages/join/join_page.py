import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from pages.navigation_on_page import NavigationOnPage


class JoinPage():

    def __init__(self, driver):
        self.driver = driver
        self.nav_page = NavigationOnPage(self.driver)

    # Locators
    _sign_link = ".button.button_size_s.button_color_blue"
    _login_email = 'vm.email'
    _login_password = 'vm.password'
    _login_button = '[cmnt-spinner-action="vm.logIn(logInForm)"]'
    _cookie_consent = ".cc_btn"
    _login_fieldsValidation = '.field__error-item'
    _login_invalidPassErrMsg = '.form-errors__error.ng-binding'
    _emptyErrMsg = "//div[@class='field__error-item'][contains(text(),'This field may not be blank.') or contains(text(), 'This field is required.')]"
    _invalidErrMsg = "//div[@class='field__error-item'][contains(text(),'Enter a valid email address.')]"
    _existEmailErrMsg = "//div[@class='field__error-item'][contains(text(),'This email address is already in use.')]"
    _sizeErrMsg = "//div[@class='field__error-item'][contains(text(),'Ensure this field has no more than') or contains(text(),'Ensure this value has at most')]"
    _login_rememberMe = '[ng-model="vm.rememberMe"]'
    _login_resetPasswordLink = '.form-actions__link'

    #Restoration form
    _reset_email = 'vm.resetEmail'
    _reset_back = '[ng-click="vm.showLoginForm()"]'
    _reset_button = '[cmnt-spinner-action="vm.resetPassword(resetPasswordForm)"]'
    _reset_message = "//div[@class='ng-scope'][contains(text(),'The password restoration instructions has been sent')]"

    #SignUp form locators
    _signUp_firstName = 'vm.firstName'
    _signUp_lastName = 'vm.lastName'
    _signUp_company = 'vm.company'
    _signUp_email = 'vm.newEmail'
    _signUp_password = 'vm.newPassword'
    _signUp_agreeTerms = '.login-checkbox .checkbox__icon'
    _signUp_termsLink = 'Terms of'
    _signUp_termsURL = 'https://communitystaging.pekama.com/about/terms/'
    _signUp_button = '[cmnt-spinner-action="vm.signUp(signUpForm)"]'
    _signUp_success_msg = '.login__result.ng-scope'


    def getSignLink(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._sign_link)

    def getCookieConsent(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._cookie_consent)

    def getBody(self):
        return self.driver.find_element(By.TAG_NAME, 'body')

    def scrollUp(self):
        self.getBody().send_keys(Keys.HOME)

    def find_element_by_model(self, selector):
        element = self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)
        return element

    #Login section
    def getLoginEmail(self):
        return self.find_element_by_model(self._login_email)

    def getLoginPassword(self):
        return self.find_element_by_model(self._login_password)

    def getLoginButton(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_button)

    #Errors
    def getEmptyFieldErrs(self):
        return self.driver.find_elements(By.XPATH, self._emptyErrMsg)

    def getInvalidEmailErrs(self):
        return self.driver.find_elements(By.XPATH, self._invalidErrMsg)

    def getExistEmailErr(self):
        return self.driver.find_element(By.XPATH, self._existEmailErrMsg)

    def getInvalidSizeErrs(self):
        return self.driver.find_elements(By.XPATH, self._sizeErrMsg)

    def getInvalidPassErr(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_invalidPassErrMsg)

    def getErrorMsg(self, error):
        if error == "empty":
            return self.getEmptyFieldErrs()
        if error == "invalidEmail":
            return self.getInvalidEmailErrs()
        if error == "invalidPas":
            return self.getInvalidPassErr()
        if error == "existEmail":
            return self.getExistEmailErr()
        if error == "size":
            return self.getInvalidSizeErrs()
        else:
            return False

    def applyCookie(self):
        time.sleep(2)
        self.getCookieConsent().click()

    def clickSignLink(self):
        self.getSignLink().click()

    def enterEmail(self, email, type):
        if type == "login":
            self.getLoginEmail().clear()
            self.getLoginEmail().send_keys(email)
        elif type == "signup":
            self.getSignUpEmail().clear()
            self.getSignUpEmail().send_keys(email)
        elif type == "reset":
            self.getResetEmail().clear()
            self.getResetEmail().send_keys(email)
        else:
            return False

    def enterPassword(self, password, type):
        if type == "login":
            self.getLoginPassword().clear()
            self.getLoginPassword().send_keys(password)
        elif type == "signup":
            self.getSignUpPassword().clear()
            self.getSignUpPassword().send_keys(password)
        else:
            return False


    def clickLogin(self):
        self.getLoginButton().click()

    def logout(self):
        self.nav_page.navigateToMe()
        self.nav_page.clickSignOut()

    def submitLogin(self,  email="", type="", password=""):
        time.sleep(1)
        # self.applyCookie()
        # time.sleep(3)
        # self.scrollUp()
        self.clickSignLink()
        self.enterEmail(email, type)
        self.enterPassword(password, type)
        self.clickLogin()

    #Restoration form
    def getResetLink(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._login_resetPasswordLink)

    def getResetEmail(self):
        return self.find_element_by_model(self._reset_email)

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
        self.getResetLink().click()

    def closeResetForm(self):
        self.getResetBack().click()

    def submitResetForm(self, email = "", type = ""):
        self.openResetForm()
        self.enterEmail(email,type)
        self.clickReset()

    # SignUp form
    def getFirstName(self):
        return self.find_element_by_model(self._signUp_firstName)

    def getLastName(self):
        return self.find_element_by_model(self._signUp_lastName)

    def getCompany(self):
        return self.find_element_by_model(self._signUp_company)

    def getSignUpEmail(self):
        return self.find_element_by_model(self._signUp_email)

    def getSignUpPassword(self):
        return self.find_element_by_model(self._signUp_password)

    def getTerms(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._signUp_agreeTerms)

    def getSignUpSubmitButton(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._signUp_button)

    def enterFirstName(self, firstName):
        self.getFirstName().clear()
        self.getFirstName().send_keys(firstName)

    def enterLastName(self, lastName):
        self.getLastName().clear()
        self.getLastName().send_keys(lastName)

    def enterCompany(self, company):
        self.getCompany().clear()
        self.getCompany().send_keys(company)

    def clickAgree(self):
        self.getTerms().click()

    def clickSubmit(self):
        self.getSignUpSubmitButton().click()

    def submitSignUpForm(self, firstName="", lastName="", company="", email="", type="", password=""):
        self.clickSignLink()
        self.enterFirstName(firstName)
        self.enterLastName(lastName)
        self.enterCompany(company)
        self.enterEmail(email, type)
        self.enterPassword(password, type)
        self.clickAgree()
        self.clickSubmit()

    def validateButtonState(self):
        if self.getTerms().is_selected() == False:
            return self.getSignUpSubmitButton().is_enabled()
        else: return False

    def getSignUpConfirmMsg(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._signUp_success_msg)

    def getTermsLink(self):
        return self.driver.find_element(By.PARTIAL_LINK_TEXT, self._signUp_termsLink)

    def clickTermsLink(self):
        self.clickSignLink()
        self.first_tab = self.driver.window_handles[0]
        self.getTermsLink().click()
        self.sec_tab = self.driver.window_handles[1]
        self.driver.switch_to_window(self.sec_tab)