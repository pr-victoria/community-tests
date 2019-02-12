from selenium.webdriver.common.by import By

class ExpertsLocators(object):

    IP_TYPE = By.CSS_SELECTOR, '#profileFilters-matterType .ui-select-toggle'
    PRACTICES_IN = By.CSS_SELECTOR, '#profileFilters-defining .ui-select-toggle'
    SENDS_TO = By.CSS_SELECTOR, '#profileFilters-targetJurisdiction .ui-select-toggle'
    SEARCH_FIELD = By.NAME, 'search'
    START_DISCUSSING_BTN = By.CSS_SELECTOR, '[ng-click="vm.startNewProject()"]'
    SELECTED_NUMBER = By.CSS_SELECTOR, '.filter__selected-number'
    EXPERTS_TILE = By.CSS_SELECTOR, '.expert_selectable'

    EMPTY_LIKE = By.CSS_SELECTOR, '.icon-like-empty'
    ACTIVE_LIKE = By.CSS_SELECTOR, '.icon-like-active'
    FILLED_LIKE = By.CSS_SELECTOR, '.icon-like-fill'
