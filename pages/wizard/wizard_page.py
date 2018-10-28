import time

from pages.join.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.wizard.locators import WizardLocators
from pages.your_ip.yourip_page import YourIPPage


class WizardPage():

    def __init__(self, driver):
        self.driver = driver
        self.nav_page = NavigationOnPage(self.driver)
        self.your_ip = YourIPPage(self.driver)
        self.wizard_locator = WizardLocators
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators
        self.wait = WebDriverWait(driver, 15)

    def get_empty_famname_error(self):
        return self.driver.find_elements(*self.wizard_locator.EMPTY_FAMILY_NAME_ERR)

    def get_empty_task_title_error(self):
        return self.driver.find_elements(*self.wizard_locator.EMPTY_TASK_TITLE_ERR)

    def get_iptype_select(self):
        return self.driver.find_element(*self.wizard_locator.IPTYPE_SELECT)

    def click_iptype_select(self):
        self.get_iptype_select().click()

    def get_ip_item(self):
        return self.driver.find_element(*self.wizard_locator.IPTYPE_ITEM)

    def select_ip_type(self, iptype):
        self.click_iptype_select()
        self.get_iptype_select().send_keys(iptype)
        self.get_ip_item().click()

    def get_family_name(self):
        return self.your_ip.find_element_by_model(self.wizard_locator.IP_FAMILY_NAME_INPUT)

    def enter_family_name(self, family_name=''):
        self.get_family_name().click()
        self.get_family_name().send_keys(family_name)

    def get_add_jurisdiction(self):
        return self.driver.find_element(*self.wizard_locator.ADD_JURISDICTION_BTN)

    def get_search_jurisdiction(self):
        return self.driver.find_element(*self.wizard_locator.SEARCH_JURISD_INPUT)

    def get_jurisdiction_item(self):
        return self.driver.find_element(*self.wizard_locator.JURISDICTION_ITEM)

    def get_close_icon(self):
        return self.driver.find_element(*self.wizard_locator.CLOSE_JURISD_MODAL)

    def click_close_btn(self):
        self.get_close_icon().click()

    def select_jurisdiction(self, *args):
        self.get_add_jurisdiction().click()
        self.get_search_jurisdiction().click()
        print(len(args))
        for arg in args:
            print(arg)
            self.get_search_jurisdiction().send_keys(arg)
            self.get_jurisdiction_item().click()
        self.click_close_btn()

    def get_task_title(self):
        return self.driver.find_element(*self.wizard_locator.TASK_TITLE)

    def select_task_title(self, task_title):
        self.get_task_title().click()
        self.get_task_title().send_keys(task_title)

    def get_skip_task(self):
        return self.driver.find_element(*self.wizard_locator.SKIP_TASK)

    def click_skip_task(self):
        self.get_skip_task().click()

    def get_skip_quote(self):
        return self.driver.find_element(*self.wizard_locator.SKIP_QUOTES)

    def click_skip_quote(self):
        self.get_skip_quote().click()

    def get_add_experts_btn(self):
        return self.driver.find_element(*self.wizard_locator.ADD_EXPERTS_BTN)

    def click_add_experts_btn(self):
        self.get_add_experts_btn().click()

    # Experts page
    def get_your_associates_part(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.YOUR_ASSOCIATES_PART))

    def get_expanded_associates(self):
        return self.driver.find_elements(*self.wizard_locator.EXPANDED_ASSOCIATES)

    def ensure_associates_expanded(self):
        if not len(self.get_expanded_associates()) > 0:
            self.get_your_associates_part().click()

    def get_add_associate(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.ADD_FOREIGN_ASSOCIATE))

    def click_add_associate(self):
        self.get_add_associate().click()

    def get_practice_name(self):
        return self.driver.find_element(*self.wizard_locator.PRACTICE_NAME)

    def enter_practice_name(self, name=''):
        self.get_practice_name().clear()
        self.get_practice_name().send_keys(name)

    def get_associate_email(self):
        return self.driver.find_element(*self.wizard_locator.EMAIL)

    def enter_associate_email(self, email=''):
        self.get_associate_email().clear()
        self.get_associate_email().send_keys(email)

    def get_associate_first_name(self):
        return self.driver.find_element(*self.wizard_locator.FIRST_NAME)

    def enter_associate_first_name(self, firstname=''):
        self.get_associate_first_name().clear()
        self.get_associate_first_name().send_keys(firstname)

    def get_associate_last_name(self):
        return self.driver.find_element(*self.wizard_locator.LAST_NAME)

    def enter_associate_last_name(self, lastname=''):
        self.get_associate_last_name().clear()
        self.get_associate_last_name().send_keys(lastname)

    def get_associate_practices_in_select(self):
        return self.driver.find_element(*self.wizard_locator.PRACTICES_IN_SELECT)

    def get_practice_country(self):
        return self.driver.find_element(*self.wizard_locator.PRACTICES_IN_ITEM)

    def select_practice_place(self, *args):
        self.get_associate_practices_in_select().click()
        print(len(args))
        for arg in args:
            print(arg)
            self.get_associate_practices_in_select().send_keys(arg)
            self.get_practice_country().click()

    def get_associate_logo(self):
        return self.driver.find_element(*self.wizard_locator.LOGO)

    def get_add_jurisd_btn(self):
        return self.driver.find_element(*self.wizard_locator.ADD_JURISDICTION_BTN)

    def click_add_juris_btn(self):
        self.get_add_jurisd_btn().click()

    def get_trash_icon(self):
        return self.driver.find_element(*self.wizard_locator.TRASH_ICON)

    def click_trash_icon(self):
        self.get_trash_icon().click()

    def get_cancel_btn(self):
        return self.driver.find_element(*self.wizard_locator.CANCEL_BTN)

    def click_cancel_btn(self):
        self.get_cancel_btn().click()

    def get_add_btn(self):
        return self.driver.find_elements(*self.wizard_locator.ADD_BTN)

    def click_add_btn(self):
        self.get_add_btn()[0].click()

    def get_associate_chbx(self):
        return self.driver.find_element(*self.wizard_locator.ASSOCIATE_CHBX)

    def click_associate_chbx(self):
        self.get_associate_chbx().click()

    def get_expert_chbx(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.EXPERTS_CHBX))

    def click_expert_chbx(self):
        self.get_expert_chbx().click()

    def get_add_to_enquiry_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.ADD_TO_ENQUIRY_BTN))

    def click_add_to_enquiry_btn(self):
        self.get_add_to_enquiry_btn().click()

    def get_send_case(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.SEND_CASE))

    def click_send_case(self):
        self.get_send_case().click()

    def get_intro_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.INTRO_MESSAGE))

    def is_intro_displayed(self):
        if 'I have some work in your jurisdiction.' in self.get_intro_message().text:
            return True

    def add_new_associate(self, practice, email, first, last):
        self.click_add_associate()
        self.enter_practice_name(practice)
        self.enter_associate_email(email)
        self.enter_associate_first_name(first)
        self.enter_associate_last_name(last)
        self.click_add_btn()
