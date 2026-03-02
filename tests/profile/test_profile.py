import pytest

from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.profile.profile_page import ProfilePage
from pages.basepage import BasePage
from pages.profile.locators import ProfileLocators


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class TestProfile:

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
        yield
        self.driver.refresh()

    @pytest.mark.run
    def test_website__valid(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website('http://test.com')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 0

    @pytest.mark.run
    def test_website__valid_maxsize(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website_maxlength(190)
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 0

    @pytest.mark.run
    def test_website__invalid_maxsize(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website_maxlength(191)
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 1
        assert len(self.basepage.get_error_msg('invalidURL')) == 1

    @pytest.mark.run
    def test_website__invalid_protocol_without_colon(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website('http//mysite.com')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 1
        assert len(self.basepage.get_error_msg('invalidURL')) == 1

    @pytest.mark.run
    def test_website__invalid_protocol_without_slash(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website('http:mysite.com')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 1
        assert len(self.basepage.get_error_msg('invalidURL')) == 1

    @pytest.mark.run
    def test_website__invalid_without_protocol(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website('mysite.com')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 1
        assert len(self.basepage.get_error_msg('invalidURL')) == 1

    @pytest.mark.run
    def test_website__invalid_without_domain(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website('http://mysitecom')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 1
        assert len(self.basepage.get_error_msg('invalidURL')) == 1

    @pytest.mark.run
    def test_website__invalid_www(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website('www.mysite.com')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 1
        assert len(self.basepage.get_error_msg('invalidURL')) == 1

    @pytest.mark.run
    def test_website_valid__empty(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website()
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 0

    @pytest.mark.run
    def test_website__invalid_small_domain(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_website()
        self.profile_page.enter_website('http://mysite.c')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 1
        assert len(self.basepage.get_error_msg('invalidURL')) == 1

    @pytest.mark.run
    def test_description__valid(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_description()
        self.profile_page.enter_description('Description is here')
        self.profile_page.click_org_submit_btn()
        assert len(self.profile_page.get_org_save_btn()) == 0

    @pytest.mark.run
    def test_expertise__valid_maxsize(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_expertise()
        self.profile_page.enter_expertise(self.basepage.get_random_name(512))
        self.profile_page.click_expertise_submit_btn()
        assert len(self.profile_page.get_expertise_save_btn()) == 0

    @pytest.mark.run
    def test_expertise__invalid_maxsize(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_expertise()
        self.profile_page.enter_expertise(self.basepage.get_random_name(513))
        self.profile_page.click_expertise_submit_btn()
        assert len(self.profile_page.get_expertise_save_btn()) == 0
        assert len(self.profile_page.get_expertise_input()[0].get_attribute('value')) == 512

    @pytest.mark.run
    def test_expertise__invalid_empty(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_expertise()
        self.profile_page.enter_expertise()
        self.profile_page.click_expertise_submit_btn()
        assert len(self.profile_page.get_expertise_save_btn()) == 1
        assert len(self.basepage.get_error_msg('empty')) == 1

    @pytest.mark.run
    def test_boost_start_new_case(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_boost_link()
        self.profile_page.click_new_case_btn()
        assert self.basepage.WIZARD_URL in self.driver.current_url

    @pytest.mark.run
    def test_boost_invite_attorney(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_boost_link()
        self.profile_page.click_invite_attorney_btn()
        assert self.profile_page.get_first_invite_btn().is_displayed()

    @pytest.mark.run
    def test_boost_invite_attorney(self):
        self.nav_page.navigate_to_profile()
        self.profile_page.click_boost_link()
        self.profile_page.click_invite_tm_btn()
        assert self.basepage.MEMBERS_URL in self.driver.current_url

