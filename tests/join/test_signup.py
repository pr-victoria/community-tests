import pytest

from pages.basepage import BasePage
from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage
from pages.join.locators import RegexStrings


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class TestSignUp:

    empty_testdata = [
        ("", "Lastname", "Company", "test0123@test.com", 1, 1),
        ("Firstname", "", "Company", "test0123@test.com", 1, 1),
        ("Firstname", "Lastname", "", "test0123@test.com", 1, 1),
        ("Firstname", "Lastname", "Company", "", 1, 1),
        ("Firstname", "Lastname", "Company", "test0123@test.com", "", 1),
        ("", "", "", "", "", 5),
    ]

    invalid_size_testdata = [
        ("A"*101, "Lastname", "Company", "test0123@test.com", 1, 1),
        ("Firstname", "A"*101, "Company", "test0123@test.com", 1, 1),
        ("Firstname", "Lastname", "A"*101, "test0123@test.com", 1, 1),
        pytest.mark.xfail(("Firstname", "Lastname", "Company", "t"*91+"@gmail.com", 1, 1)), #BUG
        ("Firstname", "Lastname", "Company", "test0123@test.com", "A"*101, 1),
        pytest.mark.xfail(("A"*101, "A"*101, "A"*101, "t"*91+"@gmail.com", "A"*101, 5)), #BUG
    ]

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.join_page = JoinPage(self.driver)
        self.nav_page = NavigationOnPage(self.driver)
        self.basepage = BasePage(self.driver)
        self.regex_locator = RegexStrings
        self.nav_page.hide_the_cookie()
        yield
        self.nav_page.windows_handler()
        self.join_page.driver.refresh()

    @pytest.mark.run
    def test_valid_signup(self):
        self.join_page.submit_signup_form(firstname="First", lastname="Last", company="Company",
                                          email=self.basepage.generate_random_email(20), password="1")
        assert len(self.join_page.get_signup_success_msg()) == 1, "Success message is not displayed"

    @pytest.mark.parametrize("firstname,lastname,company,email,password,expected_num", empty_testdata)
    def test_empty_fields_validation(self, firstname, lastname, company, email, password, expected_num):
        self.join_page.submit_signup_form(firstname=firstname, lastname=lastname, company=company,
                                          email=email, password=password)
        assert len(self.join_page.get_error_msg("empty")) == expected_num, "Wrong errors quantity " \
                                                                           "or error message is not displayed"

    @pytest.mark.parametrize("firstname,lastname,company,email,password,expected_num", invalid_size_testdata)
    def test_email_long_value(self, firstname, lastname, company, email, password, expected_num):
        self.join_page.submit_signup_form(firstname=firstname, lastname=lastname, company=company,
                                          email=email, password=password)
        assert len(self.join_page.get_error_msg("size")) == expected_num, "Wrong errors quantity " \
                                                                          "or error message is not displayed"

    @pytest.mark.run
    def test_invalid_email(self):
        self.join_page.submit_signup_form(firstname="A" * 100, lastname="B" * 100, company="C" * 100,
                                          email="testgmail.com", password="1" * 100)
        assert len(self.join_page.get_error_msg("invalidEmail")) == 1, "Wrong errors quantity or error message is not displayed"

    @pytest.mark.run
    def test_existing_email(self):
        self.join_page.submit_signup_form(firstname="First", lastname="Last", company="Company",
                                          email="test03@historyca.info", password="1")
        assert len(self.join_page.get_error_msg("existEmail")) == 1, "Error message is not displayed"

    @pytest.mark.run
    def test_TOU_modal(self):
        self.join_page.open_tou_window()
        assert self.join_page.get_terms_block().is_displayed(), 'The element is not found.'

    @pytest.mark.run
    def test_join_button_disabled(self):
        self.nav_page.click_signin_btn()
        assert self.join_page.is_join_btn_disabled(), "SignUp button is not disabled"

    @pytest.mark.skip
    def test_email_confirmation(self):
        self.join_page.submit_signup_form(firstname="autotest", lastname="checking", company="automation",
                                          email="testqweeco007@gmail.com",  password="1")
        self.join_page.follow_the_link(username="testqweeco007@gmail.com",
                                       regex_url=self.regex_locator.CONFIRM_EMAIL_URL)
        assert self.join_page.get_login_email().is_displayed(), "Login form is not shown"
