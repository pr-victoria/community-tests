import pytest


from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage


@pytest.mark.usefixtures('oneTimeSetUp', 'setUp')
class TestLogin:

    empty_testdata = [
        ("", "", 2),
        ("", 1234, 1),
        ("test03@historyca.info", "", 1),
    ]
    invalid_size_testdata = [
        ("test03@historyca.info", "1"*101, 1),
        pytest.mark.xfail(("t"*91+"@gmail.com", "123", 1)), #BUG
    ]

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.nav_page = NavigationOnPage(self.driver)
        self.join_page = JoinPage(self.driver)
        # self.nav_page.hide_hubspot()
        self.nav_page.hide_the_cookie()
        yield
        self.join_page.ensure_logged_out()
        self.driver.refresh()

    @pytest.mark.run
    def test_valid_login(self):
        self.join_page.submit_login_form("test03@historyca.info", "1234")
        assert len(self.nav_page.get_yourip_icon()) == 1, "Element is not found"

    @pytest.mark.parametrize("email,password,expected_num", empty_testdata)
    def test_empty_fields_validation(self, email, password, expected_num):
        self.join_page.submit_login_form(email=email, password=password)
        assert len(self.join_page.get_error_msg("empty")) == expected_num, "Wrong quantity of error messages"

    @pytest.mark.run
    def test_invalid_email(self):
        self.join_page.submit_login_form(email="1234")
        assert len(self.join_page.get_error_msg("invalidEmail")) == 1, "Quantity is not 1"

    @pytest.mark.run
    def test_invalid_password(self):
        self.join_page.submit_login_form(email="test03@historyca.info", password="1")
        assert len(self.join_page.get_error_msg("invalidPas")) == 1, "Element is not found"

    # BUG
    @pytest.mark.parametrize("email,password,expected_num", invalid_size_testdata)
    def test_invalid_size_validation(self, email, password, expected_num):
        self.join_page.submit_login_form(email=email, password=password)
        assert len(self.join_page.get_error_msg("size")) == expected_num, "Quantity is not 1"
