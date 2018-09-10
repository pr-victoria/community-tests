import time
import unittest
from pages.join.locators import *
from pages.your_ip.locators import *
from pages.landing.locators import *
from pages.join.emailVerifyImap import EmailChecking
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    """Base class to initialize the base page that will be called from all pages"""

    def __init__(self, driver):
        self.driver = driver
        self.nav_page = NavigationOnPage(self.driver)
        self.email_check = EmailChecking()
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators
        self.yourip_locator = YourIPLocators
        self.search_page = SearchPage(self.driver)
        self.wait = WebDriverWait(driver, 10)

    def find_element_by_model(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)

    def getCookieConsent(self):
        return self.driver.find_element(*self.lf_locator.COOKIE)

    def applyCookie(self):
        time.sleep(2)
