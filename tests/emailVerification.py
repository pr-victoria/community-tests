# import poplib
# import email
# import quopri
# import HTMLParser
#
# pop3server = 'pop.gmail.com'
# username = 'testqweeco001@gmail.com'
# password = '123456789qasw1'
#
# # pop3server = poplib.POP3_SSL(pop3server)  # open connection
# # print(pop3server.getwelcome())  # show welcome message
# # pop3server.user(username)
# # pop3server.pass_(password)
# # pop3info = pop3server.stat()  # access mailbox status
# # mailcount = pop3info[0]  # total email
# # print("Total no. of Email : ", mailcount)
# # print("\n\nStart Reading Messages\n\n")
# # for i in range(mailcount):
# #     for message in pop3server.retr(i + 1)[1]:
# #         print(message)
# # pop3server.quit()
# #
# import imaplib
#
#
# class parseLinks(HTMLParser.HTMLParser):
#     def handle_starttag(self, tag, attrs):
#         global global_futures_fair_value
#         if tag == 'a':
#             for name, value in attrs:
#                 if name == 'href':
#                     print name
#                     print value
#
#
# # M = imaplib.IMAP4_SSL('imap.gmail.com')
# pop3server = poplib.POP3_SSL(pop3server)
# print(pop3server.getwelcome())  # show welcome message
# pop3server.user(username)
# pop3server.pass_(password)
# pop3info = pop3server.stat()  # access mailbox status
# mailcount = pop3info[0]  # total email
# print("Total no. of Email : ", mailcount)
#
# msg = email.message_from_string(msg_data[0][1])
#
# url_name = 'Click Here'
# html_text = msg.get_payload(0)
#
# msg = str(msg.get_payload()[0])
# msg = quopri.decodestring(msg)
#
# linkParser = parseLinks()
# linkParser.feed(msg)