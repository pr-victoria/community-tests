from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class NavigationOnPage():

    def __init__(self, driver):
        self.driver = driver

    # Locators
    _cookie_consent = ".cc_btn"
    # Navigation elements for not logged in user
    _pekamaIcon = ".header-nav__item-icon.icon-logo"
    _aboutIcon = ".header-nav__item-icon.icon-about"
    _blogIcon = ".header-nav__item-icon.icon-blog"
    _sign_link = ".button.button_size_s.button_color_blue"
    # Navigation elements for logged in user
    _youripIcon = ".icon-light"
    _expertsIcon = ".header-nav__item-icon.icon-experts"
    _profileIcon = ".header-nav__item-icon.icon-build"
    _meIcon = ".header-nav__item-icon.icon-profile"
    _signOutButton = ".my-account-header_sign-out"
    #Navigation element if a supplier
    _growIcon = ".header-nav__item-icon.icon-grow"

    def getSignLink(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._sign_link)

    def getPekamaIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._pekamaIcon)

    def getAboutIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._aboutIcon)

    def getBlogIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._blogIcon)

    def getExpertsIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._expertsIcon)

    def getProfileIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._profileIcon)

    def getMeIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._meIcon)

    def getSignOutButton(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._signOutButton)

    def getGrowIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._growIcon)

    def getYourIpIcon(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._youripIcon)

    def getCookieConsent(self):
        return self.driver.find_element(By.CSS_SELECTOR, self._cookie_consent)

    def applyCookie(self):
        self.getCookieConsent().click()

    def clickSignLink(self):
        self.getSignLink().click()

    def getBody(self):
        return self.driver.find_element(By.TAG_NAME, 'body')

    def scrollUp(self):
        self.getBody().send_keys(Keys.HOME)

    def navigateToPekama(self):
        self.getPekamaIcon().click()

    def navigateToAbout(self):
        self.getAboutIcon().click()

    def navigateToBlog(self):
        self.getBlogIcon().click()

    def navigateToExperts(self):
        self.getExpertsIcon().click()

    def navigateToProfile(self):
        self.getProfileIcon().click()

    def navigateToMe(self):
        self.getMeIcon().click()

    def clickSignOut(self):
        self.getSignOutButton().click()

    def navigateToGrow(self):
        self.getGrowIcon().click()