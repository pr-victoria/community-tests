import re
import time

from selenium.common.exceptions import TimeoutException

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.join.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.support import expected_conditions as EC

from pages.wizard.locators import WizardLocators
from pages.your_ip.yourip_page import YourIPPage


class WizardPage(BasePage):

    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        self.wizard_locator = WizardLocators
        self.join_page = JoinPage(self.driver)
        self.sf_locator = SignUpFormLocators
        self.lf_locator = LoginFormLocators
        self.rf_locator = RestoreFormLocators
        self.npf_locator = NewPasswordFormLocators

    def get_empty_famname_error(self):
        return self.driver.find_elements(*self.wizard_locator.EMPTY_FAMILY_NAME_ERR)

    def get_empty_task_title_error(self):
        return self.driver.find_elements(*self.wizard_locator.EMPTY_TASK_TITLE_ERR)

    def get_existing_email_error(self):
        return self.driver.find_elements(*self.wizard_locator.EMAIL_EXIST)

    def get_iptype_select(self):
        return self.driver.find_element(*self.wizard_locator.IPTYPE_SELECT)

    def click_iptype_select(self):
        self.get_iptype_select().click()

    def get_ip_item(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.IPTYPE_ITEM))

    def select_ip_type(self, iptype):
        self.click_iptype_select()
        self.get_iptype_select().send_keys(iptype)
        self.get_ip_item().click()

    def get_family_name(self):
        return self.yourip_page.find_element_by_model(self.wizard_locator.IP_FAMILY_NAME_INPUT)

    def enter_family_name(self, family_name=''):
        self.get_family_name().click()
        self.get_family_name().send_keys(family_name)

    def get_add_jurisdiction(self):
        return self.driver.find_element(*self.wizard_locator.ADD_JURISDICTION_BTN)

    def get_search_jurisdiction(self):
        return self.driver.find_element(*self.wizard_locator.SEARCH_JURISD_INPUT)

    def get_jurisdiction_item(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.JURISDICTION_ITEM))

    def get_task_item(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.TASK_ITEM))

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
        self.get_task_item().click()

    def get_skip_task(self):
        return self.driver.find_element(*self.wizard_locator.SKIP_TASK)

    def click_skip_task(self):
        self.get_skip_task().click()
        self.wait_for_btn_spinner()

    def get_skip_quote(self):
        return self.driver.find_element(*self.wizard_locator.SKIP_QUOTES)

    def click_skip_quote(self):
        self.get_skip_quote().click()

    def get_add_experts_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.ADD_EXPERTS_BTN))

    def click_add_experts_btn(self):
        self.get_add_experts_btn().click()

    # Experts page
    def get_your_associates_part(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.YOUR_ASSOCIATES_PART))

    def get_expanded_associates(self):
        return self.driver.find_elements(*self.wizard_locator.EXPANDED_ASSOCIATES)

    def ensure_associates_expanded(self):
        self.get_expert_chbx()
        self.associates = True
        if not len(self.get_expanded_associates()) > 0:
            self.associates = False
            self.get_your_associates_part().click()

    def get_add_associate(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.ADD_FOREIGN_ASSOCIATE))

    def click_add_associate(self):
        self.get_add_associate().click()

    def get_practice_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.PRACTICE_NAME))

    def enter_practice_name(self, name=''):
        self.get_practice_name().clear()
        self.get_practice_name().send_keys(name)

    def get_associate_email(self):
        return self.driver.find_element(*self.wizard_locator.EMAIL)

    def enter_associate_email(self, email=''):
        self.get_expert_chbx()
        if self.associates == True:
            for associate in self.get_all_associates_email():
                if email in associate.text:
                    email = self.generate_random_email(20)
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
        for arg in args:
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
        return self.wait.until(EC.visibility_of_all_elements_located(self.wizard_locator.EXPERTS_CHBX))

    def get_expert_names(self, name):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(
                (By.XPATH, "//div[@class='expert-header' and contains(.,'%s')]" %name)))
        except TimeoutException:
            return []

    def get_expert_cs(self, name):
        if len(self.get_expert_names(name)) == 1:
            cs = int(re.findall('\d+', self.get_expert_names(name)[0].text)[0])
            return cs

    def click_the_experts_name(self, name):
        print('len',len(self.get_expert_names(name)))
        print('elems', self.get_expert_names(name))
        print('first elem', self.get_expert_names(name)[0])
        if len(self.get_expert_names(name)) == 1:
            self.get_expert_names(name)[0].click()
        else:
            print('Expert is not found')

    def click_expert_chbx(self):
        self.get_expert_chbx()[0].click()

    def choose_several_experts(self):
        self.get_expert_chbx()[0].click()
        self.get_expert_chbx()[1].click()

    def get_add_to_enquiry_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.ADD_TO_ENQUIRY_BTN))

    def click_add_to_enquiry_btn(self):
        self.get_add_to_enquiry_btn().click()

    def get_send_case(self):
        return self.wait.until(EC.element_to_be_clickable(self.wizard_locator.SEND_CASE))

    def click_send_case(self):
        self.get_send_case().click()
        self.wait_for_btn_spinner()

    def get_conversation(self):
        time.sleep(2)
        return self.wait.until(EC.visibility_of_element_located(self.wizard_locator.CONVERSATION))

    def get_messages(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.wizard_locator.MESSAGE))

    def is_message_displayed(self, type, requester='', responder='', handling_member=''):
        if type == 'intro':
            return 'I have some work in your jurisdiction.' in self.get_conversation().text
        elif type == 'sent':
            return 'Thank you for all the information.' in self.get_conversation().text
        elif type == 'confirmed':
            return 'to confirm safe receipt of your instructions' in self.get_conversation().text
        elif type == 'completed':
            return 'the work was completed on time.' in self.get_conversation().text
        elif type == 'quoted':
            return 'My total quote to complete' in self.get_conversation().text
        elif type == 'withdraw':
            return 'Please DO NOT proceed with this filing' in self.get_conversation().text
        elif type == 'responder':
            print('--------\n',self.get_conversation().text,'\n--------')
            return 'Hi %s' % requester and 'Thank you for getting in touch with %s' % responder \
                   and 'Best\n%s' % handling_member in self.get_conversation().text
        else:
            return False

    def add_new_associate(self, practice, email, first, last):
        self.click_add_associate()
        self.enter_practice_name(practice)
        self.enter_associate_email(email)
        self.enter_associate_first_name(first)
        self.enter_associate_last_name(last)
        self.click_add_btn()

    def add_enquiry_with_associate(self):
        self.yourip_page.click_new_enquiry_btn()
        self.select_ip_type('Patent')
        self.fill_in_all_steps('Patent', 'Test family', 'All countries', 'Foreign')
        self.click_add_experts_btn()
        self.ensure_associates_expanded()
        self.add_new_associate('Practice', self.generate_random_email(20), 'First', 'Last')
        self.get_add_associate()
        self.click_associate_chbx()
        self.click_add_to_enquiry_btn()
        self.click_send_case()

    def add_enquiry_with_several_experts(self):
        self.yourip_page.click_new_enquiry_btn()
        self.fill_in_all_steps('Patent', 'Test family', 'All countries', 'Foreign')
        self.click_add_experts_btn()
        self.choose_several_experts()
        self.click_add_to_enquiry_btn()
        self.click_send_case()
        self.get_conversation()

    def create_an_enquiry_with_the_expert(self, name):
        self.yourip_page.click_new_enquiry_btn()
        self.fill_in_all_steps('Patent', 'Test family', 'All countries', 'Foreign')
        self.click_add_experts_btn()
        self.click_the_experts_name(name)
        self.click_add_to_enquiry_btn()
        self.click_send_case()
        self.get_conversation()

    def get_all_associates_email(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.wizard_locator.ALL_ASSOCIATE_EMAILS))

    def fill_in_all_steps(self, iptype=None, family_title='', country=None, service=''):
        if iptype is not None:
            self.select_ip_type(iptype)
        if country is not None:
            self.select_jurisdiction(country)
        self.enter_family_name(family_title)
        self.select_task_title(service)

    def get_wizard_jurisdictions(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.wizard_locator.JURISDICTION))

    def is_jurisdiction_present(self, jurisdiction):
        for i in self.get_wizard_jurisdictions():
            if jurisdiction in i.text:
                return True
            else:
                return False