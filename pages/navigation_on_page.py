import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class NavigationOnPage():
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    # Locators
    COOKIE = (By.CSS_SELECTOR, ".cc_btn.cc_btn_accept_all")
    CLOSE_HUBSPOT_BTN = By.CSS_SELECTOR, ".private-button--non-responsive"
    # Navigation elements for not logged in user
    PEKAMA_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-logo")
    TODO_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-tasks")
    ABOUT_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-about")
    BLOG_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-blog")
    SIGNIN_BTN = (By.CSS_SELECTOR, ".header-nav__item [href]")
    # Navigation elements for logged in user
    YOURIP_TAB = (By.CSS_SELECTOR, ".icon-light")
    EXPERTS_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-experts")
    PROFILE_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-build")
    ME_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-profile")
    SIGN_OUT_BTN = (By.CSS_SELECTOR, ".my-account-header_sign-out")
    HEADER_BACK_BTN = (By.CSS_SELECTOR, ".sub-header-back")
    # Navigation element if a supplier
    GROW_TAB = (By.CSS_SELECTOR, ".header-nav__item-icon.icon-grow")

    def get_signin_btn(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.SIGNIN_BTN))
        except TimeoutException:
            return []

    def get_pekama_icon(self):
        return self.driver.find_element(self.PEKAMA_TAB)

    def get_todo_icon(self):
        return self.wait.until(EC.element_to_be_clickable(self.TODO_TAB))

    def get_about_icon(self):
        return self.driver.find_element(self.ABOUT_TAB)

    def get_blog_icon(self):
        return self.driver.find_element(self.BLOG_TAB)

    def get_experts_icon(self):
        return self.wait.until(EC.element_to_be_clickable(self.EXPERTS_TAB))

    def get_profile_icon(self):
        return self.wait.until(EC.element_to_be_clickable(self.PROFILE_TAB))

    def get_me_icon(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.ME_TAB))
        except TimeoutException:
            return []

    def get_me_icon_clickable(self):
        return self.wait.until(EC.element_to_be_clickable(self.ME_TAB))

    def get_signout_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.SIGN_OUT_BTN))

    def get_grow_icon(self):
        return self.driver.find_element(self.GROW_TAB)

    def get_yourip_icon(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.YOURIP_TAB))

    def get_cookie_consent(self):
        time.sleep(1)
        return self.driver.find_elements(*self.COOKIE)

    def get_header_back_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.HEADER_BACK_BTN))

    def click_header_back_btn(self):
        self.get_header_back_btn().click()

    def click_got_it_on_cc(self):
        self.get_cookie_consent()[0].click()

    def hide_the_cookie(self):
        if len(self.get_cookie_consent()) > 0:
            self.click_got_it_on_cc()

    def click_signin_btn(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        self.get_signin_btn()[0].click()

    def get_hubspot_close_btn(self):
        return self.driver.find_elements(*self.CLOSE_HUBSPOT_BTN)

    def click_close_hubspot_btn(self):
        self.get_hubspot_close_btn()[0].click()

    def get_body(self):
        return self.driver.find_element(By.TAG_NAME, 'body')

    def scroll_up(self):
        self.get_body().send_keys(Keys.HOME)

    def navigate_to_pekama(self):
        self.get_pekama_icon().click()

    def navigate_to_about(self):
        self.get_about_icon().click()

    def navigate_to_todo(self):
        self.get_todo_icon().click()

    def navigate_to_blog(self):
        self.get_blog_icon().click()

    def navigate_to_experts(self):
        self.get_experts_icon().click()

    def navigate_to_profile(self):
        self.get_profile_icon().click()

    def navigate_to_me(self):
        self.get_me_icon_clickable().click()

    def navigate_to_your_ip(self):
        self.get_yourip_icon()[0].click()

    def click_signout(self):
        self.get_signout_btn().click()

    def navigate_to_grow(self):
        self.get_grow_icon().click()

    def hide_hubspot(self):
        if len(self.get_hubspot_close_btn()) > 0:
            self.click_close_hubspot_btn()

    def windows_handler(self):
        mainHandle = self.driver.window_handles[0]
        for handle in self.driver.window_handles:
            if (handle != mainHandle):
                self.driver.switch_to.window(handle)
                self.driver.close()
        self.driver.switch_to.window(mainHandle)