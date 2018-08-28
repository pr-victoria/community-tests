import imaplib
import email
import re

class EmailChecking():

    def getURLfromEmail(self, username, regex_url):

        server = 'imap.gmail.com'
        # username = 'testqweeco001@gmail.com'
        password = '123456789qasw1'
        mailbox = imaplib.IMAP4_SSL(server)

        try:
            mailbox.login(username, password)
            mailbox.select("INBOX")
            typ, data = mailbox.search(None, 'ALL')
            print(typ, data)
            id_list = data[0].split()
            print(id_list)
            print(len(id_list))
            if len(id_list) == 0:
                self.getURLfromEmail(username, regex_url)
                print("Called again")
            for num in data[0].split():
                typ, data = mailbox.fetch(num, '(RFC822)')
                msg = email.message_from_bytes(data[0][1])
                for part in msg.walk():
                    if part.get_content_type() == 'text/plain':
                        text = part.get_payload(decode=True)
                        urls = re.findall(regex_url, str(text).replace("\\r\\n", ""))
                        # urls = re.findall("https://(\w+)\.pekama\.com/accounts/password/reset/([\w/-]*)", str(text).replace("\\r\\n", ""))
                        reset_url = 'https://%s.pekama.com/accounts/password/reset/%s' % urls[0]
                        signup_url = 'https://%s.pekama.com/accounts/confirm/%s' % urls[0]
                        mailbox.store(num, 'X-GM-LABELS', '\\Trash')
                        # self.mailbox.store(num, '+FLAGS', '\\Deleted')
                        print(signup_url)
                        return signup_url
        finally:
            # self.mailbox.expunge()
            mailbox.close()
            mailbox.logout()

