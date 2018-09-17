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

    def getSignLink(self):
        return self.driver.find_element(*self.lf_locator.SIGN_LINK)

    def getCookieConsent(self):
        return self.driver.find_element(*self.lf_locator.COOKIE)

    def hideTheCookie(self):
        self.applyCookie()

    def getHubspot(self):
        return self.driver.find_element(*self.sf_locator.HUBSPOT)

    #Login section
    def getLoginEmail(self):
        return self.find_element_by_model(self.lf_locator.EMAIL)

    def getLoginPassword(self):
        return self.find_element_by_model(self.lf_locator.PASSWORD)

    def getLoginButton(self):
        return self.driver.find_element(*self.lf_locator.SUBMIT)

    #Errors
    def getEmptyFieldErrs(self):
        return self.driver.find_elements(*self.lf_locator.EMPTY_ERR)

    def getInvalidEmailErrs(self):
        return self.driver.find_elements(*self.lf_locator.INVALID_ERR)

    def getExistEmailErr(self):
        return self.driver.find_element(*self.lf_locator.EXIST_EMAIL_ERR)

    def getInvalidSizeErrs(self):
        return self.driver.find_elements(*self.lf_locator.SIZE_ERR)

    def getInvalidPassErr(self):
        return self.driver.find_element(*self.lf_locator.INVALID_PSW_ERR)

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
        # self.scrollUp()
        self.clickSignLink()
        self.enterEmail(email, type)
        self.enterPassword(password, type)
        self.clickLogin()

    # Restoration form
    def getLinkToForgotPasswordForm(self):
        return self.driver.find_element(*self.lf_locator.RESET_PSW_LINK)

    def getResetEmail(self):
        return self.find_element_by_model(self.rf_locator.EMAIL)

    def getBackBtn(self):
        return self.driver.find_element(*self.rf_locator.BACK_BTN)

    def getSubmitBtn(self):
        return self.driver.find_element(*self.rf_locator.SUBMIT)

    def getEmailSentSuccessMsg(self):
        return self.driver.find_element(*self.rf_locator.SUCCESS_MSG)

    def getPasswordsDontMatchErr(self):
        return self.driver.find_element(*self.npf_locator.PASSWORD_MATCH_ERR)

    def clickSubmitBtn(self):
        self.getSubmitBtn().click()

    def openForgotPassForm(self):
        self.clickSignLink()
        self.getLinkToForgotPasswordForm().click()

    def closeForgotPassForm(self):
        self.getBackBtn().click()

    def submitForgotPassForm(self, email="", type=""):
        self.openForgotPassForm()
        self.enterEmail(email,type)
        self.clickSubmitBtn()

    # New password setting form
    def getNewPassField(self):
        return self.find_element_by_model(self.npf_locator.NEW_PASS)

    def getRepeatPassField(self):
        return self.find_element_by_model(self.npf_locator.REPEAT_PASS)

    def getResetBtn(self):
        return self.driver.find_element(*self.npf_locator.SUBMIT_NEW_PASS)

    def getLinkFromTheEmail(self, username, regex_url):
        self.url = self.email_check.getURLfromEmail(username, regex_url)
        return self.url

    def followTheLink(self, username, regex_url):
        time.sleep(3)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.CONTROL + 't')
        # WebDriverWait(self.driver, 10).until('https' in self.getLinkFromTheEmail(regex_url))
        self.driver.get(self.getLinkFromTheEmail(username, regex_url))
        # time.sleep(3)
        # self.driver.windows = self.driver.window_handles
        # self.driver.switch_to_window(self.driver.windows[1])

    def fillNewPassword(self, new_password):
        self.getNewPassField().clear()
        self.getNewPassField().send_keys(new_password)

    def fillRepeatPassword(self, repeat_password):
        self.getRepeatPassField().clear()
        self.getRepeatPassField().send_keys(repeat_password)

    def clickResetBtn(self):
        self.getResetBtn().click()

    def submitResetForm(self, new_password="", repeat_password=""):
        self.fillNewPassword(new_password)
        self.fillRepeatPassword(repeat_password)
        self.clickResetBtn()

    # SignUp form
    def getFirstName(self):
        return self.find_element_by_model(self.sf_locator.FIRST_NAME)

    def getLastName(self):
        return self.find_element_by_model(self.sf_locator.LAST_NAME)

    def getCompany(self):
        return self.find_element_by_model(self.sf_locator.COMPANY)

    def getSignUpEmail(self):
        return self.find_element_by_model(self.sf_locator.EMAIL)

    def getSignUpPassword(self):
        return self.find_element_by_model(self.sf_locator.PASSWORD)

    def getTerms(self):
        return self.driver.find_element(*self.sf_locator.TERMS_CHBOX)

    def getSignUpSubmitButton(self):
        return self.driver.find_element(*self.sf_locator.SUBMIT_BTN)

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

    def getSignUpSuccessMsg(self):
        return self.driver.find_element(*self.sf_locator.SUCCESS_MSG)

    def getTermsLink(self):
        return self.driver.find_element(*self.sf_locator.TERMS_LINK)

    def getTermsBlock(self):
        return self.driver.find_element(*self.sf_locator.TERMS_BLOCK)

    def clickTermsLink(self):
        self.getTermsLink().click()

    def openTOUwindow(self):
        self.clickSignLink()
        self.clickTermsLink()
        time.sleep(3)
        self.driver.windows = self.driver.window_handles
        self.driver.switch_to_window(self.driver.windows[1])

    def is_logged_in(self):
        try:
            if (self.nav_page.getMeIcon()).is_displayed():
                return True
        except NoSuchElementException:
            return False

    def is_cc_displayed(self):
        try:
            if (self.getCookieConsent().is_displayed()):
                return True
        except NoSuchElementException:
            return False