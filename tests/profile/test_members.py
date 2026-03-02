import pytest
import time

from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.profile.profile_page import ProfilePage
from pages.basepage import BasePage
from pages.profile.locators import ProfileLocators


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class TestMembers:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.nav_page = NavigationOnPage(self.driver)
        self.profile_page = ProfilePage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.basepage = BasePage(self.driver)
        self.profile_locator = ProfileLocators
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        self.nav_page.navigate_to_profile()
        self.profile_page.click_members_tab()
        self.profile_page.ensure_no_members()
        yield
        self.driver.refresh()

    @pytest.mark.run
    def test_add_member__empty_email(self):
        self.profile_page.open_invite_modal()
        self.profile_page.submit_email()
        assert len(self.basepage.get_error_msg('empty')) == 1, 'Error message is not shown'

    @pytest.mark.run
    def test_add_member__invalid_size_email(self):
        self.profile_page.open_invite_modal()
        self.profile_page.submit_email(self.basepage.generate_random_email(247))
        assert len(self.basepage.get_error_msg('size')) == 1, 'Error message is not shown'

    @pytest.mark.run
    def test_add_member__invalid_no_symbol(self):
        self.profile_page.open_invite_modal()
        self.profile_page.submit_email('test.com')
        assert len(self.basepage.get_error_msg('invalidEmail')) == 1, 'Error message is not shown'

    @pytest.mark.run
    def test_add_member__invalid_no_dot(self):
        self.profile_page.open_invite_modal()
        self.profile_page.submit_email('test@com')
        assert len(self.basepage.get_error_msg('invalidEmail')) == 1, 'Error message is not shown'

    @pytest.mark.run
    def test_add_existing_member(self):
        self.profile_page.add_team_member('test13@historyca.info')
        self.profile_page.open_invite_modal()
        self.profile_page.submit_email('test13@historyca.info')
        assert len(self.profile_page.get_already_member_msg()) == 1, 'Error message is not shown'

    @pytest.mark.run
    def test_add_inactive_member(self):
        current_cs = int(self.profile_page.get_community_score())
        self.profile_page.add_team_member('random@email.com')
        new_cs = int(self.profile_page.get_community_score())
        assert new_cs == current_cs, 'Community score is changed'

    @pytest.mark.run
    def test_setting_primary_contact(self):
        self.profile_page.add_team_member('test05@historyca.info')
        self.profile_page.set_primary_contact()
        assert self.profile_page.get_primary_contact_name() == self.profile_page.member_name, "Names don't match"

    @pytest.mark.run
    def test_removing_primary_contact(self):
        initial_pc = self.profile_page.get_primary_contact_name()
        self.profile_page.add_team_member('test05@historyca.info')
        self.profile_page.set_primary_contact()
        assert self.profile_page.get_primary_contact_name() == self.profile_page.member_name, "Names don't match"
        self.profile_page.remove_team_member()
        assert self.profile_page.get_primary_contact_name() == initial_pc, "Names don't match"

    @pytest.mark.run
    def test_member_status(self):
        self.profile_page.add_team_member('test04@historyca.info')
        self.profile_page.add_team_member('test12@historyca.info')
        self.profile_page.add_team_member('test2@test.info')
        self.profile_page.add_team_member('test@test.com')
        time.sleep(3)
        assert self.profile_page.get_members_status() == (3,2), "Wrong number of active/inactive members"
