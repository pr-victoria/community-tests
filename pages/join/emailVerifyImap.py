import imaplib
import email
import re

class EmailChecking():

    server = 'imap.gmail.com'
    username = 'testqweeco001@gmail.com'
    password = '123456789qasw1'
    mailbox = imaplib.IMAP4_SSL(server)

    def getURLfromEmail(self, regex_url):
        try:
            self.mailbox.login(self.username, self.password)
            self.mailbox.select()
            typ, data = self.mailbox.search(None, 'ALL')
            print(typ, data)
            for num in data[0].split():
                typ, data = self.mailbox.fetch(num, '(RFC822)')
                msg = email.message_from_bytes(data[0][1])
                for part in msg.walk():
                    if part.get_content_type() == 'text/plain':
                        text = part.get_payload(decode=True)
                        urls = re.findall(regex_url, str(text).replace("\\r\\n", ""))
                        url = 'https://%s.pekama.com/accounts/password/reset/%s' % urls[0]
                        self.mailbox.store(num, '+FLAGS', '\\Deleted')
                        return url
        finally:
            self.mailbox.expunge()
            self.mailbox.close()
            self.mailbox.logout()