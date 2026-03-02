import pytest

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.todo.todo_page import ToDoPage
from pages.your_ip.yourip_page import YourIPPage
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from pages.search_page import SearchPage
from pages.wizard.wizard_page import WizardPage
from pages.wizard.enquiry_page import EnquiryPage

@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class TestToDo:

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
        self.basepage = BasePage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        self.join_page.ensure_logged_in()
        self.nav_page.navigate_to_your_ip()
        self.yourip_page.click_show_tasks()
        yield
        self.driver.refresh()

    @pytest.mark.run
    def test_is_task_displayed(self):
        self.yourip_page.create_family('Patent')
        self.yourip_page.create_family_member('Belarus')
        self.yourip_page.create_task()
        task_name = self.basepage.get_random_name(20)
        self.yourip_page.enter_task_title(task_name)
        self.yourip_page.click_task_deadline()
        date = self.yourip_page.get_custom_date(1).text
        self.yourip_page.click_custom_date(1)
        assert date in self.yourip_page.get_task_deadline()[0].text
        self.nav_page.navigate_to_todo()
        assert len(self.todo_page.get_task_by_name(task_name)) == 1

    @pytest.mark.run
    def test_discard_the_task(self):
        self.yourip_page.create_family('Patent')
        self.yourip_page.create_family_member('Belarus')
        self.yourip_page.create_task()
        task_name = self.basepage.millis
        self.yourip_page.enter_task_title(task_name)
        self.yourip_page.click_task_deadline()
        self.yourip_page.click_custom_date(1)
        self.nav_page.navigate_to_todo()
        self.todo_page.enter_search_string(task_name)
        self.todo_page.click_discard_task()
        self.basepage.click_yes_btn()
        self.basepage.wait_for_spinner()
        assert len(self.todo_page.get_task_by_name(task_name)) == 0

    @pytest.mark.run
    def test_start_talking_with_pekama(self):
        self.yourip_page.create_family('Patent')
        self.yourip_page.create_family_member('Belarus')
        self.yourip_page.create_task()
        task_name = self.basepage.millis
        self.yourip_page.enter_task_title(task_name)
        self.yourip_page.click_task_deadline()
        self.yourip_page.click_custom_date(1)
        self.nav_page.navigate_to_todo()
        self.todo_page.enter_search_string(task_name)
        self.todo_page.get_task_by_name(task_name)[0].click()
        self.todo_page.select_action('pekama')
        assert self.wizard_page.get_conversation()

    @pytest.mark.run
    def test_start_talking_with_attorney(self):
        self.yourip_page.create_family('Patent')
        self.yourip_page.create_family_member('Belarus')
        self.yourip_page.create_task()
        task_name = self.basepage.millis
        self.yourip_page.enter_task_title(task_name)
        self.yourip_page.click_task_deadline()
        self.yourip_page.click_custom_date(1)
        self.nav_page.navigate_to_todo()
        self.todo_page.enter_search_string(task_name)
        self.todo_page.get_task_by_name(task_name)[0].click()
        self.todo_page.select_action('attorney')
        assert self.wizard_page.is_jurisdiction_present("Belarus")
