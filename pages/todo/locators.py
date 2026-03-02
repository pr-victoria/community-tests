from selenium.webdriver.common.by import By


class TodoLocators(object):

    PATENTS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("patents")"]'
    TRADEMARKS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("trademarks")"]'
    DESIGNS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("trademarks")"]'
    OTHERS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("others")"]'
    STATUS = By.CSS_SELECTOR, '[ng-model="vm.status"]'
    SEARCH_FIELD = By.NAME, 'search'
    TASK = By.CSS_SELECTOR, '.task-item__head'
    START_TALKING = By.CSS_SELECTOR, '[cmnt-spinner-action="vm.getQuotations(task)"]'
    ACTION = By.CSS_SELECTOR, '.case-handle .ui-select-match-text'
    DISCARD_TASK = By.CSS_SELECTOR, '.task-item__action_date .task-item__action-button'