from selenium import webdriver
import time

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class NavigationOnPage():

    def __init__(self, driver):
        self.driver = driver

    # Locators
    COOKIE = (By.CSS_SELECTOR, ".cc_btn.cc_btn_accept_all")
    CLOSE_HUBSPOT_BTN = By.XPATH, ".//div[@class='widget']/div//button[@type='button']"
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
    # Navigation element if a supplier
    GROW_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-grow")

    def get_sign_link(self):
        return self.driver.find_element(self.SIGN_IN_BTN)

    def get_pekama_icon(self):
        return self.driver.find_element(self.PEKAMA_TAB)

    def get_about_icon(self):
        return self.driver.find_element(self.ABOUT_TAB)

    def get_blog_icon(self):
        return self.driver.find_element(self.BLOG_TAB)

    def get_experts_icon(self):
        return self.driver.find_element(self.EXPERTS_TAB)

    def get_profile_icon(self):
        return self.driver.find_element(self.PROFILE_TAB)

    def get_me_icon(self):
        return self.driver.find_element(*self.ME_TAB)

    def get_signout_btn(self):
        return self.driver.find_element(*self.SIGN_OUT_BTN)

    def get_grow_icon(self):
        return self.driver.find_element(self.GROW_TAB)

    def get_yourip_icon(self):
        return self.driver.find_element(*self.YOURIP_TAB)

    def get_cookie_consent(self):
        return self.driver.find_element(*self.COOKIE)

    def click_got_it_on_cc(self):
        self.get_cookie_consent().click()

    def click_sign_link(self):
        self.get_sign_link().click()

    def get_hubspot_close_btn(self):
        return self.driver.find_element(*self.CLOSE_HUBSPOT_BTN)

    def click_close_hubspot_btn(self):
        self.get_hubspot_close_btn().click()

    def get_body(self):
        return self.driver.find_element(By.TAG_NAME, 'body')

    def scroll_up(self):
        self.get_body().send_keys(Keys.HOME)

    def navigate_to_pekama(self):
        self.get_pekama_icon().click()

    def navigate_to_about(self):
        self.get_about_icon().click()

    def navigate_to_blog(self):
        self.get_blog_icon().click()

    def navigate_to_experts(self):
        self.get_experts_icon().click()

    def navigate_to_profile(self):
        self.get_profile_icon().click()

    def navigate_to_me(self):
        self.get_me_icon().click()

    def click_signout(self):
        self.get_signout_btn().click()

    def navigate_to_grow(self):
        self.get_grow_icon().click()

    def is_logged_in(self):
        try:
            if (self.get_me_icon()).is_displayed():
                return True
        except NoSuchElementException:
            return False

    def is_cc_displayed(self):
        try:
            if (self.get_cookie_consent().is_displayed()):
                return True
        except Exception:
            return False

    def is_hubspot_displayed(self):
        try:
            if (self.get_hubspot_close_btn().is_displayed()):
                return True
        except Exception:
            return False