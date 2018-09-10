from selenium.webdriver.common.by import By

class YourIPLocators(object):
    # Buttons
    NEWIP_BTN = (By.ID, 'burgerStep')
    NEWIP_LIST = (By.CSS_SELECTOR, '.hamburger-menu-panel.ng-scope')
    NEWIP_ITEM = (By.XPATH, "//a[@class='ng-binding']")
    FETCH = (By.ID, 'fetchIpLink')
    NEW_ENQUIRY_BTN = (By.XPATH, '[ng-click="vm.newIp()"]')
    HAMB_MENU_BTN = (By.CSS_SELECTOR, '.icon.icon-menu')
    HAMB_MENU_REPORT = (By.XPATH, '[ng-click="vm.downloadExportedFile()"]')
    #Filters
    IP_TYPE_SELECT = 'vm.matterType'
    JURISDICTION_SELECT = 'vm.defining'
    STATUS_SELECT = 'vm.status'
    SEARCH_INPUT = 'vm.fulltext'
    # TIME_30 = (By.CSS_SELECTOR, '.choose-field-list__item')[0]
    # TIME_90 = (By.CSS_SELECTOR, '.choose-field-list__item')[1]
    # TIME_365 = (By.CSS_SELECTOR, '.choose-field-list__item')[2]
    # TIME_ALL = (By.CSS_SELECTOR, '.choose-field-list__item')[3]
    # TIME_RANGE = (By.CSS_SELECTOR, '.choose-field-list__item')[4]
    START_DATE = 'vm.startDate'
    END_DATE = 'vm.endDate'
    SHOW_TASKS_CHBOX = 'vm.showTasks'
    BUDGET_FILTER_1 = (By.CSS_SELECTOR, '.budget-filter__one')
    BUDGET_FILTER_2 = (By.CSS_SELECTOR, '.budget-filter__two')
    BASE_CURRENCY = 'vm.baseCurrency'
    CURRENCY_ITEM = (By.CSS_SELECTOR, '.ui-select-choices-row')
    ORDERING = 'vm.ordering'
    ONBOARDING_TILE = (By.CSS_SELECTOR, '.chat-lp-message')
    ONBOARDING_CROSS_ICN = (By.CSS_SELECTOR, '.chat-lp-message__cancel')
    ONBOARDING_LINK = (By.CSS_SELECTOR, '.chat-lp-message__link')
    TOUR_TOOLTIP = (By.CSS_SELECTOR, '.popover-content.tour-step-content')
    BORDERED_STEP = (By.CSS_SELECTOR, '.ui-tour-active-step')
    EMPTY_RESULT_PLACEHOLDER = (By.CSS_SELECTOR, '.empty-result')
    CREATE_ENQUIRY = (By.XPATH, '[ng-click="Navigation.go("community.wizard")"]')
    # Family tile
    EDITABLE_TITLE = (By.CSS_SELECTOR, '.editable-title__container.ng-hide')
    ADD_JURISDICTION = (By.CSS_SELECTOR, '.enquiries__new-entity.ng-scope')
    ADD_JURISDICTION_SELECT = (By.CSS_SELECTOR, '.family-member-new__select')
    SAVE_TITLE_BTN = (By.XPATH, "//button[contains(text(), 'Save')]")
    CANCEL_TITLE_BTN = (By.XPATH, "//span[contains(text(), 'Cancel')]")