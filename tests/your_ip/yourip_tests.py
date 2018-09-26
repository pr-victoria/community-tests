import unittest
import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

from pages.join.join_page import JoinPage
from pages.your_ip.yourip_page import YourIPPage
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.join.locators import RegexStrings

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class YourIpTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.yourip_locator = YourIPLocators
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        if not self.nav_page.is_logged_in():
            self.join_page.submit_login(email="test03@historyca.info", type="login", password="1234")
        if self.nav_page.is_cc_displayed():
            self.nav_page.click_got_it_on_cc()
        yield
        self.driver.refresh()


    # @pytest.mark.skip
    # def test_passTheTour(self):
    #     self.join_page.submitLogin(email="mujiban@bit-degree.com", type="login", password="1")
    #     self.yourip_page.clickFindAllLink()
    #     self.yourip_page.passTheTour()
    #     self.assertEqual(len(self.yourip_page.getActiveStep()),0, "The element is still displayed")
    #     # self.assertTrue(self.yourip_page.isActiveStepClosed(), "Element is not closed %r" % self.yourip_page.isActiveStepClosed())
    #     # self.assertTrue("Saved" in (self.search_page.getSaveToMyIP().text))
    #
    # @pytest.mark.skip
    # def test_family_creation(self):
    #     self.yourip_page.createFamily()
    #     self.assertEqual(len(self.yourip_page.getEditableTitle()), 1, "There's no editable title" )
    #
    # @pytest.mark.run
    # def test_member_creation(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.clickSaveTitleBtn()
    #     members_qty = len(self.yourip_page.get_all_family_members())
    #     self.yourip_page.addNewJurisdiction('Algeria')
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(2)
    #     current_qty = len(self.yourip_page.get_all_family_members())
    #     self.assertEqual(current_qty, members_qty + 1, "Quantity is not the same: %r" % current_qty)

    # @pytest.mark.run
    # def test_EP_Validate(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.yourip_page.addNewJurisdiction('European Patent Office')
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(5)
    #     self.yourip_page.click_validate_btn()
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(5)
    #     self.assertTrue(self.yourip_page.is_member_in_family('European Patent Office'))
    #     self.assertTrue(self.yourip_page.is_member_in_family('Validaion of EP'))

    # @pytest.mark.run
    # def test_PCT_Nationalise(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.yourip_page.addNewJurisdiction('Patent Cooperation Treaty')
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(5)
    #     self.yourip_page.click_nationalise_btn()
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(5)
    #     self.assertTrue(self.yourip_page.is_member_in_family('Patent Cooperation Treaty'))
    #     self.assertTrue(self.yourip_page.is_member_in_family('National Phase'))

    # @pytest.mark.run
    # def test_validFamilyTitle(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.enterFamilyTitle(title="Auto family title")
    #     self.yourip_page.clickSaveTitleBtn()
    #     time.sleep(3)
    #     self.assertEqual(len(self.yourip_page.getEditTitleBTNS()), 0, "Buttons didn't disappear")
    #
    # @pytest.mark.first
    # def test_invalidSizeFamilyTitle(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.enterFamilyTitle(title="A"*1025)
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.assertEqual(len(self.join_page.getErrorMsg("size")), 1, "Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_maxSizeFamilyTitle(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.enterFamilyTitle(title="A"*1024)
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.assertEqual(len(self.yourip_page.getEditTitleBTNS()), 0, "Buttons didn't disappear")
    #
    # @pytest.mark.run
    # def test_emptyFamilyTitle(self):
    #     self.yourip_page.create_family()
    #     self.yourip_page.enter_family_title(title="")
    #     self.yourip_page.click_save_title_btn()
    #     self.assertEqual(len(self.join_page.get_error_msg("empty")), 1, "Error message is not displayed")

    # @pytest.mark.run
    # def test_task_creating(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.yourip_page.addNewJurisdiction('All countries')
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     self.assertEqual(len(self.yourip_page.get_editable_title()),1, "Task is not added.")

    # @pytest.mark.run
    # def test_task_creating(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.yourip_page.addNewJurisdiction('All countries')
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     self.yourip_page.enter_task_title('a'*1025)
    #     self.assertEqual(len(self.join_page.getErrorMsg('size')),1)

    @pytest.mark.run
    def test_task_creating(self):
        self.yourip_page.create_family()
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        title = self.yourip_page.get_editable_task_title()[0].text
        # self.nav_page.get_body().send_keys(Keys.ENTER)
        # self.yourip_page.enter_task_title()
        # title = self.yourip_page.get_task_title()[0].text
        self.yourip_page.enter_task_title(' ')
        assert title == self.yourip_page.get_task_title()[0].text
