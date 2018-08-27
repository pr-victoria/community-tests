import unittest
import pytest

from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class RestoreTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.join_page = JoinPage(self.driver)
        self.np = NavigationOnPage(self.driver)
        yield
        self.join_page.driver.refresh()

    # @pytest.mark.run
    # def test_validResetEmail(self):
    #     self.join_page.submitForgotPassForm(email="test05@historyca.info", type="reset")
    #     self.assertTrue(self.join_page.getEmailSentSuccessMsg().is_displayed(), "Confirm message is not shown")
    #
    # @pytest.mark.run
    # def test_incorrectResetEmail(self):
    #     self.join_page.submitForgotPassForm(email="test05", type="reset")
    #     self.assertEqual(len(self.join_page.getErrorMsg("invalidEmail")),1, "Error message is not shown")
    #     self.join_page.closeForgotPassForm()
    #
    # @pytest.mark.run
    # def test_emptyResetEmail(self):
    #     self.join_page.submitForgotPassForm(email="", type="reset")
    #     self.assertEqual(len(self.join_page.getErrorMsg("empty")), 1, "Error message is not shown")
    #
    # @pytest.mark.run
    # def test_maxSizeResetEmail(self):
    #     self.join_page.submitForgotPassForm(email="t"*244 + "@gmail.com", type="reset")
    #     self.assertTrue(self.join_page.getEmailSentSuccessMsg().is_displayed(), "Confirm message is not shown")
    #
    # @pytest.mark.run
    # def test_longSizeResetEmail(self):
    #     self.join_page.submitForgotPassForm(email="t"*245 + "@gmail.com", type="reset")
    #     self.assertEqual(len(self.join_page.getErrorMsg("size")), 1, "Error message is not shown")

    @pytest.mark.run
    def test_bothResetFieldsAreEmpty(self):
        self.join_page.submitForgotPassForm(email="testqweeco001@gmail.com", type="reset")
        self.join_page.followTheLink()
        self.join_page.submitResetForm()
        self.assertEqual(len(self.join_page.getErrorMsg("empty")), 2, "Error messages are not shown")

    @pytest.mark.run
    def test_newPasswordIsEmpty(self):
        self.join_page.submitForgotPassForm(email="testqweeco001@gmail.com", type="reset")
        self.join_page.followTheLink()
        self.join_page.submitResetForm(repeat_password="2")
        self.assertEqual(len(self.join_page.getErrorMsg("empty")), 1, "Error message is not shown")

    @pytest.mark.run
    def test_repeatPasswordIsEmpty(self):
        self.join_page.submitForgotPassForm(email="testqweeco001@gmail.com", type="reset")
        self.join_page.followTheLink()
        self.join_page.submitResetForm(new_password="2")
        self.assertEqual(len(self.join_page.getErrorMsg("empty")), 1, "Error message is not shown")

    @pytest.mark.run
    def test_passwordsDontMatch(self):
        self.join_page.submitForgotPassForm(email="testqweeco001@gmail.com", type="reset")
        self.join_page.followTheLink()
        self.join_page.submitResetForm("1","2")
        self.assertTrue(self.join_page.getPasswordsDontMatchErr().is_displayed(), "Error message is not shown")

    @pytest.mark.run
    def test_passwordRestoration(self):
        self.join_page.submitForgotPassForm(email="testqweeco001@gmail.com", type="reset")
        self.join_page.followTheLink()
        self.join_page.submitResetForm("3","3")