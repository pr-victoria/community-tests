import unittest
import pytest
import time
from selenium import webdriver

from pages.join.join_page import JoinPage
from pages.your_ip.yourip_page import YourIPPage
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.join.locators import RegexStrings

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class YourIpTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.yourip_page = YourIPPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.search_page = SearchPage(self.driver)
        yield
        time.sleep(3)
        self.join_page.driver.refresh()

    @pytest.mark.first
    def test_hideTheCookie(self):
        self.join_page.applyCookie()

    # @pytest.mark.run
    # def test_passTheTour(self):
    #     self.join_page.submitLogin(email="mujiban@bit-degree.com", type="login", password="1")
    #     self.yourip_page.clickFindAllLink()
    #     self.yourip_page.passTheTour()
    #     self.assertTrue(self.yourip_page.isActiveStepClosed(), "Element is not closed %r" % self.yourip_page.isActiveStepClosed())
    #     self.assertTrue("Saved" in (self.search_page.getSaveToMyIP().text))

    @pytest.mark.run
    def test_familyCreation(self):
        self.join_page.submitLogin(email="mujiban@bit-degree.com", type="login", password="1")
        self.yourip_page.createFamily()
