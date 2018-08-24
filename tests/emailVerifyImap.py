import imaplib
import email
import re

server = 'imap.gmail.com'
username = 'testqweeco001@gmail.com'
password = '123456789qasw1'

mailbox = imaplib.IMAP4_SSL(server)
try:
    mailbox.login(username, password)
    mailbox.select()
    typ, data = mailbox.search(None, 'ALL')
    print(typ, data)
    for num in data[0].split():
        typ, data = mailbox.fetch(num, '(RFC822)')
        msg = email.message_from_bytes(data[0][1])
        for part in msg.walk():
            if part.get_content_type() == 'text/plain':
                text = part.get_payload(decode=True)
                urls = re.findall('https://(\w+)\.pekama\.com/accounts/password/reset/([\w/-]*)', str(text).replace("\\r\\n", ""))
                url = 'https://%s.pekama.com/accounts/password/reset/%s' % urls[0]
                print(url)
finally:
    mailbox.close()
    mailbox.logout()