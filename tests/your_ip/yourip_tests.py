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
    # def test_valid_family_title(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.enterFamilyTitle(title="Auto family title")
    #     self.yourip_page.clickSaveTitleBtn()
    #     time.sleep(3)
    #     self.assertEqual(len(self.yourip_page.getEditTitleBTNS()), 0, "Buttons didn't disappear")
    #
    # @pytest.mark.first
    # def test_invalid_size_family_title(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.enterFamilyTitle(title="A"*1025)
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.assertEqual(len(self.join_page.getErrorMsg("size")), 1, "Error message is not displayed")
    #
    # @pytest.mark.run
    # def test_max_size_family_title(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.enterFamilyTitle(title="A"*1024)
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.assertEqual(len(self.yourip_page.getEditTitleBTNS()), 0, "Buttons didn't disappear")
    #
    # @pytest.mark.run
    # def test_empty_family_title(self):
    #     self.yourip_page.create_family()
    #     self.yourip_page.enter_family_title(title="")
    #     self.yourip_page.click_save_title_btn()
    #     self.assertEqual(len(self.join_page.get_error_msg("empty")), 1, "Error message is not displayed")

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
    # def test_valid_task_creating(self):
    #     self.yourip_page.create_family()
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     tasks_qty = len(self.yourip_page.get_task_title())
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     self.yourip_page.enter_task_title('Auto title')
    #     current_qty = len(self.yourip_page.get_task_title())
    #     assert 'Auto title' == self.yourip_page.get_task_title()[0].text
    #     assert current_qty == tasks_qty + 1

    # @pytest.mark.run
    # def test_task_title_empty_validation(self):
    #     self.yourip_page.create_family()
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     title = self.yourip_page.get_editable_task_title()[0].text
    #     self.yourip_page.enter_task_title(' ')
    #     assert title == self.yourip_page.get_task_title()[0].text

    # @pytest.mark.run
    # def test_task_invalid_size_validation(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.yourip_page.addNewJurisdiction('All countries')
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     title = self.yourip_page.get_editable_task_title()[0].text
    #     self.yourip_page.enter_task_title('T' * 1025)
    #     self.assertEqual(len(self.join_page.getErrorMsg("size")), 1, "Error message is not displayed")

    # @pytest.mark.run
    # def test_task_max_size_validation(self):
    #     self.yourip_page.createFamily()
    #     self.yourip_page.clickSaveTitleBtn()
    #     self.yourip_page.addNewJurisdiction('All countries')
    #     self.yourip_page.saveJurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     self.yourip_page.enter_task_title('T' * 1024)
    #     self.assertEqual(len(self.join_page.getErrorMsg('size')),1)

    # @pytest.mark.run
    # def test_valid_attorney_price(self):
    #     self.yourip_page.create_family('New Patent')
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     self.yourip_page.change_exist_att_price(100500)
    #     assert self.yourip_page.get_existing_att_price()[0].text == '100,500'

    # @pytest.mark.run
    # def test_invalid_empty_attorney_price(self):
    #     self.yourip_page.create_family('New Patent')
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     self.yourip_page.change_exist_att_price()
    #     assert self.yourip_page.get_existing_att_price()[0].text == '0'

    # @pytest.mark.run
    # def test_invalid_string_attorney_price(self):
    #     self.yourip_page.create_family('New Patent')
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     self.yourip_page.change_exist_att_price('text')
    #     assert self.yourip_page.get_existing_att_price()[0].text == '0'

    # @pytest.mark.run
    # def test_valid_pekama_price(self):
    #     self.yourip_page.create_family('New Patent')
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
    #     self.yourip_page.change_pekama_price(400)
    #     assert self.yourip_page.get_pekama_price()[0].text == '400'
    #     assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two + 400

    # @pytest.mark.run
    # def test_invalid_empty_pekama_price(self):
    #     self.yourip_page.create_family('New Patent')
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
    #     self.yourip_page.change_pekama_price()
    #     assert self.yourip_page.get_pekama_price()[0].text == '0'
    #     assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two

    # @pytest.mark.run
    # def test_invalid_string_pekama_price(self):
    #     self.yourip_page.create_family('New Patent')
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
    #     self.yourip_page.change_pekama_price('text')
    #     assert self.yourip_page.get_pekama_price()[0].text == '0'
    #     assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two

    # @pytest.mark.run
    # def test_invalid_negative_pekama_price(self):
    #     self.yourip_page.create_family('New Patent')
    #     self.yourip_page.click_save_title_btn()
    #     self.yourip_page.add_new_jurisdiction('All countries')
    #     self.yourip_page.save_jurisdiction()
    #     time.sleep(3)
    #     self.yourip_page.click_member_checkbox()
    #     time.sleep(3)
    #     self.yourip_page.click_task_btn()
    #     time.sleep(3)
    #     current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
    #     self.yourip_page.change_pekama_price(-400)
    #     assert self.yourip_page.get_pekama_price()[0].text == '0'
    #     assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two

    # @pytest.mark.run
    # def test_valid_multiplier(self):