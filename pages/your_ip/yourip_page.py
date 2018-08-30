import time
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.common.keys import Keys
from pages.search_page import SearchPage

class YourIPPage():

    def __init__(self, driver):
        self.driver = driver
        self.yourip_locator = YourIPLocators
        self.search_page = SearchPage(self.driver)

    def find_element_by_model(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)

    def getEmptyPlaceholder(self):
        return self.driver.find_element(*self.yourip_locator.EMPTY_RESULT_PLACEHOLDER)

    def getOnboardFindAllLink(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_FIND_ALL)[0]

    def getOnboardBookConsult(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_BOOK_CONSULT)[1]

    def getCrossOnboardIcon(self):
        return self.driver.find_element(*self.yourip_locator.ONBOARDING_CROSS_ICN)

    def getNewIPBtn(self):
        return self.driver.find_element(*self.yourip_locator.NEWIP_BTN)

    def getNewIPItem(self):
        return self.driver.find_elements(*self.yourip_locator.NEWIP_ITEM)

    def getFetchItem(self):
        return self.driver.find_element(*self.yourip_locator.FETCH)

    def getNewEnquiryBtn(self):
        return self.driver.find_element(*self.yourip_locator.NEW_ENQUIRY_BTN)

    def getBurgerMenuBtn(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_BTN)

    def getReport(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_REPORT)

    def clickFindAllLink(self):
        self.getOnboardFindAllLink().click()

    def clickNewIP(self):
        self.getNewIPBtn().click()

    def clickNewIPItem(self):
        pass

    def clickFetch(self):
        self.getFetchItem().click()

    def clickBurgerMenu(self):
        self.getBurgerMenuBtn().click()

    def clickDownloadReport(self):
        self.getReport().click()

    def downloadTheReport(self):
        self.clickBurgerMenu()
        self.clickDownloadReport()

    def passTheFirstStep(self):
        if 'Click here' in str(self.yourip_locator.TOUR_TOOLTIP):
            self.clickNewIP()

    def passTheSecondStep(self):
        if 'belong to' in str(self.yourip_locator.TOUR_TOOLTIP):
            self.clickFetch()

    def passTheThirdStep(self):
        if 'Does this patent' in str(self.yourip_locator.TOUR_TOOLTIP):
            self.search_page.clickSaveFamilyInTour()

    def passTheTour(self):
        self.passTheFirstStep()
        self.passTheSecondStep()
        self.passTheThirdStep()
