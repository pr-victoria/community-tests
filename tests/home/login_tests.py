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
        self.lp.submitLogin("test03@historyca.info", "1234")
        result = self.lp.validateLogin()
        assert result == True
        self.lp.logout()

    @pytest.mark.run
    def test_emptyEmail(self):
        self.lp.submitLogin(password="1234")
        result = self.lp.validateLogin(error="empty", Qty=1)
        assert result == True

    @pytest.mark.run
    def test_emptyPassword(self):
        self.lp.submitLogin(email="test03@historyca.info")
        result = self.lp.validateLogin(error="empty", Qty=1)
        assert result == True

    @pytest.mark.run
    def test_bothEmpty(self):
        self.lp.submitLogin()
        result = self.lp.validateLogin(error="empty", Qty=2)
        assert result == True

    @pytest.mark.run
    def test_invalidEmail(self):
        self.lp.submitLogin(email="1234")
        result = self.lp.validateLogin(error="invalidEmail", Qty=1)
        assert result == True

    @pytest.mark.run
    def test_invalidPassword(self):
        self.lp.submitLogin(email="test03@historyca.info", password="1")
        result = self.lp.validateLogin(error="invalidPas", Qty=1)
        assert result == True

    @pytest.mark.run
    def test_invalidFieldSize(self):
        self.lp.submitLogin(email="test03@historyca.info", password="1"*101)
        result = self.lp.validateLogin(error="size", Qty=1)
        assert result == True
