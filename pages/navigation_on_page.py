from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class NavigationOnPage():

    def __init__(self, driver):
        self.driver = driver

    # Locators
    COOKIE = (By.CSS_SELECTOR, ".cc_btn")
    # Navigation elements for not logged in user
    PEKAMA_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-logo")
    ABOUT_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-about")
    BLOG_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-blog")
    SIGN_IN_BTN = (By.CSS_SELECTOR, ".button.button_size_s.button_color_blue")
    # Navigation elements for logged in user
    YOURIP_TAB = (By.CSS_SELECTOR, ".icon-light")
    EXPERTS_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-experts")
    PROFILE_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-build")
    ME_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-profile")
    SIGN_OUT_BTN = (By.CSS_SELECTOR, ".my-account-header_sign-out")
    HEADER_BACK_BTN = (By.CSS_SELECTOR, ".sub-header-back")
    #Navigation element if a supplier
    GROW_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-grow")

    def getSignLink(self):
        return self.driver.find_element(self.SIGN_IN_BTN)

    def getPekamaIcon(self):
        return self.driver.find_element(self.PEKAMA_TAB)

    def getAboutIcon(self):
        return self.driver.find_element(self.ABOUT_TAB)

    def getBlogIcon(self):
        return self.driver.find_element(self.BLOG_TAB)

    def getExpertsIcon(self):
        return self.driver.find_element(self.EXPERTS_TAB)

    def getProfileIcon(self):
        return self.driver.find_element(self.PROFILE_TAB)

    def getMeIcon(self):
        return self.driver.find_element(*self.ME_TAB)

    def getSignOutButton(self):
        return self.driver.find_element(*self.SIGN_OUT_BTN)

    def getGrowIcon(self):
        return self.driver.find_element(self.GROW_TAB)

    def getYourIpIcon(self):
        return self.driver.find_element(*self.YOURIP_TAB)

    def getCookieConsent(self):
        return self.driver.find_element(self.COOKIE)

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