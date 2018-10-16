import unittest
import pytest

# from pages.base_page import BasePage
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class LoginTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)
        if self.nav_page.is_cc_displayed():
            self.nav_page.click_got_it_on_cc()
        yield
        if self.nav_page.is_logged_in():
            self.join_page.logout()
        else:
            self.driver.refresh()

    # @pytest.mark.run
    # def test_valid_login(self):
    #     self.join_page.submit_login("test03@historyca.info", "login", "1234")
    #     self.assertTrue(self.nav_page.get_yourip_icon().is_displayed(), "Element is not found")
    #
    # @pytest.mark.run
    # def test_empty_email(self):
    #     self.join_page.submit_login(type="login", password="1234")
    #     self.assertTrue(len(self.join_page.get_error_msg("empty")) == 1, "Quantity is not 1")
    #
    # @pytest.mark.run
    # def test_empty_password(self):
    #     self.join_page.submit_login(email="test03@historyca.info", type="login")
    #     self.assertTrue(len(self.join_page.get_error_msg("empty")) == 1, "Quantity is not 1")
    #
    # @pytest.mark.run
    # def test_both_empty(self):
    #     self.join_page.submit_login(type="login")
    #     self.assertTrue(len(self.join_page.get_error_msg("empty")) == 2, "Quantity is not 2")
    #
    # @pytest.mark.run
    # def test_invalid_email(self):
    #     self.join_page.submit_login(type="login", email="1234")
    #     self.assertTrue(len(self.join_page.get_error_msg("invalidEmail")) == 1, "Quantity is not 1")
    #
    # @pytest.mark.run
    # def test_invalid_password(self):
    #     self.join_page.submit_login(email="test03@historyca.info", type="login", password="1")
    #     self.assertTrue(self.join_page.get_error_msg("invalidPas"), "Element is not found")
    #
    # @pytest.mark.run
    # def test_invalid_password_size(self):
    #     self.join_page.submit_login(email="test03@historyca.info", type="login", password="1" * 101)
    #     self.assertTrue(len(self.join_page.get_error_msg("size")) == 1, "Quantity is not 1")

    @pytest.mark.skip
    def test_invalid_email_size(self):
        self.join_page.submit_login(email="t"*91+"@gmail.com", type="login", password="")
        self.assertTrue(len(self.join_page.get_error_msg("size")) == 1, "Quantity is not 1")
