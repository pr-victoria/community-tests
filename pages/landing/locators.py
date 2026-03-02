from selenium.webdriver.common.by import By


class LandingLocators(object):

    SEARCHBOX = By.ID, 'searchbox'
    SEARCHBTN = By.CSS_SELECTOR, 'button[cmnt-spinner-action]'
    AUTOCOMPLETE_ITEMS = By.CSS_SELECTOR, '#ac-applicants li'
    AUTOCOMPLETE = By.ID, 'ac-applicants'
    SEARCH_HEADER = By.ID, 'searchHeader'
    NOT_FOUND_EMAIL = By.NAME, 'email'
    NOT_FOUND_FIND_MY_IP_BTN = By.CSS_SELECTOR, '[name=emailForm] button'
    REQUEST_FULL_IP_BTN = By.CSS_SELECTOR, '[ng-click="vm.requestFullReport()"]'
    FIRST_NAME = By.CSS_SELECTOR, '.modal [name=first_name]'
    LAST_NAME = By.CSS_SELECTOR, '.modal [name=last_name]'
    COMPANY = By.CSS_SELECTOR, '.modal [name=company_name]'
    EMAIL = By.CSS_SELECTOR, '.modal [name=email]'
    OK_BTN = By.CSS_SELECTOR, '.modal [ng-click="vm.requestReport()"]'
    CONFIRM_OK_BTN = By.CSS_SELECTOR, '.modal [ng-click="ok()"]'
    CANCEL = By.CSS_SELECTOR, '.modal [ng-click="$dismiss()"]'
