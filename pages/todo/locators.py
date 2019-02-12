from selenium.webdriver.common.by import By


class TodoLocators(object):

    PATENTS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("patents")"]'
    TRADEMARKS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("trademarks")"]'
    DESIGNS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("trademarks")"]'
    OTHERS_FILTER = By.CSS_SELECTOR, '[ng-click="vm.matterTypeChanged("others")"]'
    STATUS = By.CSS_SELECTOR, '[ng-model="vm.status"]'
    SEARCH_FIELD = By.NAME, 'search'
    TIMEFRAME_30 = By.XPATH, ''
    SHOW_TASKS = By.CSS_SELECTOR, '.sub-filter-pane__item'
