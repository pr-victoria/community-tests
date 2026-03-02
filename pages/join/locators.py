from selenium.webdriver.common.by import By


class SignUpFormLocators(object):

    FIRST_NAME = 'vm.firstName'
    LAST_NAME = 'vm.lastName'
    COMPANY = 'vm.company'
    EMAIL = 'vm.newEmail'
    PASSWORD = 'vm.newPassword'
    TERMS_LINK = (By.PARTIAL_LINK_TEXT, 'Terms of')
    TERMS_CHBOX = (By.CSS_SELECTOR, '.login-checkbox .checkbox__icon')
    TERMS_URL = 'https://communitystaging.pekama.com/about/terms/'
    TERMS_BLOCK = (By.CSS_SELECTOR, '.terms-panel')
    SUBMIT_BTN = (By.CSS_SELECTOR, '[cmnt-spinner-action="vm.signUp(signUpForm)"]')
    SUCCESS_MSG = (By.CSS_SELECTOR, '.login__result.ng-scope')
    HUBSPOT = (By.ID, 'hubspot-messages-iframe-container')


class LoginFormLocators(object):

    EMAIL = 'vm.email'
    PASSWORD = 'vm.password'
    SUBMIT = (By.CSS_SELECTOR, '[cmnt-spinner-action="vm.logIn(logInForm)"]')
    FIELDS_VALIDATION = (By.CSS_SELECTOR, '.field__error-item')
    WRONG_PWD_ERR = By.XPATH, "//div[@class='field__error-item'][contains(text(),'Wrong password')]"
    INVALID_PSW_ERR = (By.CSS_SELECTOR, '.form-errors__error.ng-binding')
    EMPTY_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'This field may not be blank.') "
                           "or contains(text(), 'is required') or contains(text(), 'can not be blank')]")
    INVALID_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'Enter a valid email address.')]")
    EXIST_EMAIL_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),"
                                 "'This email address is already in use.')]")
    SIZE_ERR = (By.XPATH, "//div[@class='field__error-item'][contains(text(),'Ensure this field has no more than') "
                          "or contains(text(),'Ensure this value has at most')]")
    REMEMBER_ME = 'vm.rememberMe'
    RESET_PSW_LINK = (By.CSS_SELECTOR, '.form-actions__link')


class RestoreFormLocators(object):

    EMAIL = 'vm.resetEmail'
    BACK_BTN = (By.CSS_SELECTOR, '[ng-click="vm.showLoginForm()"]')
    SUBMIT = (By.CSS_SELECTOR, '[cmnt-spinner-action="vm.resetPassword(resetPasswordForm)"]')
    SUCCESS_MSG = (By.XPATH, "//div[@class='ng-scope'][contains(text(),'The password restoration "
                             "instructions has been sent')]")


class NewPasswordFormLocators(object):

    NEW_PASS = 'vm.password1'
    REPEAT_PASS = 'vm.password2'
    SUBMIT_NEW_PASS = (By.CSS_SELECTOR, '[cmnt-spinner-action="vm.reset(resetForm)"]')
    PASSWORD_MATCH_ERR = (By.CSS_SELECTOR, '.form-errors__error.ng-binding.ng-scope')


class RegexStrings(object):

    CONFIRM_EMAIL_URL = 'https://(\w+)\.pekama\.com/accounts/confirm/([\w/-]*)'
    RESET_PASSWORD_URL = 'https://(\w+)\.pekama\.com/accounts/password/reset/([\w/-]*)'
