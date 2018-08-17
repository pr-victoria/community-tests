import poplib
import time
import selenium.webdriver.support.ui as ui

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from pages.navigation_on_page import NavigationOnPage
from tests.join.locators import *


class JoinPage():

    def __init__(self, driver):
        self.driver = driver
        self.nav_page = NavigationOnPage(self.driver)
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators

    def find_element_by_model(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)

    def getSignLink(self):
        return self.driver.find_element(*self.lf_locator.SIGN_LINK)

    def getCookieConsent(self):
        return self.driver.find_element(*self.lf_locator.COOKIE)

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
        return self.driver.find_element(*self.lf_locator.RESET_PSW_LINK)

    def getResetEmail(self):
        return self.find_element_by_model(self.rf_locator.EMAIL)

    def getResetBack(self):
        return self.driver.find_element(*self.rf_locator.BACK_BTN)

    def getResetSubmit(self):
        return self.driver.find_element(*self.rf_locator.SUBMIT)

    def getResetMessage(self):
        return self.driver.find_element(*self.rf_locator.SUCCESS_MSG)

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

    def getSignUpConfirmMsg(self):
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
