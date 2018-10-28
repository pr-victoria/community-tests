import time
import re
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.your_ip.locators import *


class YourIPPage():
    def __init__(self, driver):
        self.driver = driver
        self.yourip_locator = YourIPLocators
        self.nav_page = NavigationOnPage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.join_page = JoinPage(self.driver)
        self.wait = WebDriverWait(driver, 15)

    def find_element_by_model(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)

    def get_empty_placeholder(self):
        return self.driver.find_element(*self.yourip_locator.EMPTY_RESULT_PLACEHOLDER)

    def get_onboard_find_all_link(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_LINK)[0]

    def get_onboard_book_consult(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_LINK)[1]

    def get_onboard_cross_icon(self):
        return self.driver.find_element(*self.yourip_locator.ONBOARDING_CROSS_ICN)

    def get_new_ip_btn(self):
        return self.driver.find_element(*self.yourip_locator.NEWIP_BTN)

    def get_new_ip_list(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.NEWIP_LIST))

    def get_new_ip_item(self):
        return self.driver.find_elements(*self.yourip_locator.NEWIP_ITEM)

    def get_family_menu_item(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_MENU_ITEM)

    def get_family_menu_btn(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_HAMBURGER_MENU)

    def click_family_menu_btn(self):
        self.get_family_menu_btn()[0].click()

    def get_member_menu_btn(self):
        return self.driver.find_elements(*self.yourip_locator.MEMBER_HAMBURGER_MENU)

    def click_member_menu_btn(self):
        self.get_member_menu_btn()[0].click()

    def get_member_menu_item(self):
        return self.driver.find_elements(*self.yourip_locator.MEMBER_MENU_ITEM)

    def get_yes_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.CONFIRM_MODAL_YES_BTN))

    def get_no_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.CONFIRM_MODAL_NO_BTN))

    def click_yes_btn(self):
        self.get_yes_btn().click()

    def click_no_btn(self):
        self.get_no_btn().click()

    def get_toggle_yes(self):
        return self.driver.find_element(*self.yourip_locator.TASK_TOGGLE_YES)

    def get_toggle_maybe(self):
        return self.driver.find_element(*self.yourip_locator.TASK_TOGGLE_MAYBE)

    def get_toggle_no(self):
        return self.driver.find_element(*self.yourip_locator.TASK_TOGGLE_NO)

    def click_yes_toggle(self):
        self.get_toggle_yes().click()

    def click_maybe_toggle(self):
        self.get_toggle_maybe().click()

    def click_no_toggle(self):
        self.get_toggle_no().click()

    def get_task_deadline(self):
        return self.driver.find_element(*self.yourip_locator.TASK_DEADLINE)

    def click_task_deadline(self):
        self.get_task_deadline().click()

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
        self.get_deadline_today().click()

    def click_deadline_tomorrow(self):
        self.get_deadline_today().click()

    def click_deadline_5days(self):
        self.get_deadline_today().click()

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
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.TOTAL_LABEL))

    def get_families(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_TILE)

    def get_editable_title(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.EDITABLE_TITLE))

    def get_edit_title_btns(self):
        return self.driver.find_elements(*self.yourip_locator.EDIT_TITLE_BTNS)

    def get_new_jurisdiction(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.ADD_JURISDICTION))[0]

    def get_jurisdiction_select(self):
        return self.find_element_by_model(self.yourip_locator.ADD_JURISDICTION_SELECT)

    def click_jurisdiction_select(self):
        self.get_jurisdiction_select().click()

    def click_new_jurisdiction_label(self):
        self.get_new_jurisdiction().click()

    def get_items_from_jurisdiction_list(self):
        return self.driver.find_elements(*self.yourip_locator.JURISDICTION_ITEM)

    def select_jurisdiction_from_list(self, jurisdiction):
        items = self.get_items_from_jurisdiction_list()
        for item in items:
            if item.text == jurisdiction:
                item.click()
                break

    def is_member_in_family(self, *member_names):
        result = None
        members = self.get_members_from_first_family()
        for member in members:
            for member_name in member_names:
                if member_name in member.text:
                    print(member_name + " = " + member.text)
                    result = True
                    break
                else:
                    print(member_name + " != " + member.text)
                    result = False
                    continue
        return result

    def get_save_jurisdiction(self):
        return self.driver.find_element(*self.yourip_locator.SAVE_JURISD_BTN)

    def save_jurisdiction(self):
        self.get_save_jurisdiction().click()

    def add_new_jurisdiction(self, jurisdiction):
        self.click_new_jurisdiction_label()
        self.click_jurisdiction_select()
        self.select_jurisdiction_from_list(jurisdiction)

    def is_active_step_closed(self):
        return self.wait.until(EC.invisibility_of_element_located(self.yourip_locator.BORDERED_STEP))

    def enter_family_title(self, title):
        self.get_editable_title()[0].clear()
        self.get_editable_title()[0].send_keys(title)

    def get_save_title_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.SAVE_TITLE_BTN))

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

    def click_new_ip_item(self, ip):
        items = self.get_new_ip_item()
        for item in items:
            if item.text == ip:
                item.click()
                break

    def click_family_menu_item(self, fam_item):
        items = self.get_family_menu_item()
        for item in items:
            if item.text == fam_item:
                item.click()
                break

    def click_member_menu_item(self, member_item):
        items = self.get_member_menu_item()
        for item in items:
            if item.text == member_item:
                item.click()
                break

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

    def create_family(self, ip):
        self.get_total_label()
        self.click_new_ip()
        self.click_new_ip_item(ip)

    def get_all_family_members(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_MEMBERS)

    def get_hidden_members(self):
        return self.driver.find_elements(*self.yourip_locator.HIDDEN_MEMBERS)

    def get_members_from_first_family(self):
        return self.driver.find_elements(*self.yourip_locator.FIRST_FAMILY_MEMBERS)

    def get_validate_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.VALIDATE_BTN))

    def get_nationalise_btn(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.NATIONALISE_BTN))

    def click_validate_btn(self):
        self.get_validate_btn().click()

    def click_nationalise_btn(self):
        self.get_nationalise_btn().click()

    def get_member_checkbox(self):
        return self.driver.find_elements(*self.yourip_locator.MEMBER_CHBOX)

    def click_member_checkbox(self):
        self.get_member_checkbox()[0].click()

    def get_task_btn(self):
        return self.driver.find_elements(*self.yourip_locator.TASK_BTN)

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

    def get_existing_att_price(self):
        return self.join_page.find_elements_by_model(self.yourip_locator.EXISTING_ATTORNEY_PRICE)

    def get_existing_att_price_input(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.EXISTING_ATTORNEY_PRICE_INPUT))

    def get_pekama_price(self):
        return self.join_page.find_elements_by_model(self.yourip_locator.PEKAMA_PRICE)

    def get_pekama_price_input(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.PEKAMA_PRICE_INPUT))

    def get_budget_filter_one(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BUDGET_FILTER_1))

    def get_budget_filter_two(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BUDGET_FILTER_2))

    def get_base_currency(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BASE_CURRENCY))

    def get_currency_items(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.CURRENCY_ITEM))

    def get_currency_item(self, currency):
        options = self.get_currency_items()
        for option in options:
            if option.text == currency:
                option.click()
                break

    def get_task_multiplier(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.TASK_MULTIPLIER))

    def click_task_multiplier(self):
        self.get_task_multiplier()[0].click()

    def get_multiplier_input(self):
        return self.join_page.find_elements_by_model(self.yourip_locator.MULTIPLIER_INPUT)

    def enter_multiplier_input(self, value=""):
        self.get_multiplier_input()[0].clear()
        self.get_multiplier_input()[0].send_keys(value)

    def click_change_btn(self):
        self.driver.find_element(*self.yourip_locator.MW_MULTIPLIER_CHANGE_BTN).click()

    def click_existing_att_price(self):
        self.get_existing_att_price()[0].click()

    def click_pekama_price(self):
        self.get_pekama_price()[0].click()

    def change_exist_att_price(self, price=''):
        self.click_existing_att_price()
        self.get_existing_att_price_input()[0].send_keys(Keys.CONTROL + 'a')
        self.get_existing_att_price_input()[0].send_keys(price)
        self.get_existing_att_price_input()[0].send_keys(Keys.ENTER)
        time.sleep(0.5)

    def change_pekama_price(self, price=''):
        self.click_pekama_price()
        self.get_pekama_price_input()[0].send_keys(Keys.CONTROL + 'a')
        self.get_pekama_price_input()[0].send_keys(price)
        self.get_pekama_price_input()[0].send_keys(Keys.ENTER)
        time.sleep(0.5)

    def convert_to_clear_int(self, amount):
        return int(re.sub("[^\d.]", "", amount))
