import unittest
import unittest
from contextlib import contextmanager

import pytest
import time
from selenium import webdriver
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.join.locators import RegexStrings

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class SignUpTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.join_page = JoinPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.regex_locator = RegexStrings
        yield
        mainHandle = self.driver.window_handles[0]
        for handle in self.driver.window_handles:
            if (handle !=  mainHandle):
                self.driver.switch_to.window(handle)
                self.driver.close()
        self.driver.switch_to.window(mainHandle)
        self.join_page.driver.refresh()

    # @pytest.mark.first
    # def test_hideTheCookie(self):
    #     self.join_page.applyCookie()
    #
    # @pytest.mark.run
    # def test_AllEmpty(self):
    #     self.join_page.submitSignUpForm(type="signup")
    #     self.assertEqual(len(self.join_page.getErrorMsg("empty")),5, "Confirm message is not shown")
    #
    # @pytest.mark.run
    # def test_valid(self):
    #     self.join_page.submitSignUpForm(firstName="First", lastName="Last", company="Company",
    #                                     email="test0123@test.com", type="signup", password="1")
    #     self.assertTrue(self.join_page.getSignUpSuccessMsg().is_displayed())
    #
    # @pytest.mark.run
    # def test_firstEmpty(self):
    #     self.join_page.submitSignUpForm(lastName="Last", company="Company", email="test0123@test.com",
    #                                     type="signup", password="1")
    #     self.assertEqual(len(self.join_page.getErrorMsg("empty")),1,
    #                      "Wrong qty or Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_lastEmpty(self):
    #     self.join_page.submitSignUpForm(firstName="First", company="Company", email="test0123@test.com",
    #                                     type="signup", password="1")
    #     self.assertEqual(len(self.join_page.getErrorMsg("empty")), 1,
    #                      "Wrong qty or Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_companyEmpty(self):
    #     self.join_page.submitSignUpForm(firstName="First", lastName="Last", email="test0123@test.com",
    #                                     type="signup", password="1")
    #     self.assertEqual(len(self.join_page.getErrorMsg("empty")), 1,
    #                      "Wrong qty or Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_emailEmpty(self):
    #     self.join_page.submitSignUpForm(firstName="First", lastName="Last", company="Company",
    #                                     type="signup", password="1")
    #     self.assertEqual(len(self.join_page.getErrorMsg("empty")), 1,
    #                      "Wrong qty or Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_passwordEmpty(self):
    #     self.join_page.submitSignUpForm(firstName="First", lastName="Last", company="Company",
    #                                     email="test0123@test.com", type="signup")
    #     self.assertEqual(len(self.join_page.getErrorMsg("empty")), 1,
    #                      "Wrong qty or Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_maxValueField(self):
    #     self.join_page.submitSignUpForm(firstName="A"*101, lastName="B"*101, company="C"*101,
    #                                     email="t"*91+"@gmail.com", type="signup", password="1"*101)
    #     self.assertEqual(len(self.join_page.getErrorMsg("size")), 5,
    #                      "Wrong qty or Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_invalidEmail(self):
    #     self.join_page.submitSignUpForm(firstName="A" * 100, lastName="B" * 100, company="C" * 100,
    #                                     email="testgmail.com", type="signup", password="1" * 100)
    #     self.assertEqual(len(self.join_page.getErrorMsg("invalidEmail")), 1,
    #                      "Wrong qty or Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_existingEmail(self):
    #     self.join_page.submitSignUpForm(firstName="First", lastName="Last", company="Company",
    #                                     email="test03@historyca.info", type="signup", password="1")
    #     self.assertTrue(self.join_page.getErrorMsg("existEmail").is_displayed(),
    #                      "Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_TOU_modal(self):
    #     self.join_page.openTOUwindow()
    #     self.assertTrue(self.join_page.getTermsBlock().is_displayed(),
    #                     'The element is not found. ')
    #
    # @pytest.mark.last
    # def test_buttonDisabled(self):
    #     self.join_page.clickSignLink()
    #     self.assertFalse(self.join_page.validateButtonState(), "SignUp button state is wrong")

    @pytest.mark.run
    def test_emailConfirmation(self):
        self.join_page.submitSignUpForm(firstName="autotest", lastName="checking", company="automation",
                                        email="testqweeco007@gmail.com", type="signup", password="1")
        self.join_page.followTheLink(username="testqweeco007@gmail.com", regex_url=self.regex_locator.CONFIRM_EMAIL_URL)
        self.assertTrue(self.join_page.getLoginEmail().is_displayed(), "Login form is not shown")

