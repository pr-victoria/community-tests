import time
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.common.keys import Keys

class YourIPPage():

    def __init__(self, driver):
        self.driver = driver
        self.yourip_locator = YourIPLocators

    def find_element_by_model(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)

    def getEmptyPlaceholder(self):
        return self.driver.find_element(*self.yourip_locator.EMPTY_RESULT_PLACEHOLDER)

    def getOnboardFindAllLink(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_FIND_ALL)

    def getOnboardBookConsult(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_BOOK_CONSULT)

    def getCrossOnboardIcon(self):
        return self.driver.find_element(*self.yourip_locator.ONBOARDING_CROSS_ICN)

    def getNewIPBtn(self):
        return self.driver.find_element(*self.yourip_locator.NEWIP_BTN)

    def getNewIPItem(self):
        return self.driver.find_elements(*self.yourip_locator.NEWIP_ITEM)

    def getNewEnquiryBtn(self):
        return self.driver.find_element(*self.yourip_locator.NEW_ENQUIRY_BTN)

    def getBurgerMenuBtn(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_BTN)

    def getBurgerMenuItem(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_ITEM)

    def clickFindAllIP(self):
        self.getOnboardFindAllLink().click()

    def clickNewIP(self):
        self.getNewIPBtn().click()

    def clickNewIPItem(self):
        pass
        # self.getNewIPItem()[-1]

    def passTheFirstStep(self):
        if 'Click here' in self.yourip_locator.TOUR_TOOLTIP:
            self.clickNewIP()

    def passTheSecondStep(self):
        if 'belong to' in self.yourip_locator.TOUR_TOOLTIP:
            pass
