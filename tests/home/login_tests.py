import time
import unittest
import pytest
from pages.home.login_page import LoginPage
from pages.home.navigation_on_page import NavigationOnPage

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class LoginTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.lp = LoginPage(self.driver)
        self.np = NavigationOnPage(self.driver)

    @pytest.mark.last
    def test_validLogin(self):
        self.lp.validateLogin("test03@historyca.info", "1234")
        result = self.lp.verifySuccessfulLogin()
        assert result == True
        self.lp.logout()

    @pytest.mark.run
    def test_emptyEmail(self):
        self.lp.validateLogin(password="1234")
        result = self.lp.verifyFailedLogin()
        assert result == True

    @pytest.mark.run
    def test_emptyPassword(self):
        self.lp.validateLogin(email="test03@historyca.info")
        result = self.lp.verifyFailedLogin()
        assert result == True

    @pytest.mark.run
    def test_bothEmpty(self):
        self.lp.validateLogin()
        result = self.lp.getErrorMsg()
        assert len(result) == 2

