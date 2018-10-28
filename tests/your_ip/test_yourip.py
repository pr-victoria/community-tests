import pytest
import time
from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys

from pages.join.join_page import JoinPage
from pages.your_ip.yourip_page import YourIPPage
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.join.locators import RegexStrings

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class TestYourIP:

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.yourip_locator = YourIPLocators
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        yield
        self.driver.refresh()

    @pytest.mark.skip
    def test_passTheTour(self):
        self.join_page.submit_login(email="mujiban@bit-degree.com", type="login", password="1")
        self.yourip_page.click_find_all_link()
        self.yourip_page.pass_the_tour()
        assert len(self.yourip_page.get_active_step()) == 0, "The element is still displayed"
        # self.assertTrue(self.yourip_page.isActiveStepClosed(), "Element is not closed %r" % self.yourip_page.isActiveStepClosed())
        # self.assertTrue("Saved" in (self.search_page.getSaveToMyIP().text))

    @pytest.mark.skip
    def test_family_creation(self):
        self.yourip_page.create_family("New Patent")
        assert len(self.yourip_page.get_editable_title()) == 1, "There's no editable title"

    @pytest.mark.skip
    def test_valid_family_title(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.enter_family_title(title="Auto family title")
        self.yourip_page.click_save_title_btn()
        time.sleep(3)
        assert len(self.yourip_page.get_edit_title_btns()) == 0, "Buttons didn't disappear"

    @pytest.mark.skip
    def test_invalid_size_family_title(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.enter_family_title(title="A"*1025)
        self.yourip_page.click_save_title_btn()
        assert len(self.join_page.get_error_msg("size")) == 1, "Error message is not displayed"

    @pytest.mark.skip
    def test_max_size_family_title(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.enter_family_title(title="A"*1024)
        self.yourip_page.click_save_title_btn()
        assert len(self.yourip_page.get_edit_title_btns()) == 0, "Buttons didn't disappear"

    @pytest.mark.skip
    def test_empty_family_title(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.enter_family_title(title="")
        self.yourip_page.click_save_title_btn()
        assert len(self.join_page.get_error_msg("empty")) == 1, "Error message is not displayed"

    @pytest.mark.skip
    def test_member_creation(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        members_qty = len(self.yourip_page.get_all_family_members())
        self.yourip_page.add_new_jurisdiction('Algeria')
        self.yourip_page.save_jurisdiction()
        time.sleep(2)
        current_qty = len(self.yourip_page.get_all_family_members())
        assert current_qty == members_qty + 1, "Quantity is not the same"

    @pytest.mark.skip
    def test_EP_Validate(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('European Patent Office')
        self.yourip_page.save_jurisdiction()
        time.sleep(5)
        self.yourip_page.click_validate_btn()
        self.yourip_page.save_jurisdiction()
        time.sleep(5)
        assert self.yourip_page.is_member_in_family('European Patent Office')
        assert self.yourip_page.is_member_in_family('Validaion of EP')

    @pytest.mark.skip
    def test_PCT_Nationalise(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('Patent Cooperation Treaty')
        self.yourip_page.save_jurisdiction()
        time.sleep(5)
        self.yourip_page.click_nationalise_btn()
        self.yourip_page.save_jurisdiction()
        time.sleep(5)
        assert self.yourip_page.is_member_in_family('Patent Cooperation Treaty')
        assert self.yourip_page.is_member_in_family('National Phase')

    @pytest.mark.skip
    def test_valid_task_creating(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        tasks_qty = len(self.yourip_page.get_task_title())
        self.yourip_page.click_task_btn()
        time.sleep(3)
        self.yourip_page.enter_task_title('Auto title')
        current_qty = len(self.yourip_page.get_task_title())
        assert 'Auto title' == self.yourip_page.get_task_title()[0].text
        assert current_qty == tasks_qty + 1

    @pytest.mark.skip
    def test_task_title_empty_validation(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        title = self.yourip_page.get_editable_task_title()[0].text
        self.yourip_page.enter_task_title(' ')
        assert title == self.yourip_page.get_task_title()[0].text

    @pytest.mark.skip
    def test_task_invalid_size_validation(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        title = self.yourip_page.get_editable_task_title()[0].text
        self.yourip_page.enter_task_title('T' * 1025)
        assert len(self.join_page.get_error_msg("size")) == 1, "Error message is not displayed"

    @pytest.mark.skip
    def test_task_max_size_validation(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        self.yourip_page.enter_task_title('T' * 1024)
        assert len(self.join_page.get_error_msg('size')) == 1

    @pytest.mark.skip
    def test_valid_attorney_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        self.yourip_page.change_exist_att_price(100500)
        assert self.yourip_page.get_existing_att_price()[0].text == '100,500'

    @pytest.mark.skip
    def test_invalid_empty_attorney_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        self.yourip_page.change_exist_att_price()
        assert self.yourip_page.get_existing_att_price()[0].text == '0'

    @pytest.mark.skip
    def test_invalid_string_attorney_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        self.yourip_page.change_exist_att_price('text')
        assert self.yourip_page.get_existing_att_price()[0].text == '0'

    @pytest.mark.skip
    def test_valid_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price(400)
        assert self.yourip_page.get_pekama_price()[0].text == '400'
        assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two + 400

    @pytest.mark.skip
    def test_invalid_empty_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price()
        assert self.yourip_page.get_pekama_price()[0].text == '0'
        assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two

    @pytest.mark.skip
    def test_invalid_string_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price('text')
        assert self.yourip_page.get_pekama_price()[0].text == '0'
        assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two

    @pytest.mark.skip
    def test_invalid_negative_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price(-400)
        assert self.yourip_page.get_pekama_price()[0].text == '0'
        assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two

    @pytest.mark.skip
    def test_task_toggle_yes(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        current_budget_one = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_one().text)
        self.yourip_page.change_pekama_price(400)
        self.yourip_page.click_yes_toggle()
        assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_one().text) == current_budget_one + 400

    @pytest.mark.skip
    def test_task_toggle_no(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        self.yourip_page.change_pekama_price(400)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.click_no_toggle()
        assert self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text) == current_budget_two - 400

    @pytest.mark.skip
    def test_valid_multiplier(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        self.yourip_page.click_member_checkbox()
        time.sleep(3)
        self.yourip_page.click_task_btn()
        time.sleep(3)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.ENTER)
        self.yourip_page.click_task_multiplier()
        self.yourip_page.enter_multiplier_input(10)
        self.yourip_page.click_change_btn()
        assert self.yourip_page.get_task_multiplier()[0].text == '(10)'

    @pytest.mark.skip
    def test_delete_family(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        # time.sleep(3)
        curr_num = len(self.yourip_page.get_families())
        print('init num= ', curr_num)
        self.yourip_page.click_family_menu_btn()
        self.yourip_page.click_family_menu_item("Delete entire family")
        time.sleep(5)
        print('cur num= ', len(self.yourip_page.get_families()))
        assert len(self.yourip_page.get_families()) == (curr_num - 1)

    @pytest.mark.skip
    def test_hide_unbudgeted_member(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        curr_num = len(self.yourip_page.get_hidden_members())
        self.yourip_page.click_family_menu_btn()
        self.yourip_page.click_family_menu_item("Hide unbudgeted work")
        time.sleep(5)
        assert len(self.yourip_page.get_hidden_members()) == (curr_num + 1)

    @pytest.mark.skip
    def test_show_unbudgeted_member(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        curr_num = len(self.yourip_page.get_hidden_members())
        self.yourip_page.click_family_menu_btn()
        self.yourip_page.click_family_menu_item("Hide unbudgeted work")
        time.sleep(1)
        self.yourip_page.click_family_menu_btn()
        self.yourip_page.click_family_menu_item("Show unbudgeted work")
        time.sleep(5)
        assert len(self.yourip_page.get_hidden_members()) == (curr_num)

    @pytest.mark.skip
    def test_delete_member(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(3)
        curr_num = len(self.yourip_page.get_all_family_members())
        print('init num= ', curr_num)
        self.yourip_page.click_member_menu_btn()
        self.yourip_page.click_member_menu_item('Delete case')
        self.yourip_page.click_yes_btn()
        time.sleep(1.5)
        print('cur num= ', len(self.yourip_page.get_all_family_members()))
        assert len(self.yourip_page.get_all_family_members()) == (curr_num - 1)

    #TODO: delete member with an active enquiry
    #TODO: delete member with an inactive enquiry
    #TODO: delete family with an active enquiry

    @pytest.mark.skip
    def test_hide_discarded_tasks(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(2)
        self.yourip_page.click_member_checkbox()
        time.sleep(1)
        self.yourip_page.click_task_btn()
        time.sleep(2)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.ENTER)
        tasks_qty = len(self.yourip_page.get_task_title())
        self.yourip_page.click_no_toggle()
        self.yourip_page.click_member_menu_btn()
        self.yourip_page.click_member_menu_item('Hide discarded')
        assert len(self.yourip_page.get_task_title()) == tasks_qty - 1

    @pytest.mark.skip
    def test_show_discarded_tasks(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(2)
        self.yourip_page.click_member_checkbox()
        time.sleep(1)
        self.yourip_page.click_task_btn()
        time.sleep(2)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.ENTER)
        tasks_qty = len(self.yourip_page.get_task_title())
        self.yourip_page.click_no_toggle()
        self.yourip_page.click_member_menu_btn()
        self.yourip_page.click_member_menu_item('Hide discarded')
        self.yourip_page.click_member_menu_btn()
        self.yourip_page.click_member_menu_item('Show discarded')
        assert len(self.yourip_page.get_task_title()) == tasks_qty

    @pytest.mark.skip
    def test_set_deadline_today(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(2)
        self.yourip_page.click_member_checkbox()
        time.sleep(1)
        self.yourip_page.click_task_btn()
        time.sleep(2)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.ENTER)
        self.yourip_page.click_task_deadline()
        date = self.yourip_page.get_deadline_today().text
        print(self.yourip_page.get_deadline_today())
        self.yourip_page.click_deadline_today()
        time.sleep(3)
        assert date in self.yourip_page.get_task_deadline().text

    @pytest.mark.skip
    def test_set_deadline_tomorrow(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(2)
        self.yourip_page.click_member_checkbox()
        time.sleep(1)
        self.yourip_page.click_task_btn()
        time.sleep(2)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.ENTER)
        self.yourip_page.click_task_deadline()
        date = self.yourip_page.get_custom_date(1).text
        self.yourip_page.click_custom_date(1)
        assert date in self.yourip_page.get_task_deadline().text

    @pytest.mark.run
    def test_set_deadline_yesterday(self):
        self.yourip_page.create_family("New Patent")
        self.yourip_page.click_save_title_btn()
        self.yourip_page.add_new_jurisdiction('All countries')
        self.yourip_page.save_jurisdiction()
        time.sleep(2)
        self.yourip_page.click_member_checkbox()
        time.sleep(1)
        self.yourip_page.click_task_btn()
        time.sleep(2)
        self.driver.find_element_by_tag_name('body').send_keys(Keys.ENTER)
        self.yourip_page.click_task_deadline()
        current_qty = len(self.yourip_page.get_task_title())
        self.yourip_page.click_custom_date(-1)
        assert len(self.yourip_page.get_task_title()) == current_qty - 1