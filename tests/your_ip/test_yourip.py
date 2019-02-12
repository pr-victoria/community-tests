import pytest
import time

from pages.join.join_page import JoinPage
from pages.todo.todo_page import ToDoPage
from pages.your_ip.yourip_page import YourIPPage
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.wizard.wizard_page import WizardPage
from pages.wizard.enquiry_page import EnquiryPage

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class TestYourIP:

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.yourip_locator = YourIPLocators
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.yourip_page = YourIPPage(self.driver)
        self.wizard_page = WizardPage(self.driver)
        self.enquiry_page = EnquiryPage(self.driver)
        self.todo_page = ToDoPage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        self.nav_page.navigate_to_your_ip()
        self.todo_page.click_show_tasks()
        yield
        self.driver.refresh()

    @pytest.mark.skip
    def test_pass_the_tour(self):
        self.join_page.submit_login_form(email="mujiban@bit-degree.com", type="login", password="1")
        self.yourip_page.click_find_all_link()
        self.yourip_page.pass_the_tour()
        assert len(self.yourip_page.get_active_step()) == 0, "The element is still displayed"

    @pytest.mark.run
    def test_valid_family_creation(self):
        self.yourip_page.create_family("New Patent")
        assert self.yourip_page.is_title_in_loaded_families(
            self.yourip_page.final_title), "There's no such title in loaded families"

    @pytest.mark.run
    def test_invalid_size_family_title(self):
        self.yourip_page.get_total_label()
        self.yourip_page.click_new_ip()
        self.yourip_page.click_new_ip_item('New Patent')
        self.yourip_page.get_save_title_btn()
        self.yourip_page.enter_title_manually(title="A"*1025)
        self.yourip_page.click_save_title_btn()
        assert len(self.join_page.get_error_msg("size")) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_max_size_family_title(self):
        self.yourip_page.get_total_label()
        self.yourip_page.click_new_ip()
        self.yourip_page.click_new_ip_item('New Patent')
        self.yourip_page.get_save_title_btn()
        self.yourip_page.enter_title_manually(title="A"*1024)
        self.yourip_page.click_save_title_btn()
        assert self.yourip_page.is_title_in_loaded_families(
            self.yourip_page.final_title), "There's no such title in loaded families"

    @pytest.mark.run
    def test_empty_family_title(self):
        self.yourip_page.get_total_label()
        self.yourip_page.click_new_ip()
        self.yourip_page.click_new_ip_item('New Patent')
        self.yourip_page.get_save_title_btn()
        self.yourip_page.enter_title_manually(title="")
        self.yourip_page.click_save_title_btn()
        assert len(self.join_page.get_error_msg("empty")) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_member_creation(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('Algeria')
        assert self.yourip_page.is_member_in_family('Algeria')

    @pytest.mark.run
    def test_ep_validate(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('European Patent Office')
        self.yourip_page.click_validate_btn()
        self.yourip_page.save_jurisdiction()
        assert self.yourip_page.is_member_in_family('Validation of EP')

    @pytest.mark.run
    def test_pct_nationalise(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('Patent Cooperation Treaty')
        self.yourip_page.click_nationalise_btn()
        self.yourip_page.save_jurisdiction()
        assert self.yourip_page.is_member_in_family('National Phase')

    @pytest.mark.run
    def test_valid_task_creating(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.click_member_checkbox()
        tasks_qty = len(self.yourip_page.get_task_title())
        self.yourip_page.click_task_btn()
        self.yourip_page.enter_task_title('Auto title')
        current_qty = len(self.yourip_page.get_task_title())
        assert 'Auto title' == self.yourip_page.get_task_title()[0].text
        assert current_qty == tasks_qty + 1

    @pytest.mark.run
    def test_task_title_empty_validation(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        title = self.yourip_page.get_editable_task_title()[0].text
        self.yourip_page.enter_task_title(' ')
        assert title == self.yourip_page.get_task_title()[0].text

    @pytest.mark.skip
    def test_task_invalid_size_validation(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        self.yourip_page.enter_task_title('T' * 1025)
        assert len(self.join_page.get_error_msg("size")) == 1, "Error message is not displayed"

    @pytest.mark.skip
    def test_task_max_size_validation(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        self.yourip_page.enter_task_title('T' * 1024)
        assert len(self.join_page.get_error_msg('size')) == 0

    @pytest.mark.run
    def test_valid_attorney_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        self.yourip_page.change_exist_att_price(100500)
        assert self.yourip_page.get_existing_att_price().text == '100,500'

    @pytest.mark.run
    def test_invalid_empty_attorney_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        self.yourip_page.change_exist_att_price()
        assert self.yourip_page.get_existing_att_price().text == '0'

    @pytest.mark.run
    def test_invalid_string_attorney_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        self.yourip_page.change_exist_att_price('text')
        assert self.yourip_page.get_existing_att_price().text == '0'

    @pytest.mark.run
    def test_valid_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price(400)
        assert self.yourip_page.get_pekama_price().text == '400'
        assert self.yourip_page.convert_to_clear_int(
            self.yourip_page.get_budget_filter_two().text) == current_budget_two + 400

    @pytest.mark.run
    def test_invalid_empty_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price()
        assert self.yourip_page.get_pekama_price().text == '0'
        assert self.yourip_page.convert_to_clear_int(
            self.yourip_page.get_budget_filter_two().text) == current_budget_two

    @pytest.mark.run
    def test_invalid_string_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price('text')
        assert self.yourip_page.get_pekama_price().text == '0'
        assert self.yourip_page.convert_to_clear_int(
            self.yourip_page.get_budget_filter_two().text) == current_budget_two

    @pytest.mark.run
    def test_invalid_negative_pekama_price(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.change_pekama_price(-400)
        assert self.yourip_page.get_pekama_price().text == '0'
        assert self.yourip_page.convert_to_clear_int(
            self.yourip_page.get_budget_filter_two().text) == current_budget_two

    @pytest.mark.run
    def test_task_toggle_yes(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        current_budget_one = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_one().text)
        self.yourip_page.change_pekama_price(400)
        self.yourip_page.click_yes_toggle()
        assert self.yourip_page.convert_to_clear_int(
            self.yourip_page.get_budget_filter_one().text) == current_budget_one + 400

    @pytest.mark.run
    def test_task_toggle_no(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(3)
        self.yourip_page.change_pekama_price(400)
        current_budget_two = self.yourip_page.convert_to_clear_int(self.yourip_page.get_budget_filter_two().text)
        self.yourip_page.click_no_toggle()
        assert self.yourip_page.convert_to_clear_int(
            self.yourip_page.get_budget_filter_two().text) == current_budget_two - 400

    @pytest.mark.run
    def test_valid_multiplier(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.yourip_page.multiply(10)
        time.sleep(2)
        assert self.yourip_page.get_task_multiplier()[0].text == '(10)'

    @pytest.mark.run
    def test_delete_family(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.delete_family()
        time.sleep(2)
        assert self.yourip_page.is_title_in_loaded_families(self.yourip_page.final_title) == False

    @pytest.mark.run
    def test_hide_unbudgeted_member(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        time.sleep(3)
        curr_num = len(self.yourip_page.get_hidden_members())
        self.yourip_page.action_on_unbudgeted_work('Hide')
        time.sleep(5)
        assert len(self.yourip_page.get_hidden_members()) == (curr_num + 1)

    @pytest.mark.run
    def test_show_unbudgeted_member(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        time.sleep(3)
        curr_num = len(self.yourip_page.get_hidden_members())
        self.yourip_page.action_on_unbudgeted_work('Hide')
        time.sleep(1)
        self.yourip_page.action_on_unbudgeted_work('Show')
        time.sleep(5)
        assert len(self.yourip_page.get_hidden_members()) == (curr_num)

    @pytest.mark.run
    def test_delete_one_of_two_members(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        time.sleep(1.5)
        curr_num = len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.FAMILY_MEMBERS))
        print('current quantity: ', curr_num)
        self.yourip_page.delete_member()
        time.sleep(1.5)
        assert len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.FAMILY_MEMBERS)) == curr_num - 1

    @pytest.mark.run
    def test_delete_member_with_an_active_enquiry(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.enquiry_page.create_an_enquiry_through_your_ip()
        self.enquiry_page.send_instructions()
        self.nav_page.click_header_back_btn()
        time.sleep(1.5)
        self.yourip_page.delete_member()
        time.sleep(1.5)
        assert len(self.yourip_page.get_invalid_action_modal()) == 1
        self.yourip_page.click_invalid_action_ok()

    @pytest.mark.run
    def test_delete_member_with_an_inactive_enquiry(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.enquiry_page.create_an_enquiry_through_your_ip()
        self.nav_page.click_header_back_btn()
        time.sleep(2)
        self.yourip_page.delete_member()
        assert self.yourip_page.is_title_in_loaded_families(self.yourip_page.final_title) == False

    @pytest.mark.run
    def test_delete_family_with_an_active_enquiry(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.enquiry_page.create_an_enquiry_through_your_ip()
        self.enquiry_page.send_instructions()
        self.nav_page.click_header_back_btn()
        time.sleep(2)
        self.yourip_page.delete_family()
        time.sleep(1.5)
        assert len(self.yourip_page.get_invalid_action_modal()) == 1
        self.yourip_page.click_invalid_action_ok()

    @pytest.mark.run
    def test_delete_family_with_an_inactive_enquiry(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.enquiry_page.create_an_enquiry_through_your_ip()
        self.nav_page.click_header_back_btn()
        time.sleep(2)
        self.yourip_page.delete_family()
        assert self.yourip_page.is_title_in_loaded_families(self.yourip_page.final_title) == False

    @pytest.mark.run
    def test_auto_hide_discarded_task(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        tasks_qty = len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.TASK))
        self.yourip_page.click_no_toggle()
        assert len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.TASK)) == tasks_qty - 1

    @pytest.mark.run
    def test_show_discarded_task(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        tasks_qty = len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.TASK))
        self.yourip_page.click_no_toggle()
        self.yourip_page.click_member_menu_btn()
        self.yourip_page.click_member_menu_item('Show discarded')
        time.sleep(1)
        assert len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.TASK)) == tasks_qty

    @pytest.mark.run
    def test_set_deadline_today(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.yourip_page.click_task_deadline()
        date = self.yourip_page.get_deadline_today().text
        print(self.yourip_page.get_deadline_today())
        self.yourip_page.click_deadline_today()
        time.sleep(3)
        assert date in self.yourip_page.get_task_deadline()[0].text

    @pytest.mark.run
    def test_set_deadline_tomorrow(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.yourip_page.click_task_deadline()
        date = self.yourip_page.get_custom_date(1).text
        self.yourip_page.click_custom_date(1)
        assert date in self.yourip_page.get_task_deadline()[0].text

    @pytest.mark.run
    def test_set_deadline_yesterday(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.create_task()
        time.sleep(1.5)
        self.yourip_page.click_task_deadline()
        current_qty = len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.TASK))
        self.yourip_page.click_custom_date(-1)
        time.sleep(1)
        assert len(self.yourip_page.get_element_from_exact_family(self.yourip_locator.TASK)) == current_qty - 1

    @pytest.mark.run
    def test_save_family(self):
        self.yourip_page.open_the_search_page()
        self.search_page.search_patents('uber')
        self.yourip_page.save_the_first_available_family()
        self.nav_page.click_header_back_btn()
        assert self.yourip_page.is_title_in_the_first_family(), "Title is not in the first family"

    @pytest.mark.run
    def test_unsave_deleted_family(self):
        self.yourip_page.open_the_search_page()
        self.search_page.search_patents('nissan')
        self.yourip_page.save_the_first_available_family()
        self.nav_page.click_header_back_btn()
        self.yourip_page.delete_family()
        self.yourip_page.open_the_search_page()
        self.search_page.search_patents('nissan')
        assert len(self.yourip_page.is_family_unsaved()) == 1, "This family is not unsaved"

    @pytest.mark.run
    def test_enter_filing_date(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.enter_filing_date()
        assert self.yourip_page.date in self.yourip_page.get_element_from_exact_family(
            self.yourip_locator.MEMBER_FILING_DATE)[0].text
        assert self.yourip_page.get_member_status()[0].text == 'Filed', "Status is not changed"

    @pytest.mark.run
    def test_enter_filing_date_is_not_shown(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.enter_filing_date()
        assert not self.yourip_page.is_enter_filing_date_item_present()

    @pytest.mark.run
    def test_member_status_changing_expands_task(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.change_member_status('Considering Filing')
        assert 'Considering Filing' in self.yourip_page.get_member_status()[0].text, "Status is not changed"
        assert len(self.yourip_page.get_element_from_exact_family
                   (self.yourip_locator.TASK_BTN)) == 1, "Member is not expanded"

    @pytest.mark.run
    def test_member_status_changing_hides_checkbox(self):
        self.yourip_page.create_family('New Patent')
        self.yourip_page.create_family_member('All countries')
        self.yourip_page.change_member_status('Filed')
        assert self.yourip_page.get_member_status()[0].text == 'Filed', "Status is not changed"
        assert len(self.yourip_page.get_element_from_exact_family
                    (self.yourip_locator.MEMBER_CHBOX)) == 0, "Checkbox is shown"
