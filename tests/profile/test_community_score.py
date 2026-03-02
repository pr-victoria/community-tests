import pytest

from selenium.webdriver.common.keys import Keys

from pages.experts.experts_page import ExpertsPage
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.profile.profile_page import ProfilePage
from pages.basepage import BasePage
from pages.profile.locators import ProfileLocators
from pages.wizard.enquiry_page import EnquiryPage
from pages.wizard.wizard_page import WizardPage


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class TestCommunityScore:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.nav_page = NavigationOnPage(self.driver)
        self.profile_page = ProfilePage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.enquiry_page = EnquiryPage(self.driver)
        self.basepage = BasePage(self.driver)
        self.profile_locator = ProfileLocators
        self.experts_page = ExpertsPage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        self.nav_page.navigate_to_profile()
        self.profile_page.ensure_opened_test_team()
        yield
        self.driver.refresh()

    @pytest.mark.run
    def test_community_score__add_member_increase_20(self):
        self.profile_page.click_members_tab()
        self.profile_page.ensure_no_members()
        current_cs = int(self.profile_page.get_community_score())
        print('cur cs ', current_cs)
        self.profile_page.add_team_member('test14@historyca.info')
        self.driver.refresh()
        new_cs = int(self.profile_page.get_community_score())
        print('new cs ', new_cs)
        assert new_cs == current_cs + 20, 'Community score is not increased'

    @pytest.mark.run
    def test_community_score__add_member_subtract_20(self):
        self.profile_page.click_members_tab()
        self.profile_page.ensure_no_members()
        self.profile_page.add_team_member('test14@historyca.info')
        current_cs = int(self.profile_page.get_community_score())
        self.profile_page.remove_team_member()
        new_cs = int(self.profile_page.get_community_score())
        assert new_cs == current_cs - 20, 'Community score is not subtracted'

    @pytest.mark.run
    def test_community_score__send_case_increase_75(self):
        self.profile_page.click_services_tab()
        self.profile_page.remove_all_services()
        self.profile_page.add_service('Patent', 'Foreign', 'Belarus')
        responder = self.profile_page.get_team_name().text
        print('responder - ', responder)
        self.profile_page.choose_replying_team('Team name')
        requester = self.profile_page.get_team_name().text
        current_cs = int(self.profile_page.get_community_score())
        print('requester - ', requester)
        self.nav_page.navigate_to_experts()
        self.experts_page.search_for_an_expert('Patent', 'Belarus', responder)
        self.wizard_page.click_the_experts_name(responder)
        experts_score = self.wizard_page.get_expert_cs(responder)
        print('exp score - ', experts_score)
        self.experts_page.click_discuss()
        self.wizard_page.fill_in_all_steps(family_title="new")
        self.wizard_page.click_send_case()
        self.wizard_page.get_conversation()
        self.enquiry_page.send_instructions()
        assert 'Instructions sent' in self.enquiry_page.get_status_lb().text
        self.enquiry_page.confirm_instructions()
        self.nav_page.click_header_back_btn()
        self.nav_page.navigate_to_experts()
        self.experts_page.search_for_an_expert('Patent', 'Belarus', responder)
        new_exp_score = self.wizard_page.get_expert_cs(responder)
        print('new exp score - ', new_exp_score)
        assert new_exp_score == experts_score + 25
        self.nav_page.navigate_to_profile()
        self.driver.refresh()
        new_cs = int(self.profile_page.get_community_score())
        assert new_cs == current_cs + 75, 'Community score is not increased'

    @pytest.mark.run
    def test_community_score__like_existing_expert_increase_decrease_25(self):
        self.nav_page.navigate_to_experts()
        self.experts_page.search_for_an_expert('Patent', 'All countries', "Pearson Specter")
        experts_score = self.wizard_page.get_expert_cs("Pearson Specter")
        if self.experts_page.is_liked():
            print('initial score--------', experts_score)
            self.experts_page.click_like_btn()
            self.experts_page.get_search_field().click()
            self.experts_page.get_search_field().send_keys(Keys.ENTER)
            self.experts_page.get_experts_tile_invisibility()
            self.experts_page.get_experts_tile_visibility()
            new_experts_score = self.wizard_page.get_expert_cs("Pearson Specter")
            print(new_experts_score)
            assert new_experts_score == experts_score - 25
        elif not self.experts_page.is_liked():
            print('initial score not--------', experts_score)
            self.experts_page.click_like_btn()
            self.experts_page.get_search_field().click()
            self.experts_page.get_search_field().send_keys(Keys.ENTER)
            self.experts_page.get_experts_tile_invisibility()
            self.experts_page.get_experts_tile_visibility()
            new_experts_score = self.wizard_page.get_expert_cs("Pearson Specter")
            print(new_experts_score)
            assert new_experts_score == experts_score + 25

    @pytest.mark.run
    def test_community_score__like_not_existing_inc_dec_5(self):
        self.nav_page.navigate_to_experts()
        self.experts_page.fill_in_free_text("PRVICTORIA")
        self.experts_page.get_experts_tile_visibility()
        experts_score = self.wizard_page.get_expert_cs("PRVICTORIA")
        if self.experts_page.is_liked():
            print('initial score--------', experts_score)
            self.experts_page.click_like_btn()
            self.driver.refresh()
            self.experts_page.fill_in_free_text("PRVICTORIA")
            self.experts_page.get_experts_tile_visibility()
            new_experts_score = self.wizard_page.get_expert_cs("PRVICTORIA")
            print(new_experts_score)
            assert new_experts_score == experts_score - 5
        elif not self.experts_page.is_liked():
            print('initial score not--------', experts_score)
            self.experts_page.click_like_btn()
            self.driver.refresh()
            self.experts_page.fill_in_free_text("PRVICTORIA")
            self.experts_page.get_experts_tile_visibility()
            new_experts_score = self.wizard_page.get_expert_cs("PRVICTORIA")
            print(new_experts_score)
            assert new_experts_score == experts_score + 5
