import imaplib
import email
import re


class EmailChecking():

    def get_url_from_email_imap(self, username, regex_url):
        server = 'imap.gmail.com'
        password = '123456789qasw1'
        mailbox = imaplib.IMAP4_SSL(server)

        if "reset" in regex_url:
            url = 'https://%s.pekama.com/accounts/password/reset/%s'
        elif "confirm" in regex_url:
            url = 'https://%s.pekama.com/accounts/confirm/%s'

        try:
            mailbox.login(username, password)
            mailbox.select("INBOX")
            typ, data = mailbox.search(None, 'ALL')
            print(typ, data)
            id_list = data[0].split()
            print(id_list)
            print(len(id_list))
            if len(id_list) == 0:
                self.get_url_from_email_imap(username, regex_url)
                print("There's no any email in your mailbox. Function recalled")
            for num in data[0].split():
                typ, data = mailbox.fetch(num, '(RFC822)')
                msg = email.message_from_bytes(data[0][1])
                for part in msg.walk():
                    if part.get_content_type() == 'text/plain':
                        text = part.get_payload(decode=True)
                        urls = re.findall(regex_url, str(text).replace("\\r\\n", ""))
                        url = str(url) % urls[0]
                        mailbox.store(num, 'X-GM-LABELS', '\\Trash')
                        print(url)
                        return url
        finally:
            mailbox.close()
            mailbox.logout()

    # TODO: Improve mail cleaning