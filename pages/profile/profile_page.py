import time

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.join.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.profile.locators import ProfileLocators
from pages.wizard.locators import WizardLocators
from pages.wizard.wizard_page import WizardPage
from pages.your_ip.yourip_page import YourIPPage


class ProfilePage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        self.wizard_locator = WizardLocators
        self.join_page = JoinPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators
        self.profile_locator = ProfileLocators
        self.wait = WebDriverWait(driver, 10)

    def get_team_select(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.TEAM_SELECT))

    def click_team_select(self):
        self.get_team_select().click()

    def get_team_from_list_by_name(self, team):
        return self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//div[contains(@class, 'option') and contains(.,'%s')]" % team)))

    def click_the_team(self, team):
        self.get_team_from_list_by_name(team).click()

    def choose_replying_team(self, team):
        self.click_team_select()
        self.click_the_team(team)
        time.sleep(1)

    def ensure_opened_test_team(self):
        if self.get_team_name().text != "Tasks test team":
            self.choose_replying_team("Tasks test team")

    def get_team_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.TEAM_NAME))

    def get_website_placeholder(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.WEBSITE_PLC))

    def get_website_input(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.WEBSITE_INPUT))
        except TimeoutException:
            return []

    def click_website(self):
        if len(self.get_website_input()) == 0:
            self.get_website_placeholder().click()
        else:
            self.get_website_input()[0].click()

    def enter_website(self, website=''):
        self.get_website_input()[0].send_keys(Keys.CONTROL + 'a')
        self.get_website_input()[0].send_keys(Keys.BACKSPACE)
        self.get_website_input()[0].send_keys(website)

    def get_org_save_btn(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.ORG_FORM_SAVE_BTN))
        except TimeoutException:
            return []

    def get_expertise_save_btn(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.COMPETENCE_FORM_SAVE_BTN))
        except TimeoutException:
            return []

    def click_org_submit_btn(self):
        self.get_org_save_btn()[0].click()
        self.wait_for_btn_spinner()

    def click_expertise_submit_btn(self):
        self.get_expertise_save_btn()[0].click()
        self.wait_for_btn_spinner()

    def enter_website_maxlength(self, size):
        self.enter_website('http://' + self.get_random_name(size) + '.uk')

    def get_description_placeholder(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.DESCRIPTION_PLC))

    def get_description_input(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.DESCRIPTION_INPUT))
        except TimeoutException:
            return []

    def click_description(self):
        if len(self.get_description_input()) == 0:
            self.get_description_placeholder().click()
        else:
            self.get_description_input()[0].click()

    def enter_description(self, description=''):
        self.get_description_input()[0].clear()
        self.get_description_input()[0].send_keys(description)

    def get_details_placeholder(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.DETAILS_LINK))

    def get_details_input(self):
        try:
            return self.wait_two_sec.until(EC.visibility_of_all_elements_located(self.profile_locator.DETAILS_INPUT))
        except TimeoutException:
            return []

    def click_details(self):
        if len(self.get_details_input()) == 0:
            self.get_details_placeholder().click()
        else:
            self.get_details_input()[0].click()

    def enter_details(self, details=''):
        self.get_details_input()[0].clear()
        self.get_details_input()[0].send_keys(details)

    def get_expertise_placeholder(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.EXPERTISE_PLC))

    def get_expertise_input(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.EXPERTISE_INPUT))
        except TimeoutException:
            return []

    def click_expertise(self):
        if len(self.get_expertise_input()) == 0:
            self.get_expertise_placeholder().click()
        else:
            self.get_expertise_input()[0].click()

    def enter_expertise(self, expertise=''):
        self.get_expertise_input()[0].clear()
        self.get_expertise_input()[0].send_keys(expertise)

    def get_boost_link(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.BOOST_YOUR_PROFILE_LINK))

    def click_boost_link(self):
        self.get_boost_link().click()

    def get_new_case_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.BOOST_MW_NEW_CASE_BTN))

    def get_invite_attorney_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.BOOST_MW_INVITE_ATTORNEY_BTN))

    def get_invite_team_member_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.BOOST_MW_INVITE_TM_BTN))

    def click_new_case_btn(self):
        self.get_new_case_btn().click()

    def click_invite_attorney_btn(self):
        self.get_invite_attorney_btn().click()

    def click_invite_tm_btn(self):
        self.get_invite_team_member_btn().click()

    def get_first_invite_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.ATTORNEY_MW_INVITE_BTN_1))

    def get_second_invite_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.ATTORNEY_MW_INVITE_BTN_2))

    def click_first_invite(self):
        self.get_first_invite_btn().click()

    def click_second_invite(self):
        self.get_second_invite_btn().click()

    def get_attorney_email(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.ATTORNEY_MW_EMAIL_INPUT))

    def enter_attorney_email(self, email):
        self.get_attorney_email().click()
        self.get_attorney_email().clear()
        self.get_attorney_email().send_keys(email)

    def get_attorney_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.ATTORNEY_MW_MESSAGE_TEXT))

    def enter_attorney_message(self, message):
        self.get_attorney_message().click()
        self.get_attorney_message().clear()
        self.get_attorney_message().send_keys(message)

    def get_no_btn_from_popup(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.DEFAULT_MSG_CONFIRMATION_NO_BTN))

    def get_yes_btn_from_popup(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.DEFAULT_MSG_CONFIRMATION_YES_BTN))

    def click_services_tab(self):
        self.wait.until(EC.element_to_be_clickable(self.profile_locator.SERVICES_TAB)).click()

    def click_members_tab(self):
        self.wait.until(EC.element_to_be_clickable(self.profile_locator.TEAM_MEMBERS_TAB)).click()

    def click_the_item(self):
        self.get_item().click()

    def get_iptype_select(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.IP_TYPE))

    def get_service_select(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.SERVICE))

    def get_jurisdiction_select(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.JURISDICTION))

    def get_handling_member_select(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.HANDLING_MEMBER))

    def click_handling_member_select(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR,
            self.profile_locator.HANDLING_MEMBER + '.ui-select-toggle'))).click()

    def get_handling_member_value(self):
        return self.wait_two_sec.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR,
            self.profile_locator.HANDLING_MEMBER + '.ui-select-toggle'))).get_attribute("placeholder")

    def get_pto_charges_pledge(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.PTO_CHARGES_PLEDGE))

    def get_discount_pledge(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.DISCOUNT_15_PLEDGE))

    def get_money_back_pledge(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.MONEY_BACK_GUARANTEE_PLEDGE))

    def get_messages_through_pekama_pledge(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.MESSAGES_THROUGH_PEKAMA_PLEDGE))

    def get_empty_select(self, select):
        try:
            return self.wait_two_sec.until(
                EC.visibility_of_all_elements_located((By.CSS_SELECTOR, select + '.ui-select-toggle:enabled:not(.ng-hide)')))
        except TimeoutException:
            return []

    def get_filled_select(self, select):
        try:
            return self.wait_two_sec.until(
                EC.visibility_of_all_elements_located((By.CSS_SELECTOR, select + '.ui-select-match:not(.ng-hide)')))
        except:
            return []

    def get_opened_select(self, select):
        return self.driver.find_elements(By.CSS_SELECTOR, select + '.open .ui-select-toggle')

    def get_responder_chbx(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.RESPONDER_CHBX))

    def set_pledge_to(self, pledge, state):
        (pledge + '.toggle-group__label:nth-of-type(%s)' % state).click()

    def set_item(self, select, name):
        print('length filled', len(self.get_filled_select(select)))
        print('length empty', len(self.get_empty_select(select)))
        if len(self.get_empty_select(select)) > 0:
            print('empty input displayed')
            self.get_empty_select(select)[0].click()
        else:
            self.get_filled_select(select)[0].click()
        self.get_opened_select(select)[0].send_keys(name)
        self.click_the_item()

    def add_service(self, iptype, service, jurisdiction=None, handling_member=None, autoresponer=False, details=None):
        self.set_item(self.profile_locator.IP_TYPE, iptype)
        self.set_item(self.profile_locator.SERVICE, service)
        if details is not None:
            self.enter_details(details)
        if autoresponer == True:
            self.add_autoresponder()
        if jurisdiction is not None:
            self.set_item(self.profile_locator.JURISDICTION, jurisdiction)
        if handling_member is not None:
            self.set_item(self.profile_locator.HANDLING_MEMBER, handling_member)
        self.click_add_service_btn()
        self.wait_for_btn_spinner()

    def add_autoresponder(self):
        self.get_responder_chbx().click()

    def get_add_service_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.ADD_BTN))

    def get_edit_service_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.EDIT_BTN))

    def get_delete_service_btn(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.REMOVE_BTN))
        except TimeoutException:
            return []

    def get_confirm_service_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.CONFIRM_BTN))

    def click_confirm_service_btn(self):
        self.get_confirm_service_btn().click()

    def get_cancel_service_btn(self):
        return self.driver.find_element(self.profile_locator.CANCEL_BTN)

    def click_add_service_btn(self):
        self.get_add_service_btn().click()
        self.wait_for_btn_spinner()

    def click_edit_service_button(self):
        self.get_edit_service_btn().click()

    def remove_all_services(self):
        for delete_icon in self.get_delete_service_btn():
            delete_icon.click()
            self.click_yes_btn()
            time.sleep(1.5)

    def ensure_services_are_empty(self):
        if len(self.get_delete_service_btn()) > 0:
            self.remove_all_services()
        else:
            pass

    def get_services(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.SERVICE_FORM))
        except TimeoutException:
            return []

    def edit_service(self, iptype=None, service=None, country=None):
        self.click_edit_service_button()
        if iptype is not None:
            self.set_item(self.profile_locator.IP_TYPE, iptype)
        if service is not None:
            self.set_item(self.profile_locator.SERVICE, service)
        if country is not None:
            self.set_item(self.profile_locator.JURISDICTION, country)
        self.click_confirm_service_btn()
        self.wait_for_btn_spinner()

    def is_element_in_service(self, element, value):
        try:
            if value in self.wait.until(EC.visibility_of_element_located((
                    By.CSS_SELECTOR, ('[ng-if-start] %s .field__text_static' % element)))).text:
                return True
        except TimeoutException:
            return False

    def get_remove_team_member_icon(self):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.DELETE_MEMBER_ICON))
        except TimeoutException:
            return []

    def remove_team_member(self):
        self.get_remove_team_member_icon()[0].click()
        self.click_yes_btn()
        time.sleep(8)

    def get_invite_tm_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.INVITE_MEMBER_BTN))

    def get_email_input(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.EMAIL_INPUT))

    def get_send_invite_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.SEND_INVITE))

    def get_ok_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.INCREASED_MODAL))

    def open_invite_modal(self):
        self.get_invite_tm_btn().click()

    def submit_email(self, email=''):
        self.get_email_input().clear()
        self.get_email_input().send_keys(email)
        self.get_send_invite_btn().click()

    def add_team_member(self, email):
        self.open_invite_modal()
        self.submit_email(email)
        self.wait_for_btn_spinner()
        self.get_ok_btn().click()
        self.driver.refresh()

    def get_community_score(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.SCORE)).text

    def ensure_no_members(self):
        if len(self.get_remove_team_member_icon()) > 0:
            for member_icon in self.get_remove_team_member_icon():
                member_icon.click()
                self.click_yes_btn()
        else:
            pass
        time.sleep(6)

    def get_already_member_msg(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.ALREADY_A_MEMBER_MSG))

    def get_primary_contact_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.PRIMARY_NAME)).text

    def get_all_members(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.profile_locator.MEMBER_ROW))

    def get_member_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.profile_locator.MEMBER_ROW)).text

    def get_chbox(self):
        return self.wait.until(EC.element_to_be_clickable(self.profile_locator.CHECKBOX))

    def click_primary_chbox(self):
        self.get_chbox().click()

    def set_primary_contact(self):
        for member in self.get_all_members():
            if len(self.get_remove_team_member_icon()) > 0:
                self.click_primary_chbox()
                self.member_name = self.get_member_name()
                self.wait_for_btn_spinner()
                break
            else:
                continue

    def get_members_status(self):
        self.active_members = 0
        self.inactive_members = 0
        n = 0
        for member in self.get_all_members():
            n += 1
            if 'inactive' not in member.text:
                self.active_members += 1
            else:
                self.inactive_members += 1
        return self.active_members, self.inactive_members
