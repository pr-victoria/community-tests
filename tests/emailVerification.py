import poplib

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import unittest
import pytest

# class TestEmailVerification(unittest.TestCase):

    # @pytest.mark.run
    # def test_Email(self):
    #     self.driver = webdriver.Firefox(executable_path='.//geckodriver')
    #     self.driver.implicitly_wait(3)
    #     self.driver.get("http://www.gmail.com")
    #
    #
    #     loginBox = self.driver.find_element_by_name('identifier')
    #     loginBox.send_keys('prvict.work@gmail.com')
    #     loginBtn = self.driver.find_element_by_id('identifierNext')
    #     loginBtn.click()
    #     time.sleep(1)
    #     pwBox = self.driver.find_element_by_name('password')
    #     pwBox.send_keys('!')
    #     time.sleep(1)
    #     pwBtn = self.driver.find_element_by_id('passwordNext')
    #     pwBtn.click()
    #     time.sleep(3)

    # def qyt_rec_mail():
    #     print('Connecting...')
    #     server = poplib.POP3('pop.gmail.com')
    #     server.user('testqweeco001@gmail.com')
    #     server.pass_('123456789qasw1')
    #
    #     try:
    #         print(server.getwelcome())
    #         msgCount, msgBytes = server.stat()
    #         print('There are', msgCount, 'mail message in', msgBytes, 'bytes')
    #         print(server.list())
    #
    #         for i in range(msgCount):
    #             hdr, message, octets = server.retr(i + 1)
    #             mail_file_name = '_' + str(i + 1) + '.txt'
    #             mail_file = open(mail_file_name, 'wb')
    #             for line in message:
    #                 mail_file.write(line)
    #             mail_file.close()
    #             print(mail_file_name + ' Received!!!')
    #     finally:
    #         server.quit()
    #     print('Bye.')