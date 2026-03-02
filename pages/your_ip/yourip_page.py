import time
import re

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.todo.todo_page import ToDoPage
from pages.wizard.locators import WizardLocators
from pages.your_ip.locators import *


class YourIPPage(BasePage):
    def __init__(self, driver):
        BasePage.__init__(self, driver)
        self.wait = WebDriverWait(driver, 4)
        self.wait_for_7_sec = WebDriverWait(driver, 7)
        self.yourip_locator = YourIPLocators
        self.wizard_locator = WizardLocators
        self.search_page = SearchPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.todo_page = ToDoPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.final_title = ''
        self.family_index = 0

    def get_empty_placeholder(self):
        return self.driver.find_element(*self.yourip_locator.EMPTY_RESULT_PLACEHOLDER)

    def get_onboard_find_all_link(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_LINK)[0]

    def get_onboard_book_consult(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_LINK)[1]

    def get_onboard_cross_icon(self):
        return self.driver.find_element(*self.yourip_locator.ONBOARDING_CROSS_ICN)

    def get_new_ip_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.yourip_locator.NEWIP_BTN))

    def get_new_ip_list(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.NEWIP_LIST))

    def get_new_ip_item(self):
        return self.wait_two_sec.until(EC.visibility_of_all_elements_located(self.yourip_locator.NEWIP_ITEM))

    def get_family_menu_item(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_MENU_ITEM)

    def get_family_menu_btn(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_HAMBURGER_MENU)

    def click_family_menu_btn(self):
        self.get_family_menu_btn()[0].click()

    def get_submit_filing_date_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.yourip_locator.FILING_MW_SUBMIT_BTN))

    def click_submit_filing_date_btn(self):
        self.get_submit_filing_date_btn().click()

    def delete_family(self):
        self.click_family_menu_btn()
        self.click_family_menu_item("Delete entire family")
        self.click_yes_btn()
        time.sleep(3)

    def delete_member(self):
        self.click_member_menu_btn()
        self.click_member_menu_item('Delete case')
        self.click_yes_btn()
        time.sleep(3)

    def enter_filing_date(self):
        self.click_member_menu_btn()
        self.click_member_menu_item('Enter filing data')
        self.click_filing_date_input()
        self.click_deadline_tomorrow()
        self.click_submit_filing_date_btn()
        self.wait_for_spinner()

    def get_member_status(self):
        return self.get_element_from_exact_family(self.yourip_locator.MEMBER_STATUS)

    def click_member_status(self):
        self.get_member_status()[0].click()

    def change_member_status(self, status_name):
        print('member status before ', self.get_member_status()[0].text)
        self.click_member_status()
        self.click_exact_matching_item(self.get_items_from_status_list(), status_name)
        self.wait_for_spinner()
        print('member status after ', self.get_member_status()[0].text)

    def click_member_menu_btn(self):
        elems = self.get_element_from_exact_family(self.yourip_locator.MEMBER_HAMBURGER_MENU)
        elems[0].click()
        print('elems ', elems)
        print('len of elems ', len(elems))
        print('first elem ', elems[0])

    def get_member_menu_item(self):
        return self.driver.find_elements(*self.yourip_locator.MEMBER_MENU_ITEM)

    def get_toggle_yes(self):
        return self.driver.find_element(*self.yourip_locator.TASK_TOGGLE_YES)

    def get_toggle_maybe(self):
        return self.driver.find_element(*self.yourip_locator.TASK_TOGGLE_MAYBE)

    def get_toggle_no(self):
        return self.driver.find_element(*self.yourip_locator.TASK_TOGGLE_NO)

    def click_yes_toggle(self):
        self.get_toggle_yes().click()
        time.sleep(1)

    def click_maybe_toggle(self):
        self.get_toggle_maybe().click()
        time.sleep(1)

    def click_no_toggle(self):
        self.get_toggle_no().click()
        time.sleep(1)

    def get_task_deadline(self):
        return self.get_element_from_exact_family(self.yourip_locator.TASK_DEADLINE)

    def click_task_deadline(self):
        self.get_task_deadline()[0].click()

    def get_deadline_today(self):
        return self.driver.find_element(*self.yourip_locator.DEADLINE_PICKER_TODAY)

    def get_custom_date(self, days_to_add):
        today = int(self.get_deadline_today().text)
        needed_date = today + days_to_add
        return self.driver.find_element(By.XPATH, ".//td[.='%i']" % needed_date)

    def click_custom_date(self, days_to_add):
        self.get_custom_date(days_to_add).click()

    def get_discuss_btn(self):
        return self.driver.find_element(*self.yourip_locator.DISCUSS_BTN)

    def click_discuss_btn(self):
        self.get_discuss_btn().click()

    def click_deadline_today(self):
        self.date = self.get_deadline_today().text
        self.get_deadline_today().click()

    def click_deadline_tomorrow(self):
        self.date = self.get_custom_date(1).text
        self.click_custom_date(1)

    def click_deadline_5days(self):
        self.date = self.get_custom_date(5).text
        self.click_custom_date(5)

    def get_fetch_item(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.FETCH))

    def get_new_enquiry_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.yourip_locator.NEW_ENQUIRY_BTN))

    def click_new_enquiry_btn(self):
        self.get_new_enquiry_btn().click()

    def get_burger_menu_btn(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_BTN)

    def get_report(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_REPORT)

    def get_active_step(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BORDERED_STEP))

    def get_total_label(self):
        return self.wait_for_7_sec.until(EC.visibility_of_element_located(self.yourip_locator.TOTAL_LABEL))

    def get_families(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_TILE)

    def get_loaded_family_titles(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.yourip_locator.FAMILY_TITLES))

    def get_last_loaded_title(self):
        return self.wait.until(EC.visibility_of_element_located)

    def get_editable_title(self):
        return self.wait_for_7_sec.until(EC.visibility_of_all_elements_located(self.yourip_locator.EDITABLE_TITLE))

    def get_edit_title_btns(self):
        return self.driver.find_elements(*self.yourip_locator.EDIT_TITLE_BTNS)

    def get_new_jurisdiction(self):
        return self.get_element_from_exact_family(self.yourip_locator.ADD_JURISDICTION)

    def get_jurisdiction_select(self):
        return self.find_element_by_model(self.yourip_locator.ADD_JURISDICTION_SELECT)

    def is_enter_filing_date_item_present(self):
        if len(self.get_element_from_exact_family(self.yourip_locator.ENTER_FILING_DATE_ITEM)) > 0:
            return True
        else:
            return False

    def click_jurisdiction_select(self):
        self.get_jurisdiction_select().click()

    def click_new_jurisdiction_label(self):
        self.get_new_jurisdiction()[0].click()

    def get_items_from_jurisdiction_list(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.yourip_locator.JURISDICTION_ITEM))

    def get_items_from_status_list(self):
        return self.get_element_from_exact_family(self.yourip_locator.MEMBER_STATUS_ITEM)

    def select_jurisdiction_from_list(self, jurisdiction):
        self.click_menu_item(self.get_items_from_jurisdiction_list(), jurisdiction)

    def get_save_jurisdiction(self):
        return self.wait.until(EC.element_to_be_clickable(self.yourip_locator.SAVE_JURISD_BTN))

    def get_edit_member_btns(self):
        return self.driver.find_elements(*self.yourip_locator.EDIT_JURISD_BTNS)

    def save_jurisdiction(self):
        self.get_save_jurisdiction().click()
        self.wait.until_not(EC.visibility_of_all_elements_located(self.yourip_locator.EDIT_JURISD_BTNS))

    def add_new_jurisdiction(self, jurisdiction):
        self.click_new_jurisdiction_label()
        self.click_jurisdiction_select()
        self.select_jurisdiction_from_list(jurisdiction)

    def is_active_step_closed(self):
        return self.wait.until(EC.invisibility_of_element_located(self.yourip_locator.BORDERED_STEP))

    def enter_title_manually(self, title):
        self.get_editable_title()[0].clear()
        self.get_editable_title()[0].send_keys(title)

    def get_save_title_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.yourip_locator.SAVE_TITLE_BTN))

    def is_save_btn_invisible(self):
        return self.wait.until_not(EC.visibility_of_all_elements_located(self.yourip_locator.SAVE_TITLE_BTN))

    def get_cancel_title_btn(self):
        return self.driver.find_element(*self.yourip_locator.CANCEL_TITLE_BTN)

    def click_save_title_btn(self):
        self.get_save_title_btn().click()

    def click_cancel_title_btn(self):
        self.get_cancel_title_btn().click()

    def click_active_step(self):
        self.get_active_step().click()

    def click_find_all_link(self):
        self.get_onboard_find_all_link().click()

    def click_new_ip(self):
        self.get_new_ip_btn().click()

    def click_new_ip_item(self, iptype):
        self.click_menu_item(self.get_new_ip_item(), iptype)

    def click_family_menu_item(self, fam_item):
        self.click_menu_item(self.get_family_menu_item(), fam_item)

    def click_member_menu_item(self, member_item):
        self.click_menu_item(self.get_member_menu_item(), member_item)

    def action_on_unbudgeted_work(self, action):
        self.click_family_menu_btn()
        self.click_family_menu_item("%s unbudgeted work" %action)

    def click_fetch(self):
        self.get_fetch_item().click()

    def click_burger_menu(self):
        self.get_burger_menu_btn().click()

    def click_download_report(self):
        self.get_report().click()

    def download_the_report(self):
        self.click_burger_menu()
        self.click_download_report()

    def pass_the_first_step(self):
        self.click_active_step()

    def pass_the_second_step(self):
        self.click_active_step()

    def pass_the_third_step(self):
        self.click_active_step()

    def pass_the_tour(self):
        self.pass_the_first_step()
        self.pass_the_second_step()
        self.pass_the_third_step()

    def create_family(self, iptype):
        self.get_total_label()
        self.click_new_ip()
        self.click_new_ip_item(iptype)
        time.sleep(1.5)
        self.enter_family_title(self.get_random_name(20))
        self.click_save_title_btn()
        time.sleep(1)

    def create_family_member(self, jurisdiction):
        self.add_new_jurisdiction(jurisdiction)
        self.save_jurisdiction()

    def create_task(self, name=None):
        self.click_member_checkbox()
        self.click_task_btn()
        if name != None:
            self.enter_task_title(name)
        time.sleep(2)

    def get_all_family_members(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.FAMILY_MEMBERS))

    def is_title_in_loaded_families(self, title):
        self.family_index = 0
        for family_title in self.get_loaded_family_titles():
            print('family title of current family', family_title.text)
            self.family_index += 1
            print('family index while searching the same family title=', self.family_index)
            if title in family_title.text:
                print('family title with the same name - ', family_title.text)
                print('title was in titles list')
                return True
            else:
                print('next iteration')
                continue
        return False

    def is_member_in_family(self, *member_names):
        result = None
        members = self.get_element_from_exact_family(self.yourip_locator.FAMILY_MEMBERS)
        for member_name in member_names:
            for member in members:
                if member_name in member.text:
                    print(member_name + " = " + member.text)
                    result = True
                    break
                else:
                    print(member_name + " != " + member.text)
                    result = False
                    continue
        return result

    def enter_family_title(self, title):
        if self.is_title_in_loaded_families(title):
            print('yes')
            title = self.get_random_name(20)
        self.get_task_title()[0].click()
        self.get_editable_title()[0].clear()
        self.get_editable_title()[0].send_keys(title)
        global final_title
        self.final_title = title
        print('final title', self.final_title)

    def get_element_from_exact_family(self, element):
        print('title that we pass to check is it in loaded families',self.final_title)
        if self.is_title_in_loaded_families(self.final_title):
            try:
                print('family index', self.family_index)
                return self.wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR,
                 '.families__family:nth-child(%s) %s' % (self.family_index, element))))
            except TimeoutException:
                return []
        else:
            print('The family is not found')
            return []

    def get_hidden_members(self):
        return self.driver.find_elements(*self.yourip_locator.HIDDEN_MEMBERS)

    def get_members_from_first_family(self):
        return self.driver.find_elements(*self.yourip_locator.FIRST_FAMILY_MEMBERS)

    def get_validate_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.yourip_locator.VALIDATE_BTN))

    def get_nationalise_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.NATIONALISE_BTN))

    def click_validate_btn(self):
        self.get_validate_btn().click()

    def click_nationalise_btn(self):
        self.get_nationalise_btn().click()

    def get_member_checkbox(self):
        return self.get_element_from_exact_family(self.yourip_locator.MEMBER_CHBOX)

    def click_member_checkbox(self):
        self.get_member_checkbox()[0].click()
        self.get_task_btn()

    def get_task_btn(self):
        return self.get_element_from_exact_family(self.yourip_locator.TASK_BTN)

    def click_task_btn(self):
        self.get_task_btn()[0].click()

    def get_editable_task_title(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.EDITABLE_TASK_TITLE))

    def enter_task_title(self, task_title):
        self.get_editable_task_title()[0].send_keys(Keys.CONTROL + 'a')
        self.get_editable_task_title()[0].send_keys(task_title)
        self.get_editable_task_title()[0].send_keys(Keys.ENTER)

    def get_task_title(self):
        return self.join_page.find_elements_by_model(self.yourip_locator.TASK_TITLE)

    def get_tasks_from_exact_family(self):
        if self.is_title_in_loaded_families(self.final_title):
            print('family index', self.family_index)
            return self.driver.find_elements(By.CSS_SELECTOR, '.families__family:nth-child(%s) .task' % self.family_index)
        else:
            print('The family is not found')
            return []

    def click_first_discuss_btn(self):
        self.get_element_from_exact_family(self.yourip_locator.DISCUSS_BTN)[0].click()

    def get_existing_att_price(self):
        return self.get_element_from_exact_family(self.yourip_locator.EXISTING_ATTORNEY_PRICE)[0]

    def get_existing_att_price_input(self):
        return self.get_element_from_exact_family(self.yourip_locator.EXISTING_ATTORNEY_PRICE_INPUT)[0]

    def get_pekama_price(self):
        return self.get_element_from_exact_family(self.yourip_locator.PEKAMA_PRICE)[0]

    def get_pekama_price_input(self):
        return self.get_element_from_exact_family(self.yourip_locator.PEKAMA_PRICE_INPUT)[0]

    def get_budget_filter_one(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BUDGET_FILTER_1))

    def get_budget_filter_two(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BUDGET_FILTER_2))

    def get_base_currency(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BASE_CURRENCY))

    def get_currency_items(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.CURRENCY_ITEM))

    def get_currency_item(self, currency):
        self.click_menu_item(self.get_currency_items(), currency)

    def get_task_multiplier(self):
        return self.get_element_from_exact_family(self.yourip_locator.TASK_MULTIPLIER)

    def click_task_multiplier(self):
        self.get_task_multiplier()[0].click()

    def get_multiplier_input(self):
        return self.join_page.find_elements_by_model(self.yourip_locator.MULTIPLIER_INPUT)

    def enter_multiplier_input(self, value=""):
        self.get_multiplier_input()[0].clear()
        self.get_multiplier_input()[0].send_keys(value)

    def click_change_btn(self):
        self.wait.until(EC.element_to_be_clickable(self.yourip_locator.MW_MULTIPLIER_CHANGE_BTN)).click()

    def multiply(self, num):
        self.click_task_multiplier()
        self.enter_multiplier_input(num)
        self.click_change_btn()

    def click_existing_att_price(self):
        self.get_existing_att_price().click()

    def click_pekama_price(self):
        self.get_pekama_price().click()

    def change_exist_att_price(self, price=''):
        self.click_existing_att_price()
        self.get_existing_att_price_input().send_keys(Keys.CONTROL + 'a')
        self.get_existing_att_price_input().send_keys(price)
        self.get_existing_att_price_input().send_keys(Keys.ENTER)
        time.sleep(0.5)

    def change_pekama_price(self, price=''):
        self.click_pekama_price()
        self.get_pekama_price_input().send_keys(Keys.CONTROL + 'a')
        self.get_pekama_price_input().send_keys(price)
        self.get_pekama_price_input().send_keys(Keys.ENTER)
        time.sleep(0.5)

    def convert_to_clear_int(self, amount):
        return int(re.sub("[^\d.]", "", amount))

    def get_showing_list(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.TOTAL_LIST))

    def get_patents_number(self):
        for item in self.get_showing_list():
            if 'Patent' in item.text:
                first_nums = re.findall('\d+', item.text)
                return int(first_nums[1])
            else:
                break

    def get_invalid_action_modal(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.INVALID_ACTION_MODAL_OK_BTN))

    def click_invalid_action_ok(self):
        self.get_invalid_action_modal()[0].click()

    def get_current_team_name(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.CURRENT_TEAM))
        except TimeoutException:
            return False

    def open_the_search_page(self):
        self.get_total_label()
        self.click_new_ip()
        self.click_fetch()

    def save_the_first_available_family(self):
        for family in self.get_families():
            self.family_index += 1
            print('family index when searching first unsaved family', self.family_index)
            if 'Save to' in family.find_element_by_css_selector('.family-header__add').text:
                print('"save to" inside', family.find_element_by_css_selector('.family-header__add').text)
                family.find_element_by_css_selector('.family-header__add').click()
                self.wait_for_spinner()
                self.final_title = family.find_element_by_css_selector('.family-header__title').text
                print('family title with save - ', self.final_title)
            else:
                continue
            return self.final_title

    def is_title_in_the_first_family(self):
        print('final title inside first family', self.final_title)
        if self.final_title in self.get_loaded_family_titles()[0].text:
            return True
        else:
            return False

    def is_family_unsaved(self):
        return self.get_element_from_exact_family(self.search_page.SAVE_TO_MY_IP_BTN)

    def get_filing_date_input(self):
        return self.wait.until(EC.element_to_be_clickable(self.yourip_locator.FILING_DATE_MODAL_INPUT))

    def click_filing_date_input(self):
        self.get_filing_date_input().click()

    def get_show_tasks_chbx(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.SHOW_TASKS))

    def click_show_tasks(self):
        self.get_show_tasks_chbx().click()
        self.get_total_label()