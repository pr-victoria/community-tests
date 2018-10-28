from selenium.webdriver.common.by import By

class WizardLocators(object):
    # WIZARD
    EMPTY_FAMILY_NAME_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'Name is required.')]")
    EMPTY_TASK_TITLE_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'Title is required.')]")
    IPTYPE_SELECT = By.CSS_SELECTOR,'.select_maxwidth_250 .ui-select-toggle'
    IPTYPE_ITEM = By.CSS_SELECTOR,'.option'
    IP_FAMILY_NAME_INPUT = 'vm.projectTitle'
    ADD_JURISDICTION_BTN = By.CSS_SELECTOR,'.multiselect-header-values'
    SEARCH_JURISD_INPUT = By.CSS_SELECTOR, '.multiselect-search__text'
    JURISDICTION_ITEM = By.CSS_SELECTOR, '.multiselect-list__item'
    CLOSE_JURISD_MODAL = By.CSS_SELECTOR, '.multiselect-close'
    TASK_TITLE = By.NAME, 'taskTitle'
    SKIP_TASK = By.CSS_SELECTOR, "[cmnt-spinner-action='vm\.createFamily\(\)']"
    TASK_DUE_DATE = By.NAME, 'taskDueDate'
    DEADLINE_PICKER_TODAY = By.XPATH, ".//td[@class='ng-binding ng-scope today']"
    SKIP_QUOTES = By.CSS_SELECTOR, "[ng-hide='vm\.task']"
    ADD_EXPERTS_BTN = By.CSS_SELECTOR, ".button__icon.icon-plus"
    # Add experts
    YOUR_ASSOCIATES_PART = By.CSS_SELECTOR, "[ng-click='vm\.toggleAssociates\(\)']"
    EXPANDED_ASSOCIATES = By.CSS_SELECTOR, "[ng-if='vm\.associatesExpanded']"
    ADD_FOREIGN_ASSOCIATE = By.CSS_SELECTOR, '.experts-grid__item_add-new'
    PRACTICE_NAME = By.ID, 'name'
    EMAIL = By.ID, 'email'
    FIRST_NAME = By.NAME, 'first_name'
    LAST_NAME = By.NAME, 'last_name'
    PRACTICES_IN_SELECT = By.CSS_SELECTOR, '.ui-select-toggle.ng-valid-parse'
    PRACTICES_IN_ITEM = By.CSS_SELECTOR, '.option'
    LOGO = By.CSS_SELECTOR, '.expert-body-userpic__icon'
    ADD_JURISD_ICON = By.XPATH, '[ng-click="vm.addJurisdiction()"]'
    TRASH_ICON = By.CSS_SELECTOR, 'icon-delete'
    CANCEL_BTN = By.XPATH, '[ng-click="vm.cancel()"]'
    ADD_BTN = By.CSS_SELECTOR, "[cmnt-spinner-action='vm\.add\(vm\.associateForm\)']"
    ASSOCIATE_CHBX = By.CSS_SELECTOR, "[ng-if='vm\.associatesExpanded'] [ng-click='vm\.toggleSelection\(\)'] .checkbox__icon"
    EXPERTS_CHBX = By.CSS_SELECTOR, "[infinite-scroll] [ng-click='vm\.toggleSelection\(\)'] .checkbox__icon"
    ADD_TO_ENQUIRY_BTN = By.CSS_SELECTOR, '[cmnt-spinner-action="vm.addProfilesToCase()"]'
    SEND_CASE = By.CSS_SELECTOR, '.icon-email'
    INTRO_MESSAGE = By.CSS_SELECTOR, '.message__body'
#I am very pleased to introduce you to each other