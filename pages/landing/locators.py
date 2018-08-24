from selenium.webdriver.common.by import By

class JedBotLocators(object):
    IP_PEKAMA_LINK = (By.CSS_SELECTOR, '.chat-lp-search__contacts')
    CHAT_ITEM_1 = (By.XPATH, "//p[contains(text(), 'I can show you how Pekama works but first I need t')]")
    CHAT_ITEM_2 = (By.XPATH, "//p[contains(text(),'Which company would you like to use?')]")
    CHAT_ITEM_3 = (By.XPATH, "//p[contains(text(),'Use the search box')]")
    CHAT_ITEM_4 = (By.XPATH, "//div[@class='family ng-scope']")
    CHAT_ITEM_5 = (By.XPATH, "//p[contains(text(), 'The first approaching national filing deadline')]")
    CHAT_ITEM_6 = (By.XPATH, "//p[contains(text(),'I think I found an EP validation')]")
    CHAT_ITEM_7 = (By.XPATH, "//p[contains(text(),'Here is how it is done:')]")
    CHAT_ITEM_8 = (By.XPATH, "//p[contains(text(),'If you expect more results')]")
    CHAT_ITEM_9 = (By.XPATH, "//p[contains(text(),'I’m just looking at public records')]")
    CHAT_ITEM_10 = (By.XPATH, "//p[contains(text(),'If this company has IP already')]")
    CHAT_ITEM_11 = (By.XPATH, "//p[contains(text(),'What's your full')]")
    CHAT_ITEM_12 = (By.XPATH, "//p[contains(text(),'What's your full')]")
    CHAT_ITEM_13 = (By.XPATH, "//p[contains(text(),'What's your full')]")
    CHAT_ITEM_14 = (By.XPATH, "//p[contains(text(),'What's your full')]")
    CHAT_ITEM_15 = (By.XPATH, "//p[contains(text(),'What's your full')]")
    CHAT_ITEM_16 = (By.XPATH, "//p[contains(text(),'What's your full')]")
    BTN_IPO = (By.XPATH, "//button[contains(text(),'I'm an IP Owner')]")
    BTN_UBER = (By.XPATH, "//button[contains(text(),'I work for an IP law firm')]")
    BTN_OWN = (By.XPATH, "//button[contains(text(),'Uber')]")
    BTN_IPL = (By.XPATH, "//button[contains(text(),'My own company')]")
    BTN_SHOW_UBER = (By.XPATH, "//button[contains(text(),'Ok, show me Uber's IP')]")
    SHOW_ADD_LINK = (By.XPATH, "//a[@class='ng-binding']")
    BTN_OK_FIND_MY_IP = (By.XPATH, "//button[contains(text(),'Ok, let's find my IP')]")
    BTN_NO_IP = (By.XPATH, "//button[contains(text(),'I don't have any IP yet')]")





