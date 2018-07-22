import time
import unittest
import pytest
from pages.home.login_page import LoginPage
from pages.home.navigation_on_page import NavigationOnPage

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class LoginTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self, oneTimeSetUp):
        self.lp = LoginPage(self.driver)
        self.np = NavigationOnPage(self.driver)

    @pytest.mark.run(order=2)
    def test_validLogin(self):
        self.lp.validateLogin("test03@historyca.info", "1234")
        result = self.lp.verifySuccessfulLogin()
        assert result == True
        self.lp.logout()

    @pytest.mark.run(order=1)
    def test_invalidEmail(self):
        self.lp.validateLogin(password="1234")
        result2 = self.lp.verifyFailedLogin()
        assert result2 == True