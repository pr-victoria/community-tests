from selenium.webdriver.common.by import By

class YourIPLocators(object):
    # Buttons
    NEWIP_BTN = (By.ID, 'burgerStep')
    NEWIP_LIST = (By.CSS_SELECTOR, '.hamburger-menu-panel.ng-scope')
    NEWIP_ITEM = (By.XPATH, "//a[@class='ng-binding']")
    FETCH = (By.ID, 'fetchIpLink')
    NEW_ENQUIRY_BTN = (By.CSS_SELECTOR, "[ng-click='vm\.newIp\(\)']")
    HAMB_MENU_BTN = (By.CSS_SELECTOR, '.icon.icon-menu')
    HAMB_MENU_REPORT = (By.XPATH, '[ng-click="vm.downloadExportedFile()"]')
    # Filters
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
    CURRENCY_ITEM = (By.CSS_SELECTOR, '.option')
    ORDERING = 'vm.ordering'
    TOTAL_LABEL = (By.CSS_SELECTOR, '.showing__title')
    ONBOARDING_TILE = (By.CSS_SELECTOR, '.chat-lp-message')
    ONBOARDING_CROSS_ICN = (By.CSS_SELECTOR, '.chat-lp-message__cancel')
    ONBOARDING_LINK = (By.CSS_SELECTOR, '.chat-lp-message__link')
    TOUR_TOOLTIP = (By.CSS_SELECTOR, '.popover-content.tour-step-content')
    BORDERED_STEP = (By.CSS_SELECTOR, '.ui-tour-active-step')
    EMPTY_RESULT_PLACEHOLDER = (By.CSS_SELECTOR, '.empty-result')
    CREATE_ENQUIRY = (By.XPATH, '[ng-click="Navigation.go("community.wizard")"]')
    # Family tile
    FAMILY_TILE = (By.CSS_SELECTOR, ".family")
    EDITABLE_TITLE = (By.XPATH, "//input[@name='title']")
    ADD_JURISDICTION = (By.CSS_SELECTOR, '.enquiries__new-entity.ng-scope')
    ADD_JURISDICTION_SELECT = 'family.$newJurisdiction'
    JURISDICTION_ITEM = (By.CSS_SELECTOR, ".option")
    SAVE_JURISD_BTN = (By.CSS_SELECTOR, '[cmnt-spinner-action="vm.addMember(family)"]')
    CANCEL_JURISD_BTN = (By.CSS_SELECTOR, ".family-member-new__cancel")
    EDIT_TITLE_BTNS = (By.CSS_SELECTOR, '[ng-show="editing"]')
    SAVE_TITLE_BTN = (By.XPATH, "//button[contains(text(), 'Save')]")
    CANCEL_TITLE_BTN = (By.XPATH, "//span[contains(text(), 'Cancel')]")
    FIRST_FAMILY_MEMBERS = (By.CSS_SELECTOR, '.families__family:nth-child(1) .family-member-jurisdiction')
    FAMILY_MEMBERS = (By.CSS_SELECTOR, '.family-member-jurisdiction')
    HIDDEN_MEMBERS = (By.CSS_SELECTOR, '.family-member.ng-hide')
    VALIDATE_BTN = (By.XPATH, "//button[contains(text(), 'Validate')]")
    NATIONALISE_BTN = (By.XPATH, "//button[contains(text(), 'Nationalise')]")
    MEMBER_CHBOX = (By.CSS_SELECTOR, '.family-member-jurisdiction__checkbox')
    TASK_BTN = (By.CSS_SELECTOR, '.enquiries__new-entity_enquiry')
    TASK_TITLE = 'vm.task.title'
    EDITABLE_TASK_TITLE = (By.CSS_SELECTOR, ".task-header__input")
    EXISTING_ATTORNEY_PRICE = 'vm.supplier_budget.amount'
    EXISTING_ATTORNEY_PRICE_INPUT = By.CSS_SELECTOR, '.extra-button-panel__input'
    PEKAMA_PRICE = 'vm.number.amount'
    PEKAMA_PRICE_INPUT = By.CSS_SELECTOR, '.extra-button-panel__input'
    TASK_MULTIPLIER = By.CSS_SELECTOR, '.task-header__multiplier'
    MULTIPLIER_INPUT = 'vm.multiplier'
    MW_MULTIPLIER_CHANGE_BTN = By.CSS_SELECTOR, '.button_color_darkblue'
    FAMILY_HAMBURGER_MENU = By.CSS_SELECTOR, '.family-header .hamburger-menu__button_menu'
    FAMILY_MENU_ITEM = By.CSS_SELECTOR, '.family-header .hamburger-menu-panel__item'
    MEMBER_HAMBURGER_MENU = By.CSS_SELECTOR, '.family-member-status .hamburger-menu__button_menu'
    MEMBER_MENU_ITEM = By.CSS_SELECTOR, '.family-member-status .hamburger-menu-panel__item'
    CONFIRM_MODAL_YES_BTN = By.CSS_SELECTOR, '[ng-click="save()"]'
    CONFIRM_MODAL_NO_BTN = By.CSS_SELECTOR, '[ng-click="close()"]'
    TASK_TOGGLE_YES = By.CSS_SELECTOR, '[tooltip="Budget for this task"]'
    TASK_TOGGLE_MAYBE = By.CSS_SELECTOR, '[tooltip="Tentatively budget for this task"]'
    TASK_TOGGLE_NO = By.CSS_SELECTOR, '[tooltip="Discard this task"]'
    TASK_DEADLINE = By.CSS_SELECTOR, '.task-header-options__date'
    DEADLINE_PICKER_TODAY = By.XPATH, ".//td[@class='ng-binding ng-scope today']"
    DISCUSS_BTN = By.CSS_SELECTOR, ".task-header__get-quotations"


