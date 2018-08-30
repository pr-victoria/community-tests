import unittest
import pytest
import time
from selenium import webdriver
from pages.your_ip.yourip_page import YourIPPage
from pages.navigation_on_page import NavigationOnPage
from pages.join.locators import RegexStrings

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class SignUpTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.yourip_page = YourIPPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        yield
        self.join_page.driver.refresh()

    @pytest.mark.first
    def test_passTheTour(self):
        pass