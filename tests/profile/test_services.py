import pytest
import time

from pages.experts.experts_page import ExpertsPage
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.profile.profile_page import ProfilePage
from pages.wizard.wizard_page import WizardPage
from pages.basepage import BasePage
from pages.profile.locators import ProfileLocators


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class TestServices:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.nav_page = NavigationOnPage(self.driver)
        self.profile_page = ProfilePage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.experts_page = ExpertsPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.basepage = BasePage(self.driver)
        self.profile_locator = ProfileLocators
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        self.nav_page.navigate_to_profile()
        self.profile_page.click_services_tab()
        self.profile_page.ensure_services_are_empty()
        yield
        self.driver.refresh()

    @pytest.mark.run
    def test_add_service(self):
        self.profile_page.add_service(iptype='Patent', service='Foreign')
        assert len(self.profile_page.get_services()) == 1
        assert self.profile_page.is_element_in_service(self.profile_locator.JURISDICTION, 'All countries'), \
            "Service is not added"

    @pytest.mark.run
    def test_delete_service(self):
        self.profile_page.add_service('Trademark', 'Filing')
        self.profile_page.remove_all_services()
        assert len(self.profile_page.get_services()) == 0, "Service is not removed"

    @pytest.mark.run
    def test_expert_not_shown_after_deleting(self):
        current_team = self.profile_page.get_team_name().text
        self.profile_page.add_service('Trademark', 'Filing', 'Belarus')
        self.profile_page.remove_all_services()
        self.nav_page.navigate_to_experts()
        self.experts_page.search_for_an_expert('Trademark', 'Belarus', current_team)
        assert len(self.wizard_page.get_expert_names(current_team)) == 0, "Expert is still shown"

    @pytest.mark.run
    def test_edit_service(self):
        self.profile_page.add_service('Patent', 'Foreign ', 'Belarus')
        self.profile_page.edit_service(country='Albania')
        assert self.profile_page.is_element_in_service(self.profile_locator.IP_TYPE, 'Patent'), \
            "Incorrect ip type is shown"
        assert self.profile_page.is_element_in_service(self.profile_locator.JURISDICTION, 'Albania'), \
            "Jurisdiction is not changed"

    @pytest.mark.run
    def test_expert_is_shown(self):
        self.profile_page.add_service('Patent', 'Foreign ', 'Belarus')
        team_name = self.profile_page.get_team_name().text
        print('team name', team_name)
        self.nav_page.navigate_to_experts()
        self.experts_page.search_for_an_expert('Patent', 'Belarus', team_name)
        assert len(self.wizard_page.get_expert_names(team_name)) > 0, "Expert is not shown"

    @pytest.mark.run
    def test_service_with_autoresponder(self):
        self.profile_page.choose_replying_team('Tasks test team')
        self.profile_page.remove_all_services()
        self.profile_page.add_service('Patent', 'Foreign ', 'Belarus', True)
        responder = self.profile_page.get_team_name().text
        print('responder - ', responder)
        self.profile_page.choose_replying_team('Pearson')
        requester = self.profile_page.get_team_name().text
        print('requester - ', requester)
        self.nav_page.navigate_to_experts()
        self.experts_page.search_for_an_expert('Patent', 'Belarus', responder)
        self.wizard_page.click_the_experts_name(responder)
        self.experts_page.click_discuss()
        self.wizard_page.fill_in_all_steps(family_title='test', service='Foreign')
        self.wizard_page.click_send_case()
        self.wizard_page.get_conversation()
        assert self.wizard_page.is_message_displayed('responder', requester, responder), \
            "Autoresponder message is not sent"

    @pytest.mark.run
    def test_details__invalid_size(self):
        self.profile_page.add_service('Patent', 'Foreign ', 'Belarus', details=self.basepage.get_random_name(1025))
        assert len(self.basepage.get_error_msg('size')) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_details__valid_size(self):
        self.profile_page.add_service('Patent', 'Foreign ', 'Belarus', details=self.basepage.get_random_name(1024))
        assert len(self.basepage.get_error_msg('size')) == 0, "Error message is shown"

    @pytest.mark.run
    def test_default_handling_member(self):
        default_handling_member = self.profile_page.get_handling_member_value()
        assert self.profile_page.get_primary_contact_name() in default_handling_member, \
            'Default handling member is not primary'

    @pytest.mark.run
    def test_handling_members_list_contains_active_team_members(self):
        self.profile_page.click_members_tab()
        self.profile_page.ensure_no_members()
        self.profile_page.add_team_member('test04@historyca.info')
        self.profile_page.add_team_member('test06@historyca.info')
        self.profile_page.add_team_member('test@test.com')
        time.sleep(3)
        active = self.profile_page.get_members_status()[0]
        self.profile_page.click_services_tab()
        self.profile_page.click_handling_member_select()
        assert len(self.profile_page.get_all_droplist_items()) == active, "# of handling members don't match"

    @pytest.mark.run
    def test_custom_handling_member(self):
        self.profile_page.choose_replying_team('Tasks test team')
        self.profile_page.remove_all_services()
        self.profile_page.click_members_tab()
        self.profile_page.ensure_no_members()
        self.profile_page.add_team_member('test04@historyca.info')
        time.sleep(3)
        self.profile_page.click_services_tab()
        self.profile_page.add_service('Patent', 'Foreign', 'Belarus', handling_member='Donna', autoresponer=True)
        responder = self.profile_page.get_team_name().text
        print('responder - ', responder)
        self.profile_page.choose_replying_team('Pearson')
        requester = self.profile_page.get_team_name().text
        print('requester - ', requester)
        self.nav_page.navigate_to_experts()
        self.experts_page.search_for_an_expert('Patent', 'Belarus', responder)
        self.wizard_page.click_the_experts_name(responder)
        self.experts_page.click_discuss()
        self.wizard_page.fill_in_all_steps(family_title='test', service='Foreign')
        self.wizard_page.click_send_case()
        self.wizard_page.get_conversation()
        assert self.wizard_page.is_message_displayed('responder', requester, responder, 'Donna'), \
            "Autoresponder message is not sent"
