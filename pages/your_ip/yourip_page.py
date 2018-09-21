import time
from pages.your_ip.locators import *
from pages.navigation_on_page import NavigationOnPage
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.search_page import SearchPage

class YourIPPage():

    def __init__(self, driver):
        self.driver = driver
        self.yourip_locator = YourIPLocators
        self.search_page = SearchPage(self.driver)
        self.wait = WebDriverWait(driver, 15)

    def find_element_by_model(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, "[ng-model='%s']" % selector)

    def getEmptyPlaceholder(self):
        return self.driver.find_element(*self.yourip_locator.EMPTY_RESULT_PLACEHOLDER)

    def getOnboardFindAllLink(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_LINK)[0]

    def getOnboardBookConsult(self):
        return self.driver.find_elements(*self.yourip_locator.ONBOARDING_LINK)[1]

    def getCrossOnboardIcon(self):
        return self.driver.find_element(*self.yourip_locator.ONBOARDING_CROSS_ICN)

    def getNewIPBtn(self):
        return self.driver.find_element(*self.yourip_locator.NEWIP_BTN)

    def getNewIPList(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.NEWIP_LIST))

    def getNewIPItem(self):
        return self.driver.find_elements(*self.yourip_locator.NEWIP_ITEM)

    def getFetchItem(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.FETCH))

    def getNewEnquiryBtn(self):
        return self.driver.find_element(*self.yourip_locator.NEW_ENQUIRY_BTN)

    def getBurgerMenuBtn(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_BTN)

    def getReport(self):
        return self.driver.find_element(*self.yourip_locator.HAMB_MENU_REPORT)

    def getActiveStep(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.BORDERED_STEP))

    def getTotalLabel(self):
        return  self.wait.until(EC.visibility_of_element_located(self.yourip_locator.TOTAL_LABEL))

    def getFamilies(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_TILE)

    def getEditableTitle(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.EDITABLE_TITLE))

    def getEditTitleBTNS(self):
        return self.driver.find_elements(*self.yourip_locator.EDIT_TITLE_BTNS)

    def getNewJurisdiction(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self.yourip_locator.ADD_JURISDICTION))[0]

    def getJurisdictionSelect(self):
        return self.find_element_by_model(self.yourip_locator.ADD_JURISDICTION_SELECT)

    def clickJurisdictionSelect(self):
        self.getJurisdictionSelect().click()

    def clickNewJurisdictionLabel(self):
        self.getNewJurisdiction().click()

    def getItemsFromJurisdictionList(self):
        return self.driver.find_elements(*self.yourip_locator.JURISDICTION_ITEM)

    def selectJurisdictionFromList(self, jurisdiction):
        items = self.getItemsFromJurisdictionList()
        for item in items:
            if item.text == jurisdiction:
                item.click()
                break

    def getSaveJurisdiction(self):
        return self.driver.find_element(*self.yourip_locator.SAVE_JURISD_BTN)

    def saveJurisdiction(self):
        self.getSaveJurisdiction().click()

    def addNewJurisdiction(self,jurisdiction):
        self.clickNewJurisdictionLabel()
        self.clickJurisdictionSelect()
        self.selectJurisdictionFromList(jurisdiction)

    def isActiveStepClosed(self):
        return self.wait.until(EC.invisibility_of_element_located(self.yourip_locator.BORDERED_STEP))

    def enterFamilyTitle(self, title):
        self.getEditableTitle()[0].clear()
        self.getEditableTitle()[0].send_keys(title)

    def getSaveTitleBtn(self):
        return self.wait.until(EC.visibility_of_element_located(self.yourip_locator.SAVE_TITLE_BTN))

    def isSaveBtnInvisible(self):
        return self.wait.until_not(EC.visibility_of_all_elements_located(self.yourip_locator.SAVE_TITLE_BTN))

    def getCancelTitleBtn(self):
        return self.driver.find_element(*self.yourip_locator.CANCEL_TITLE_BTN)

    def clickSaveTitleBtn(self):
        self.getSaveTitleBtn().click()

    def clickCancelTitleBtn(self):
        self.getCancelTitleBtn().click()

    def clickActiveStep(self):
        self.getActiveStep().click()

    def clickFindAllLink(self):
        self.getOnboardFindAllLink().click()

    def clickNewIP(self):
        self.getNewIPBtn().click()

    def clickNewIPItem(self):
        self.getNewIPItem()[1].click()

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
        self.clickActiveStep()

    def passTheSecondStep(self):
        self.clickActiveStep()

    def passTheThirdStep(self):
        self.clickActiveStep()

    def passTheTour(self):
        self.passTheFirstStep()
        self.passTheSecondStep()
        self.passTheThirdStep()

    def createFamily(self):
        self.getTotalLabel()
        self.clickNewIP()
        self.clickNewIPItem()

    def get_all_family_members(self):
        return self.driver.find_elements(*self.yourip_locator.FAMILY_MEMBERS)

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