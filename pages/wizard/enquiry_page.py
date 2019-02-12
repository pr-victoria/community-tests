import time

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.join.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.support import expected_conditions as EC

from pages.profile.profile_page import ProfilePage
from pages.wizard.locators import WizardLocators
from pages.wizard.wizard_page import WizardPage
from pages.your_ip.yourip_page import YourIPPage


class EnquiryPage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        self.wizard_locator = WizardLocators
        self.join_page = JoinPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.profile_page = ProfilePage(self.driver)
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators

    def get_submit_msg_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.SUBMIT_MSG_ICO))

    def get_message_tab(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.MESSAGE_TAB))

    def get_instruct_tab(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.INSTRUCT_TAB))

    def get_confirm_tab(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.CONFIRM_TAB))

    def get_complete_tab(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.COMPLETE_TAB))

    def get_reject_tab(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.REJECT_TAB))

    def get_withdraw_tab(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.WITHDRAW_TAB))

    def get_quote_tab(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.QUOTE_TAB))

    def get_edit_participants(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.EDIT_PARTICIPANTS))

    def get_cancel_header(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.CANCEL_CROSS_ICN))

    def get_add_experts_header(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.EXPERTS_PLUS_ICN))

    def get_archive_header(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.ARCHIVE_ICN))

    def get_clone_header(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.CLONE_ICN))

    def get_attach_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.ATTACH_BTN))

    def get_status_lb(self):
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.STATUS_LB))

    def get_status_menu_item(self):
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.STATUS_MENU_ITEM))

    def get_message_tab__active(self):
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.ACTIVE_MESSAGE_TAB))

    def get_quote_input(self):
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.QUOTE_FIELD))

    def send_instructions(self):
        self.get_instruct_tab().click()
        self.get_submit_msg_btn().click()
        self.get_message_tab__active()
        time.sleep(3)

    def withdraw(self):
        self.get_withdraw_tab().click()
        self.get_submit_msg_btn().click()
        self.get_message_tab__active()
        time.sleep(2)

    def confirm_instructions(self):
        self.get_status_lb().click()
        self.get_status_menu_item().click()
        time.sleep(4)

    def confirm_instructions_as_an_expert(self):
        self.get_confirm_tab().click()
        self.get_submit_msg_btn().click()
        self.get_message_tab__active()
        time.sleep(1)

    def complete_instructions(self):
        self.get_status_lb().click()
        self.get_status_menu_item().click()
        time.sleep(4)

    def complete_instructions_as_an_expert(self):
        self.get_complete_tab().click()
        self.get_submit_msg_btn().click()
        self.get_message_tab__active()
        time.sleep(1)

    def reply_with_quotation(self, number):
        self.get_quote_tab().click()
        self.get_quote_input().clear()
        self.get_quote_input().send_keys(number)
        self.get_submit_msg_btn().click()
        self.get_message_tab__active()

    def cancel_instructions(self):
        self.get_cancel_header().click()
        self.yourip_page.get_yes_btn().click()
        time.sleep(4)

    def ensure_current_team_is(self, cur_team):
        if self.yourip_page.get_current_team_name().text == cur_team:
            return True
        elif not self.yourip_page.get_current_team_name() == cur_team:
            self.change_the_team(cur_team)
            time.sleep(2)
            self.profile_page.get_team_name()

    def change_the_team(self, team):
        self.nav_page.navigate_to_profile()
        self.profile_page.choose_replying_team(team)

    def submit_enabled(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.SUBMIT_MSG_BTN))

    def get_all_message_avatars(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.wizard_locator.MSG_AVATAR))

    def number_of_elements_to_be(self, selector):
        elements = self.wait.until(EC.visibility_of_all_elements_located(selector))
        if len(elements) > 0:
            return len(elements)
        else:
            return False

    def create_an_enquiry_through_your_ip(self):
        self.yourip_page.click_first_discuss_btn()
        self.wizard_page.click_add_experts_btn()
        self.wizard_page.click_expert_chbx()
        self.wizard_page.click_add_to_enquiry_btn()
        self.wizard_page.click_send_case()
        self.wizard_page.get_conversation()
