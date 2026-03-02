from selenium.webdriver.common.by import By

class WizardLocators(object):
    # WIZARD
    EMPTY_FAMILY_NAME_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'Name is required.')]")
    EMPTY_TASK_TITLE_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'Title is required.')]")
    EMAIL_EXIST = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'this email address already exists')]")
    IPTYPE_SELECT = By.CSS_SELECTOR,'.select_maxwidth_250 .ui-select-toggle'
    IPTYPE_ITEM = By.CSS_SELECTOR,'.option'
    IP_FAMILY_NAME_INPUT = 'vm.projectTitle'
    ADD_JURISDICTION_BTN = By.CSS_SELECTOR,'.multiselect-header-values'
    SEARCH_JURISD_INPUT = By.CSS_SELECTOR, '.multiselect-search__text'
    JURISDICTION_ITEM = By.CSS_SELECTOR, '.multiselect-list__item'
    TASK_ITEM = By.CSS_SELECTOR, '.typeahead-match'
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
    ALL_ASSOCIATE_EMAILS = By.CSS_SELECTOR, '.expert-body-details__pane:nth-of-type(2) .expert-body-details__name'
    FIRST_NAME = By.NAME, 'first_name'
    LAST_NAME = By.NAME, 'last_name'
    PRACTICES_IN_SELECT = By.CSS_SELECTOR, '.ui-select-toggle.ng-valid-parse'
    PRACTICES_IN_ITEM = By.CSS_SELECTOR, '.option'
    LOGO = By.CSS_SELECTOR, '.expert-body-userpic__icon'
    ADD_JURISD_ICON = By.XPATH, '[ng-click="vm.addJurisdiction()"]'
    JURISDICTION = By.CSS_SELECTOR, ".multiselect-header-values__item .ng-binding"
    TRASH_ICON = By.CSS_SELECTOR, 'icon-delete'
    CANCEL_BTN = By.XPATH, '[ng-click="vm.cancel()"]'
    ADD_BTN = By.CSS_SELECTOR, "[cmnt-spinner-action='vm\.add\(vm\.associateForm\)']"
    ASSOCIATE_CHBX = By.CSS_SELECTOR, "[ng-if='vm\.associatesExpanded'] [ng-click='vm\.toggleSelection\(\)'] .checkbox__icon"
    EXPERTS_CHBX = By.CSS_SELECTOR, "[infinite-scroll] [ng-click='vm\.toggleSelection\(\)'] .checkbox__icon"
    ADD_TO_ENQUIRY_BTN = By.CSS_SELECTOR, '[cmnt-spinner-action="vm.addProfilesToCase()"]'
    SEND_CASE = By.CSS_SELECTOR, "[cmnt-spinner-action='vm.createEnquiry()']"
    CONVERSATION = By.CSS_SELECTOR, '.message__body'
    # ENQUIRY DETAIL
    # Header
    CANCEL_CROSS_ICN = By.CSS_SELECTOR, '.icons-menu-list_theme_white .ng-scope:nth-of-type(1)'
    EXPERTS_PLUS_ICN = By.CSS_SELECTOR, '.icons-menu-list_theme_white .ng-scope:nth-of-type(2)'
    ARCHIVE_ICN = By.CSS_SELECTOR, '.icons-menu-list_theme_white .ng-scope:nth-of-type(3)'
    CLONE_ICN = By.CSS_SELECTOR, '.icons-menu-list_theme_white .ng-scope:nth-of-type(4)'
    STATUS_LB = By.CSS_SELECTOR, '.select_theme_white:nth-child(4)'
    # Followers
    EDIT_PARTICIPANTS = '.case-conversation__edit'
    # Response-block
    MESSAGE_TAB = By.XPATH, "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Message')]"
    QUOTE_TAB = By.XPATH, "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Quote')]"
    INSTRUCT_TAB = By.XPATH, "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Instruct')]"
    REJECT_TAB = By.XPATH, "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Reject')]"
    WITHDRAW_TAB = By.XPATH, "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Withdraw')]"
    CONFIRM_TAB = By.XPATH, "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Confirm')]"
    COMPLETE_TAB = By.XPATH, "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Complete')]"
    ACTIVE_MESSAGE_TAB = By.XPATH, "//div[@class='response-block-tab ng-scope response-block-tab_active']" \
                                   "//div[@class='response-block-tab__name ng-scope'][contains(text(),'Message')]"
    ATTACH_BTN = By.CSS_SELECTOR, '.icon-attach-file'
    SUBMIT_MSG_ICO = By.CSS_SELECTOR, '.icon-arrow'
    SUBMIT_MSG_BTN = By.CSS_SELECTOR, "[cmnt-spinner-action='vm\.post\(priceForm\)']"
    MSG_AVATAR = By.CSS_SELECTOR, '.message__avatar'
    STATUS_MENU_ITEM = By.CSS_SELECTOR, '.hamburger-menu-panel__item'
    QUOTE_FIELD = By.CSS_SELECTOR, "[name='price']"
    MESSAGE = By.CSS_SELECTOR, ".message__text"