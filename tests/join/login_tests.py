import unittest
import pytest

# from pages.base_page import BasePage
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class LoginTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        # self.page = BasePage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        # self.join_page.hideTheCookie()
        yield
        self.driver.refresh()

    @pytest.mark.first
    def test_hideTheCookie(self):
        self.join_page.hideTheCookie()

    @pytest.mark.last
    def test_validLogin(self):
        self.join_page.submitLogin("test03@historyca.info", "login", "1234")
        self.assertTrue(self.nav_page.getYourIpIcon().is_displayed(), "Element is not found")

    # @pytest.mark.run
    # def test_emptyEmail(self):
    #     self.join_page.submitLogin(type="login", password="1234")
    #     self.assertTrue(len(self.join_page.getErrorMsg("empty")) == 1, "Quantity is not 1")
    #
    # @pytest.mark.run
    # def test_emptyPassword(self):
    #     self.join_page.submitLogin(email="test03@historyca.info", type="login")
    #     self.assertTrue(len(self.join_page.getErrorMsg("empty")) == 1, "Quantity is not 1")
    #
    # @pytest.mark.run
    # def test_bothEmpty(self):
    #     self.join_page.submitLogin(type="login")
    #     self.assertTrue(len(self.join_page.getErrorMsg("empty")) == 2, "Quantity is not 2")
    # #
    # @pytest.mark.run
    # def test_invalidEmail(self):
    #     self.join_page.submitLogin(type="login", email="1234")
    #     self.assertTrue(len(self.join_page.getErrorMsg("invalidEmail")) == 1, "Quantity is not 1")
    #
    # @pytest.mark.run
    # def test_invalidPassword(self):
    #     self.join_page.submitLogin(email="test03@historyca.info", type="login", password="1")
    #     self.assertTrue(self.join_page.getErrorMsg("invalidPas"), "Element is not found")
    #
    # @pytest.mark.run
    # def test_invalidFieldSize(self):
    #     self.join_page.submitLogin(email="test03@historyca.info", type="login", password="1" * 101)
    #     self.assertTrue(len(self.join_page.getErrorMsg("size")) == 1, "Quantity is not 1")

