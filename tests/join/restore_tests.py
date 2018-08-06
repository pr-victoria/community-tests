import unittest
import unittest

import pytest

from pages.join.join_page import JoinPage
from pages.navigation_on_page import NavigationOnPage


@pytest.mark.usefixtures('oneTimeSetUp','setUp')
class RestoreTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def classSetup(self):
        self.join_page = JoinPage(self.driver)
        self.np = NavigationOnPage(self.driver)

    @pytest.mark.first
    def test_validResetEmail(self):
        self.join_page.submitResetForm(email="test05@historyca.info", type="reset")
        self.assertTrue(self.join_page.getResetMessage().is_displayed(), "Confirm message is not shown")
        self.join_page.driver.refresh()

    @pytest.mark.run
    def test_incorrectResetEmail(self):
        self.join_page.submitResetForm(email="test05", type="reset")
        self.assertEqual(len(self.join_page.getErrorMsg("invalidEmail")),1, "Error message is not shown")
