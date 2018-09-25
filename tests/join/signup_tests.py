import unittest
import pytest
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.join.locators import RegexStrings


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class SignUpTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.join_page = JoinPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.regex_locator = RegexStrings
        if self.nav_page.is_cc_displayed():
            self.nav.click_got_it_on_cc()
        yield
        mainHandle = self.driver.window_handles[0]
        for handle in self.driver.window_handles:
            if (handle != mainHandle):
                self.driver.switch_to.window(handle)
                self.driver.close()
        self.driver.switch_to.window(mainHandle)
        self.join_page.driver.refresh()

    @pytest.mark.run
    def test_all_empty(self):
        self.join_page.submit_signup_form(type="signup")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 5, "Confirm message is not shown")

    @pytest.mark.run
    def test_valid(self):
        self.join_page.submit_signup_form(firstname="First", lastname="Last", company="Company",
                                          email="test0123@test.com", type="signup", password="1")
        self.assertTrue(self.join_page.get_signup_success_msg().is_displayed())

    @pytest.mark.run
    def test_first_empty(self):
        self.join_page.submit_signup_form(lastname="Last", company="Company", email="test0123@test.com",
                                          type="signup", password="1")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1,
                         "Wrong qty or Error message is not displayed")

    @pytest.mark.run
    def test_last_empty(self):
        self.join_page.submit_signup_form(firstname="First", company="Company", email="test0123@test.com",
                                          type="signup", password="1")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1,
                         "Wrong qty or Error message is not displayed")

    @pytest.mark.run
    def test_company_empty(self):
        self.join_page.submit_signup_form(firstname="First", lastname="Last", email="test0123@test.com",
                                          type="signup", password="1")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1,
                         "Wrong qty or Error message is not displayed")

    @pytest.mark.run
    def test_email_empty(self):
        self.join_page.submit_signup_form(firstname="First", lastname="Last", company="Company",
                                          type="signup", password="1")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1,
                         "Wrong qty or Error message is not displayed")

    @pytest.mark.run
    def test_password_empty(self):
        self.join_page.submit_signup_form(firstname="First", lastname="Last", company="Company",
                                          email="test0123@test.com", type="signup")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1,
                         "Wrong qty or Error message is not displayed")

    @pytest.mark.run
    def test_max_value_field(self):
        self.join_page.submit_signup_form(firstname="A" * 101, lastname="B" * 101, company="C" * 101,
                                          email="t"*91+"@gmail.com", type="signup", password="1"*101)
        self.assertEqual(len(self.join_page.get_error_msg("size")), 5,
                         "Wrong qty or Error message is not displayed")

    @pytest.mark.run
    def test_invalid_email(self):
        self.join_page.submit_signup_form(firstname="A" * 100, lastname="B" * 100, company="C" * 100,
                                          email="testgmail.com", type="signup", password="1" * 100)
        self.assertEqual(len(self.join_page.get_error_msg("invalidEmail")), 1,
                         "Wrong qty or Error message is not displayed")

    @pytest.mark.run
    def test_existing_email(self):
        self.join_page.submit_signup_form(firstname="First", lastname="Last", company="Company",
                                          email="test03@historyca.info", type="signup", password="1")
        self.assertTrue(self.join_page.get_error_msg("existEmail").is_displayed(), "Error message is not displayed")

    @pytest.mark.run
    def test_TOU_modal(self):
        self.join_page.open_tou_window()
        self.assertTrue(self.join_page.get_terms_block().is_displayed(),
                        'The element is not found. ')

    @pytest.mark.last
    def test_button_disabled(self):
        self.join_page.click_sign_link()
        self.assertFalse(self.join_page.validate_btn_state(), "SignUp button state is wrong")

    @pytest.mark.run
    def test_email_confirmation(self):
        self.join_page.submit_signup_form(firstname="autotest", lastname="checking", company="automation",
                                          email="testqweeco007@gmail.com", type="signup", password="1")
        self.join_page.follow_the_link(username="testqweeco007@gmail.com",
                                       regex_url=self.regex_locator.CONFIRM_EMAIL_URL)
        self.assertTrue(self.join_page.get_login_email().is_displayed(), "Login form is not shown")
