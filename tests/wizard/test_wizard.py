import pytest
import time

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.wizard.locators import WizardLocators
from pages.wizard.wizard_page import WizardPage
from pages.your_ip.yourip_page import YourIPPage
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class TestWizard:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.yourip_locator = YourIPLocators
        self.wizard_locator = WizardLocators
        self.nav_page = NavigationOnPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        self.basepage = BasePage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        self.nav_page.navigate_to_your_ip()
        self.yourip_page.click_show_tasks()
        yield
        print(self.driver.current_url)
        if not '/families' in self.driver.current_url:
            self.nav_page.click_header_back_btn()
        self.driver.refresh()

    @pytest.mark.run
    def test_wizard_member_create(self):
        self.yourip_page.click_new_enquiry_btn()
        self.wizard_page.select_ip_type('Patent')
        family_name = self.basepage.get_random_name(10)
        self.wizard_page.enter_family_name(family_name)
        self.wizard_page.select_jurisdiction('All countries')
        self.wizard_page.click_skip_task()
        self.yourip_page.click_show_tasks()
        self.yourip_page.get_task_multiplier()
        assert family_name in self.yourip_page.get_families()[0].text

    # @pytest.mark.run
    # def test_wizard_several_members_create(self):
    #     self.yourip_page.click_new_enquiry_btn()
    #     self.wizard_page.select_ip_type('Patent')
    #     self.wizard_page.enter_family_name('Test family')
    #     self.wizard_page.select_jurisdiction('All countries','Algeria','Belarus')
    #     self.wizard_page.click_skip_task()
    #     self.yourip_page.click_show_tasks()
    #     self.yourip_page.get_task_multiplier()
    #     assert self.yourip_page.is_member_in_family('All countries','Algeria','Belarus')
    #
    # @pytest.mark.run
    # def test_invalid_family_title_empty(self):
    #     self.yourip_page.click_new_enquiry_btn()
    #     self.wizard_page.enter_family_name('123')
    #     self.wizard_page.get_family_name().clear()
    #     assert len(self.wizard_page.get_empty_famname_error()) == 1, "Error message is not displayed"
    #
    # @pytest.mark.run
    # def test_wizard_family_with_task_create(self):
    #     self.yourip_page.click_new_enquiry_btn()
    #     self.wizard_page.select_ip_type('Patent')
    #     self.wizard_page.enter_family_name('Test family')
    #     self.wizard_page.select_jurisdiction('All countries')
    #     self.wizard_page.select_task_title('Foreign Associate')
    #     self.wizard_page.click_skip_quote()
    #     self.yourip_page.click_show_tasks()
    #     self.yourip_page.get_task_multiplier()
    #     assert 'Foreign Associate' == self.yourip_page.get_task_title()[0].text
    #
    # @pytest.mark.run
    # def test_invalid_task_title_empty(self):
    #     self.yourip_page.click_new_enquiry_btn()
    #     self.wizard_page.select_ip_type('Patent')
    #     self.wizard_page.enter_family_name('Test family')
    #     self.wizard_page.select_jurisdiction('All countries')
    #     self.wizard_page.select_task_title('F')
    #     self.wizard_page.get_task_title().clear()
    #     assert len(self.wizard_page.get_empty_task_title_error()) == 1, "Error message is not displayed"
    #
    # @pytest.mark.run
    # def test_enquiry_create_with_associate(self):
    #     self.yourip_page.click_new_enquiry_btn()
    #     self.wizard_page.select_ip_type('Patent')
    #     self.wizard_page.enter_family_name('Test family')
    #     self.wizard_page.select_jurisdiction('All countries')
    #     self.wizard_page.select_task_title('Foreign Associate')
    #     self.wizard_page.click_add_experts_btn()
    #     self.wizard_page.ensure_associates_expanded()
    #     self.wizard_page.add_new_associate('Practice', self.basepage.generate_random_email(20), 'First', 'Last')
    #     self.wizard_page.get_add_associate()
    #     self.wizard_page.click_associate_chbx()
    #     self.wizard_page.click_add_to_enquiry_btn()
    #     self.wizard_page.click_send_case()
    #     assert self.wizard_page.is_message_displayed('intro')
    #
    # @pytest.mark.run
    # def test_enquiry_create_with_expert(self):
    #     self.yourip_page.click_new_enquiry_btn()
    #     self.wizard_page.select_ip_type('Patent')
    #     self.wizard_page.enter_family_name('Test family')
    #     self.wizard_page.select_jurisdiction('All countries')
    #     self.wizard_page.select_task_title('Foreign Associate')
    #     self.wizard_page.click_add_experts_btn()
    #     self.wizard_page.click_expert_chbx()
    #     self.wizard_page.click_add_to_enquiry_btn()
    #     self.wizard_page.click_send_case()
    #     assert self.wizard_page.is_message_displayed('intro')