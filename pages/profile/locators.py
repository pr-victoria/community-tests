from selenium.webdriver.common.by import By

class ProfileLocators(object):

    TEAM_NAME = By.CSS_SELECTOR, '.profile-header-user__company'
    TEAM_SELECT = By.CSS_SELECTOR, '[ng-model="vm.primaryOrg"]'
    TEAM_LIST_ITEM = By.CSS_SELECTOR, '.option'
    PRIMARY_NAME = By.CSS_SELECTOR, '.profile-header-user__name'
    # TABS
    PROFILE_TAB = By.CSS_SELECTOR, "[href='\/profile\/team']"
    SERVICES_TAB = By.CSS_SELECTOR, "[href='\/profile\/services']"
    TEAM_MEMBERS_TAB = By.CSS_SELECTOR, "[href='\/profile\/members']"
    ATTORNEYS_TAB = By.CSS_SELECTOR, "[href='\/profile\/attorneys']"
    # Profile tab
    WEBSITE_PLC = By.CSS_SELECTOR, "[ng-show='vm.isWebsitePlcVisible']"
    WEBSITE_INPUT = By.CSS_SELECTOR, "[ng-model='vm.profile.website']"
    DESCRIPTION_PLC = By.CSS_SELECTOR, "[ng-show='vm.isDescriptionPlcVisible']"
    DESCRIPTION_INPUT = By.CSS_SELECTOR, '[ng-model="vm.profile.description"]'
    EXPERTISE_PLC = By.CSS_SELECTOR, "[ng-show='vm.isCompetencePlcVisible']"
    EXPERTISE_INPUT = By.CSS_SELECTOR, '[ng-model="vm.profile.competence"]'
    COMPETENCE_FORM_SAVE_BTN = By.CSS_SELECTOR, "[name='competenceForm'] [type='button']"
    ORG_FORM_SAVE_BTN = By.CSS_SELECTOR, "[name='organizationForm'] [type='button']"
    BUTTON_SPINNER = By.CSS_SELECTOR, '.icon-spinner'
    INVALID_URL_ERROR = By.XPATH, "//div[@class='field__error-item'][contains(text(),'Enter a valid URL.')]"
    BOOST_YOUR_PROFILE_LINK = By.CSS_SELECTOR, "[ng-click='vm.boostScore()']"
    BOOST_MW_NEW_CASE_BTN = By.CSS_SELECTOR, "[ng-click='vm.startNewCase()']"
    BOOST_MW_INVITE_ATTORNEY_BTN = By.CSS_SELECTOR, ".boost-list [ng-click='vm.referAnAttorney()']"
    BOOST_MW_INVITE_TM_BTN = By.CSS_SELECTOR, "[ng-click='vm.inviteMember()']"
    ATTORNEY_MW_INVITE_BTN_1 = By.CSS_SELECTOR, ".modal [ng-click='vm.next()']"
    ATTORNEY_MW_INVITE_BTN_2 = By.CSS_SELECTOR, ".modal [ng-click='vm.invite()']"
    ATTORNEY_MW_EMAIL_INPUT = By.ID, 'attorneyEmail'
    ATTORNEY_MW_MESSAGE_TEXT = By.ID, 'inviteMessage'
    DEFAULT_MSG_CONFIRMATION_NO_BTN = By.XPATH, "//button[contains(text(),'No, let me change the message')]"
    DEFAULT_MSG_CONFIRMATION_YES_BTN = By.XPATH, "//button[contains(text(),'Yes, I'm sure')]"
    # Services tab
    SERVICE_FORM = By.CSS_SELECTOR, '.field-group-flex-list.service-form'
    IP_TYPE = '.field-group-flex__item:nth-of-type(1) '
    SERVICE = '.field-group-flex__item:nth-of-type(2) '
    JURISDICTION = '.field-group-flex__item:nth-of-type(3) '
    HANDLING_MEMBER = '.field-group-flex__item:nth-of-type(4) '
    SERVICE_SELECTS = By.CSS_SELECTOR, '[name=addService] .selectize-input'
    ITEM = By.CSS_SELECTOR, '.ui-select-choices-row-inner'
    ADD_BTN = By.CSS_SELECTOR, '[name] .button_autoresponder:not(.button_hide-opacity)'
    EDIT_BTN = By.CSS_SELECTOR, "[name=editServiceFrom] .button:not(.button_hide-opacity) .icon-edit"
    REMOVE_BTN = By.CSS_SELECTOR, "[name=editServiceFrom] .button:not(.button_hide-opacity) .icon-delete"
    CONFIRM_BTN = By.CSS_SELECTOR, "[name=editServiceFrom] .button:not(.button_hide-opacity) .icon-confirm"
    CANCEL_BTN = By.CSS_SELECTOR, "[name=editServiceFrom] .button:not(.button_hide-opacity) .icon-delete-line"
    DETAILS_LINK = By.CSS_SELECTOR, "[ng-if='vm\.placeholderIsVisible']"
    DETAILS_INPUT = By.CSS_SELECTOR, "[ng-model='vm\.newService\.description']"
    RESPONDER_CHBX = By.CSS_SELECTOR, ".service-form__checkbox"
    RESPONDER_TEXT = By.CSS_SELECTOR, "[ng-model='vm\.newService\.autoresponse_text'] p"
    PTO_CHARGES_PLEDGE = By.CSS_SELECTOR, "[ng-repeat='pledge in vm\.pledges\|orderBy\:\'id\'']:nth-of-type(1)"
    DISCOUNT_15_PLEDGE = By.CSS_SELECTOR, "[ng-repeat='pledge in vm\.pledges\|orderBy\:\'id\'']:nth-of-type(2)"
    MONEY_BACK_GUARANTEE_PLEDGE = By.CSS_SELECTOR, "[ng-repeat='pledge in vm\.pledges\|orderBy\:\'id\'']:nth-of-type(3)"
    MESSAGES_THROUGH_PEKAMA_PLEDGE = By.CSS_SELECTOR, "[ng-repeat='pledge in vm\.pledges\|orderBy\:\'id\'']:nth-of-type(4)"
    SCORE = By.CSS_SELECTOR, ".profile-header-score__value"
    # Team members tab
    DELETE_MEMBER_ICON = By.CSS_SELECTOR, ".members-item__remove.ng-scope"
    INVITE_MEMBER_BTN = By.ID, "inviteMemberButton"
    SEND_INVITE = By.CSS_SELECTOR, "[cmnt-spinner-action='vm.invite()']"
    EMAIL_INPUT = By.ID, "newFollowerEmail"
    INCREASED_MODAL = By.CSS_SELECTOR, "[ng-click='ok()']"
    ALREADY_A_MEMBER_MSG = By.XPATH, "//div[contains(text(),'Already a member')]"
    MEMBER_ROW = By.CSS_SELECTOR, ".members-item"
    CHECKBOX = By.CSS_SELECTOR, ".members-item__checkbox"