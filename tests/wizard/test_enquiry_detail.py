import pytest
import time

from pages.join.join_page import JoinPage
from pages.wizard.enquiry_page import EnquiryPage
from pages.wizard.locators import WizardLocators
from pages.wizard.wizard_page import WizardPage
from pages.your_ip.yourip_page import YourIPPage
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class TestEnquiryDetail:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.yourip_locator = YourIPLocators
        self.wizard_locator = WizardLocators
        self.nav_page = NavigationOnPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.enquiry_page = EnquiryPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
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
    def test_enquiry_instructed(self):
        self.wizard_page.add_enquiry_with_associate()
        self.wizard_page.get_conversation()
        self.enquiry_page.send_instructions()
        assert self.wizard_page.is_message_displayed('sent')
        assert 'Instructions sent' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_enquiry_instructed_several_experts(self):
        self.wizard_page.add_enquiry_with_several_experts()
        self.wizard_page.get_conversation()
        self.enquiry_page.send_instructions()
        assert self.wizard_page.is_message_displayed('sent')
        assert 'Instructions sent' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_enquiry_withdrawn(self):
        self.wizard_page.add_enquiry_with_associate()
        self.wizard_page.get_conversation()
        self.enquiry_page.send_instructions()
        self.enquiry_page.withdraw()
        assert self.wizard_page.is_message_displayed('withdraw')
        assert 'Enquiry' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_confirmed_by_requester(self):
        self.wizard_page.add_enquiry_with_associate()
        self.enquiry_page.send_instructions()
        self.enquiry_page.confirm_instructions()
        assert 'Confirmed' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_completed_by_requester(self):
        self.wizard_page.add_enquiry_with_associate()
        self.enquiry_page.send_instructions()
        self.enquiry_page.confirm_instructions()
        self.enquiry_page.complete_instructions()
        assert 'Completed' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_cancelled(self):
        self.wizard_page.add_enquiry_with_associate()
        self.enquiry_page.cancel_instructions()
        assert 'Cancelled' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_confirmed_by_an_expert(self):
        self.enquiry_page.ensure_current_team_is('Pearson Specter')
        self.nav_page.navigate_to_your_ip()
        self.wizard_page.create_an_enquiry_with_the_expert('Paulsen LLP')
        self.enquiry_page.send_instructions()
        url = self.driver.current_url
        self.nav_page.click_header_back_btn()
        self.enquiry_page.ensure_current_team_is('Paulsen LLP')
        self.driver.get(url)
        self.enquiry_page.confirm_instructions_as_an_expert()
        assert 'Confirmed' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_completed_by_an_expert(self):
        self.enquiry_page.ensure_current_team_is('Pearson Specter')
        self.nav_page.navigate_to_your_ip()
        self.wizard_page.create_an_enquiry_with_the_expert('Paulsen LLP')
        self.enquiry_page.send_instructions()
        url = self.driver.current_url
        self.nav_page.click_header_back_btn()
        self.enquiry_page.ensure_current_team_is('Paulsen LLP')
        self.driver.get(url)
        self.enquiry_page.confirm_instructions_as_an_expert()
        self.enquiry_page.complete_instructions_as_an_expert()
        assert 'Completed' in self.enquiry_page.get_status_lb().text

    @pytest.mark.run
    def test_quoted_by_an_expert(self):
        self.enquiry_page.ensure_current_team_is('Pearson Specter')
        self.nav_page.navigate_to_your_ip()
        self.wizard_page.create_an_enquiry_with_the_expert('Paulsen LLP')
        url = self.driver.current_url
        print(url)
        self.nav_page.click_header_back_btn()
        self.enquiry_page.ensure_current_team_is('Paulsen LLP')
        self.driver.get(url)
        self.enquiry_page.reply_with_quotation(50)
        assert '50' in self.enquiry_page.get_status_lb().text
