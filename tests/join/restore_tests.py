import unittest
import pytest
import time
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.join.locators import *
from selenium.webdriver.common.keys import Keys


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class RestoreTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.join_page = JoinPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.regex_locator = RegexStrings
        if self.nav_page.is_cc_displayed():
            self.nav_page.click_got_it_on_cc()
        yield
        # mainHandle = self.driver.window_handles[0]
        # for handle in self.driver.window_handles:
        #     if (handle != mainHandle):
        #         self.driver.switch_to.window(handle)
        #         self.driver.close()
        self.nav_page.get_body().send_keys(Keys.CONTROL + 'w')
        # self.driver.switch_to.window(mainHandle)
        self.driver.refresh()

    @pytest.mark.run
    def test_valid_reset_email(self):
        self.join_page.submit_forgot_password_form(email="test05@historyca.info", type="reset")
        time.sleep(4)
        self.assertTrue(self.join_page.get_email_is_sent_success_msg().is_displayed(), "Confirm message is not shown")
        time.sleep(4)

    @pytest.mark.run
    def test_incorrect_reset_email(self):
        self.join_page.submit_forgot_password_form(email="test05", type="reset")
        self.assertEqual(len(self.join_page.get_error_msg("invalidEmail")), 1, "Error message is not shown")
        self.join_page.close_forgot_password_form()

    @pytest.mark.run
    def test_empty_reset_email(self):
        self.join_page.submit_forgot_password_form(email="", type="reset")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1, "Error message is not shown")

    @pytest.mark.run
    def test_max_size_reset_email(self):
        self.join_page.submit_forgot_password_form(email="t" * 244 + "@gmail.com", type="reset")
        self.assertTrue(self.join_page.get_email_is_sent_success_msg().is_displayed(), "Confirm message is not shown")

    @pytest.mark.run
    def test_long_size_reset_email(self):
        self.join_page.submit_forgot_password_form(email="t" * 245 + "@gmail.com", type="reset")
        self.assertEqual(len(self.join_page.get_error_msg("size")), 1, "Error message is not shown")

    @pytest.mark.run
    def test_both_reset_fields_are_empty(self):
        self.join_page.submit_forgot_password_form(email="testqweeco001@gmail.com", type="reset")
        self.join_page.follow_the_link('testqweeco001@gmail.com', self.regex_locator.RESET_PASSWORD_URL)
        self.join_page.submit_reset_form()
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 2, "Error messages are not shown")

    @pytest.mark.run
    def test_new_password_is_empty(self):
        self.join_page.submit_forgot_password_form(email="testqweeco001@gmail.com", type="reset")
        self.join_page.follow_the_link('testqweeco001@gmail.com', self.regex_locator.RESET_PASSWORD_URL)
        self.join_page.submit_reset_form(repeat_password="2")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1, "Error message is not shown")

    @pytest.mark.run
    def test_repeat_password_is_empty(self):
        self.join_page.submit_forgot_password_form(email="testqweeco001@gmail.com", type="reset")
        self.join_page.follow_the_link('testqweeco001@gmail.com', self.regex_locator.RESET_PASSWORD_URL)
        self.join_page.submit_reset_form(new_password="2")
        self.assertEqual(len(self.join_page.get_error_msg("empty")), 1, "Error message is not shown")

    @pytest.mark.run
    def test_passwords_dont_match(self):
        self.join_page.submit_forgot_password_form(email="testqweeco001@gmail.com", type="reset")
        self.join_page.follow_the_link('testqweeco001@gmail.com', self.regex_locator.RESET_PASSWORD_URL)
        self.join_page.submit_reset_form("1", "2")
        self.assertTrue(self.join_page.get_passwords_dont_match_error().is_displayed(), "Error message is not shown")

    @pytest.mark.run
    def test_password_restoration(self):
        self.join_page.submit_forgot_password_form(email="testqweeco001@gmail.com", type="reset")
        self.join_page.follow_the_link('testqweeco001@gmail.com', self.regex_locator.RESET_PASSWORD_URL)
        self.join_page.submit_reset_form("3", "3")
        self.assertTrue(self.join_page.get_login_email().is_displayed(), "Login form is not shown")
