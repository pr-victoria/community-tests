import unittest
import unittest

import pytest

from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class SignUpTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.join_page = JoinPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        yield
        self.join_page.driver.refresh()

    @pytest.mark.first
    def test_hideTheCookie(self):
        self.join_page.applyCookie()

    @pytest.mark.run
    def test_AllEmpty(self):
        self.join_page.submitSignUpForm(type="signup")
        self.assertEqual(len(self.join_page.getErrorMsg("empty")),5, "Confirm message is not shown")