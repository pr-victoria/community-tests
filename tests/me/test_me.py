import pytest

from pages.experts.experts_page import ExpertsPage
from pages.join.join_page import JoinPage
from pages.me.me_page import MePage
from pages.navigation_on_page import NavigationOnPage
from pages.profile.profile_page import ProfilePage
from pages.basepage import BasePage
from pages.profile.locators import ProfileLocators
from pages.wizard.enquiry_page import EnquiryPage
from pages.wizard.wizard_page import WizardPage


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class TestMe:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.nav_page = NavigationOnPage(self.driver)
        self.profile_page = ProfilePage(self.driver)
        self.me_page = MePage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.enquiry_page = EnquiryPage(self.driver)
        self.basepage = BasePage(self.driver)
        self.profile_locator = ProfileLocators
        self.experts_page = ExpertsPage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        self.nav_page.navigate_to_me()
        yield
        self.driver.refresh()

    @pytest.mark.run
    def test_invalid_firstname_size(self):
        self.me_page.enter_firstname(self.basepage.get_random_name(101))
        self.me_page.click_save_name()
        assert len(self.basepage.get_error_msg('size')) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_invalid_firstname_empty(self):
        self.me_page.enter_firstname()
        self.me_page.click_save_name()
        assert len(self.basepage.get_error_msg('empty')) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_invalid_lastname_size(self):
        self.me_page.enter_lastname(self.basepage.get_random_name(101))
        self.me_page.click_save_name()
        assert len(self.basepage.get_error_msg('size')) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_invalid_lastname_empty(self):
        self.me_page.enter_lastname()
        self.me_page.click_save_name()
        assert len(self.basepage.get_error_msg('empty')) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_pwd_changing__wrong_old_pwd(self):
        self.me_page.click_change_pwd()
        self.me_page.enter_old_pwd('qwerty')
        self.me_page.enter_new_pwd('123')
        self.me_page.enter_rep_pwd('123')
        self.me_page.click_save_pwd()
        assert len(self.basepage.get_wrong_old_pwd()) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_pwd_changing__pwd_dont_match(self):
        self.me_page.click_change_pwd()
        self.me_page.enter_old_pwd('1234')
        self.me_page.enter_new_pwd('1')
        self.me_page.enter_rep_pwd('123')
        self.me_page.click_save_pwd()
        assert len(self.join_page.get_passwords_dont_match_error()) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_pwd_changing__old_pwd_blank(self):
        self.me_page.click_change_pwd()
        self.me_page.enter_old_pwd()
        self.me_page.enter_new_pwd('123')
        self.me_page.enter_rep_pwd('123')
        self.me_page.click_save_pwd()
        assert len(self.basepage.get_error_msg('empty')) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_pwd_changing__new_pwd_blank(self):
        self.me_page.click_change_pwd()
        self.me_page.enter_old_pwd('1234')
        self.me_page.enter_new_pwd()
        self.me_page.enter_rep_pwd('123')
        self.me_page.click_save_pwd()
        assert len(self.basepage.get_error_msg('empty')) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_pwd_changing__new_pwd_blank(self):
        self.me_page.click_change_pwd()
        self.me_page.enter_old_pwd('1234')
        self.me_page.enter_new_pwd('123')
        self.me_page.enter_rep_pwd()
        self.me_page.click_save_pwd()
        assert len(self.basepage.get_error_msg('empty')) == 1, "Error message is not displayed"

    # @pytest.mark.last
    # def test_valid_pwd_changing(self):
    #     new_pwd = 123
    #     self.me_page.click_change_pwd()
    #     self.me_page.enter_old_pwd('1234')
    #     self.me_page.enter_new_pwd(new_pwd)
    #     self.me_page.enter_rep_pwd(new_pwd)
    #     self.me_page.click_save_pwd()
    #     self.join_page.logout()
    #     self.join_page.submit_login(email="test03@historyca.info", type="login", password=new_pwd)
    #     assert len(self.nav_page.get_yourip_icon()) == 1, "User is not logged in"
