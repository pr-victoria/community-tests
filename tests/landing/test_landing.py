import pytest
import time

from selenium.webdriver.common.keys import Keys

from pages.landing.landing_page import LandingPage
from pages.navigation_on_page import NavigationOnPage
from pages.basepage import BasePage


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class TestLanding():

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.nav_page = NavigationOnPage(self.driver)
        self.landing_page = LandingPage(self.driver)
        self.basepage = BasePage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        yield
        self.driver.refresh()

    @pytest.mark.run
    def test_autocomplete_click(self):
        self.landing_page.search('uber')
        self.landing_page.click_autocomplete_item()
        assert self.landing_page.get_request_btn()

    @pytest.mark.run
    def test_search_enter(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        assert self.landing_page.get_request_btn()
        assert len(self.landing_page.get_autocomplete()) == 0

    # BUG
    @pytest.mark.skip
    def test_search_click(self):
        self.landing_page.search('uber')
        self.landing_page.click_search_btn()
        assert self.landing_page.get_request_btn()
        assert len(self.landing_page.get_autocomplete()) == 0

    @pytest.mark.run
    def test_request_modal_validation__firstname_size(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.click_request_btn()
        assert self.landing_page.get_company().get_attribute('value') == 'uber'
        self.landing_page.fill_in_all_fields(firstname=self.basepage.get_random_name(101),
                                             lastname='lastname', email='test@email.com')
        self.landing_page.click_ok()
        assert len(self.basepage.get_error_msg('size')) == 1

    @pytest.mark.run
    def test_request_modal_validation__lastname_size(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.click_request_btn()
        assert self.landing_page.get_company().get_attribute('value') == 'uber'
        self.landing_page.fill_in_all_fields(firstname='firstname',
                                             lastname=self.basepage.get_random_name(101),
                                             email='test@email.com')
        self.landing_page.click_ok()
        assert len(self.basepage.get_error_msg('size')) == 1

    @pytest.mark.run
    def test_request_modal_validation__company_size(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.click_request_btn()
        assert self.landing_page.get_company().get_attribute('value') == 'uber'
        self.landing_page.fill_in_all_fields(firstname='firstname',
                                             lastname='lastname',
                                             company=self.basepage.get_random_name(1025),
                                             email='test@email.com')
        self.landing_page.click_ok()
        assert len(self.basepage.get_error_msg('size')) == 1

    @pytest.mark.run
    def test_request_modal_validation__email_empty(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.click_request_btn()
        assert self.landing_page.get_company().get_attribute('value') == 'uber'
        self.landing_page.fill_in_all_fields(firstname='firstname',
                                             lastname='lastname')
        self.landing_page.click_ok()
        assert len(self.basepage.get_error_msg('empty')) == 1

    @pytest.mark.run
    def test_request_modal_validation__company_empty(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.click_request_btn()
        assert self.landing_page.get_company().get_attribute('value') == 'uber'
        self.landing_page.fill_in_all_fields(firstname='firstname',
                                             lastname='lastname',
                                             company=' ',
                                             email='test@test.com')
        self.landing_page.click_ok()
        assert len(self.basepage.get_error_msg('empty')) == 1

    @pytest.mark.run
    def test_request_modal_validation__email_invalid_size(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.click_request_btn()
        assert self.landing_page.get_company().get_attribute('value') == 'uber'
        self.landing_page.fill_in_all_fields(firstname='firstname',
                                             lastname='lastname',
                                             email=self.basepage.generate_random_email(247))
        self.landing_page.click_ok()
        assert len(self.basepage.get_error_msg('size')) == 1

    @pytest.mark.run
    def test_request_modal_valid(self):
        self.landing_page.search('uber')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.click_request_btn()
        self.landing_page.fill_in_all_fields(firstname='firstname',
                                             lastname='lastname',
                                             email='test@test.com')
        self.landing_page.click_ok()
        self.landing_page.click_ok_confirm()
        assert len(self.landing_page.get_request_modal()) == 0

    @pytest.mark.run
    def test_email_valid(self):
        self.landing_page.search('kkk')
        self.landing_page.search(Keys.ENTER)
        time.sleep(3)
        self.landing_page.enter_email_address('test@test.com')
        self.landing_page.click_find_my_ip()
        self.landing_page.click_ok_confirm()
        assert len(self.landing_page.get_request_modal()) == 0
