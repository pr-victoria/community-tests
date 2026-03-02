from selenium.webdriver.common.by import By


class MeLocators(object):

    # About me
    FIRST_NAME = By.NAME, 'first_name'
    LAST_NAME = By.NAME, 'last_name'
    CHANGE_PWD_LINK = By.CSS_SELECTOR, "[name='accountForm'] .form-actions__link"
    SAVE_BTN = By.CSS_SELECTOR, '[ng-click="vm.save()"]'
    OLD_PWD = By.NAME, 'original_password'
    NEW_PWD = By.NAME, 'password1'
    REPEAT_PWD = By.NAME, 'password2'
    SAVE_NEW_PWD_BTN = By.CSS_SELECTOR, '[cmnt-spinner-action="vm.changePassword(passwordChangeForm)"]'
