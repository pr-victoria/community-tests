import poplib
import email

pop3server = 'pop.gmail.com'
username = 'testqweeco001@gmail.com'
password = '123456789qasw1'

mailbox = poplib.POP3_SSL(pop3server)  # open connection

msg_body = 'Delivered-To: testqweeco001@gmail.com' +\
           'Received: by 2002:a67:3882:0:0:0:0:0 with SMTP id n2-v6csp2349069vsi;'+\
'        Fri, 24 Aug 2018 05:36:48 -0700 (PDT)'+\
'X-Google-Smtp-Source: ANB0VdYF9B6atejvasr9NliMHwtv0IAp/S7BoOfp2qfcl+7h/kf/AoFMboHGp+FHzVhLHXH5evzn'+\
'X-Received: by 2002:a0c:9664:: with SMTP id 33-v6mr1484709qvy.137.1535114208260;'+\
'        Fri, 24 Aug 2018 05:36:48 -0700 (PDT)'+\
'ARC-Seal: i=1; a=rsa-sha256; t=1535114208; cv=none;'+\
'        d=google.com; s=arc-20160816;'+\
'        b=v/oQBVOddnFmXuUldIYyeVwkPG3nJCNFeM3xO20YchF6sT7dCBmp6/x9GIwOLbwOBf'+\
'         z9VD/0L3zlg0zVPtiJu/RiAsivTFf3sL1KLvK694ehlzcY8LzjPNSEgErux/V64Ih2ad'+\
'         VbWm507uiY2oO3dHyWZjc0ZM9I5yvgwwVVDe4JtMb5IU7enidAW+hDcXVedsgpM/v0WY'+\
'         0XHfer8jKTN6a3/xRJSRhbdE7AlUudClqelFVysvgYZzxSBp1Tn1kqzN8U2x1mNHWjmB'+\
'         jkuM8o0sSavAb/4bRYGE+AQrKryX+1XIWKFGTcSS9dtrMtRe+D25zJ+Oww79b5JiiFts'+\
'         mqbA=='+\
'ARC-Message-Signature: i=1; a=rsa-sha256; c=relaxed/relaxed; d=google.com; s=arc-20160816;'+\
'        h=subject:message-id:to:reply-to:mime-version:from:date'+\
'         :dkim-signature:dkim-signature:arc-authentication-results;'+\
'        bh=3m2DoECZB2uYeYefNW74nptbXmStqCDEYQc3i2hHWJU=;'+\
'        b=y9tbcxnCnZ2Xpdih6dwWVBkskShLfD9yydfSyjuCPqSMCJM8pMyaKY9StSvVahEI4A'+\
'         C4wo3ko5ntynSSHHtdGjd2V1mpDXFc8+MVJLG/ye7DDk5ARMg4mWTbmsOaIbvovhdk4g'+\
'         OVWgPYLyGmaAcbTZJxQnGUgNq/JtC+8TwkNMvsQ07V2d+IYtGh8DWfytZ6pKfWImLqIy'+\
'         LVGJgTegfkMXMXPbuzHXhKd/oyFSIWNEMNvolQR390w8LjKLQ0U+tT18uhIcDMuQrvuU'+\
'         ezfHkZVYqXyKtiFnlyc6b8IrRkUbeS8s9ja5rLDi/VXLBZmXAHcmpDLHk/TE/XheN9fc'+\
'         +a6Q=='+\
'ARC-Authentication-Results: i=1; mx.google.com;'+\
'       dkim=temperror (no key for signature) header.i=@emstaging.pekama.com header.s=smtpapi header.b=nYOWjdFu;'+\
'       dkim=pass header.i=@sendgrid.info header.s=smtpapi header.b=UxPTzqR8;'+\
'       spf=pass (google.com: domain of bounces+1528369-f9b1-testqweeco001=gmail.com@sendgrid.net designates 50.31.45.242 as permitted sender) smtp.mailfrom="bounces+1528369-f9b1-testqweeco001=gmail.com@sendgrid.net"'+\
'Return-Path: <bounces+1528369-f9b1-testqweeco001=gmail.com@sendgrid.net>'+\
'Received: from o1.em.pekama.com (o1.em.pekama.com. [50.31.45.242])'+\
'        by mx.google.com with ESMTPS id u29-v6si3352253qtu.230.2018.08.24.05.36.48'+\
'        for <testqweeco001@gmail.com>'+\
'        (version=TLS1_2 cipher=ECDHE-RSA-CHACHA20-POLY1305 bits=256/256);'+\
'        Fri, 24 Aug 2018 05:36:48 -0700 (PDT)'+\
'Received-SPF: pass (google.com: domain of bounces+1528369-f9b1-testqweeco001=gmail.com@sendgrid.net designates 50.31.45.242 as permitted sender) client-ip=50.31.45.242;'+\
'Authentication-Results: mx.google.com;'+\
'       dkim=temperror (no key for signature) header.i=@emstaging.pekama.com header.s=smtpapi header.b=nYOWjdFu;'+\
'       dkim=pass header.i=@sendgrid.info header.s=smtpapi header.b=UxPTzqR8;'+\
'       spf=pass (google.com: domain of bounces+1528369-f9b1-testqweeco001=gmail.com@sendgrid.net designates 50.31.45.242 as permitted sender) smtp.mailfrom="bounces+1528369-f9b1-testqweeco001=gmail.com@sendgrid.net"'+\
'DKIM-Signature: v=1; a=rsa-sha1; c=relaxed/relaxed; '+\
'\td=emstaging.pekama.com; '+\
'\th=content-type:from:mime-version:reply-to:to:subject; s=smtpapi; '+\
'\tbh=yfa1YlT4Ke/KIXe3/KLQ/juwkEM=; b=nYOWjdFu1nlTv+AvnSIEmxPNBBKof'+\
'\tNoC54wUd6d0GotlO5ac6iYmxaOAwtXoVQPrnUNYFCZb8tKuDCKj5apurqXwHyM1h'+\
'\tkDlL2k30M9fXDu88IQKex6UMMQCsz1jlSmahfdNLpiVD3ZvI62yiUL6w8l2tpDqM'+\
'\tUfBqlOMND3E7pw='+\
'DKIM-Signature: v=1; a=rsa-sha1; c=relaxed/relaxed; d=sendgrid.info; '+\
'\th=content-type:from:mime-version:reply-to:to:subject:x-feedback-id; '+\
'\ts=smtpapi; bh=yfa1YlT4Ke/KIXe3/KLQ/juwkEM=; b=UxPTzqR8kK4WD/ey9R'+\
'\txfA8Nl4oSB4uYq11Rc7k50a5x7Wt4ybxD1cZTWcfmdUhwNo1VcDjo2VpzMi/jgJI'+\
'\tZpUGJPX0/jDBbuPF+dNK7evdVsb5Z2XKbLaphgg4gfKhAxi0/gt/OtZicx5GBFo6'+\
'\t6sMuP2OrIKk9ZAVxq+6x9g/kM='+\
'Received: by filter0013p3iad2.sendgrid.net with SMTP id filter0013p3iad2-15686-5B7FFBDF-6'+\
'        2018-08-24 12:36:47.228115944 +0000 UTC m=+571933.398714106'+\
'Received: from MTUyODM2OQ (ec2-34-241-248-217.eu-west-1.compute.amazonaws.com [34.241.248.217])'+\
'\tby ismtpd0007p1lon1.sendgrid.net (SG) with HTTP id Mmj0MZXjQAyHoom15E1Y5A'+\
'\tFri, 24 Aug 2018 12:36:47.142 +0000 (UTC)'+\
'Content-Type: multipart/alternative; boundary=cb488745a2d25dc04f55648f81171afc418ce3602b73cd2ee5ec4a83f980'+\
'Date: Fri, 24 Aug 2018 12:36:47 +0000 (UTC)'+\
'From: "Pekama Staging" <noreply@emstaging.pekama.com>'+\
'Mime-Version: 1.0'+\
'Reply-to: "Pekama Support" <project_pekama@qweeco.com>'+\
'To: testqweeco001@gmail.com'+\
'Message-ID: <20180824123647.54.17587@emstaging.pekama.com>'+\
'Subject: Password Restoration [Pekama]'+\
'X-SG-EID: 7/v/zbbBBfIkvfC2QZOlz1CIrB+yblLDlZV85XzfGSKjLJqUhq7ubCU+palXDkpO9vj5Mfz5uQmxGM'+\
' +A8S5yHrrJKA566Do6IukAKYDDsG7mEg1QmwypavQZun/7SkcuZOoKWB5Pc/PhLGDGDIiHzSGYLL9p'+\
' c0gHKvy39O6aMWAEL92TXUh6HZVRKhs6eIB9q3748/2fTdb9NfbJbcKs997gwYKhvMx7OGci1oJMXT'+\
' s71/8HWYq0/FeTywzuLcSw'+\
'X-SG-ID: E6HSO9ALfmDkz3+x6fFmRL1d/kNE1jjIDOwhLMyUJcdHX1j4b629UAl+F4Zy2SVI586ZJbDY7lZxI/'+\
' CIA0PRogqeeRAQLHY0S6fCq7gX750='+\
'X-Feedback-ID: 1528369:MAa2HJ9sZ/cpJrAsgGuqKxoSISGLmVxt4CUyJnzkfhg=:MAa2HJ9sZ/cpJrAsgGuqKxoSISGLmVxt4CUyJnzkfhg=:SG'+\
''+\
'--cb488745a2d25dc04f55648f81171afc418ce3602b73cd2ee5ec4a83f980'+\
'Content-Transfer-Encoding: quoted-printable'+\
'Content-Type: text/plain; charset=UTF-8'+\
'Mime-Version: 1.0'+\
''+\
'|=20=20'+\
'=20=20'+\
'---=20=20'+\
'|'+\
''+\
'## Password Restoration'+\
''+\
"You've received this e-mail because you requested to reset the password for"+\
'your user account. Press the button bellow to complete restoration.'+\
''+\
'|  [Reset Password](https://communitystaging.pekama.com/accounts/password/r='+\
'ese'+\
't/NzE3MQ/4z0-0402edd89b2a0b90b701/)=20=20'+\
'---=20=20'+\
'=20=20'+\
'You may copy/paste this link into your browser: [ https://communitystaging.='+\
'pek'+\
'ama.com/accounts/password/reset/NzE3MQ/4z0-0402edd89b2a0b90b701/ ](https://='+\
'com'+\
'munitystaging.pekama.com/accounts/password/reset/NzE3MQ/4z0-0402edd89b2a0b9='+\
'0b7'+\
'01/)=20=20'+\
'=20=20'+\
'|=20=20'+\
'---=20=20'+\
'=20=20'+\
'Pekama'+\
''+\
''+\
'--cb488745a2d25dc04f55648f81171afc418ce3602b73cd2ee5ec4a83f980'+\
'Content-Transfer-Encoding: quoted-printable'+\
'Content-Type: text/html; charset=UTF-8'+\
'Mime-Version: 1.0'+\
''+\
'<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.='+\
'w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">'+\
'<html>'+\
'<head>'+\
'    <meta http-equiv=3D"Content-Type" content=3D"text/html" charset=3D"utf-='+\
'8">'+\
'    </head>'+\
''+\
'<body style=3D\'background:#f9f9f9; color:#373737; font-family:"Lucida Grand='+\
'e", "Lucida Sans Unicode", "Lucida Sans", Verdana, Tahoma, sans-serif; font='+\
"-size:16px'>"+\
'    <table style=3D"border-collapse:collapse; border-spacing:0; line-height='+\
':24px; margin:0; padding:0; width:100%" width=3D"100%">'+\
'        <tbody>'+\
'            <tr>'+\
'                <td valign=3D"top" style=3D"border-collapse:collapse">'+\
'                    <table style=3D"border-collapse:collapse; border-spacin='+\
'g:0; padding:0; width:100%" width=3D"100%">'+\
'                        <tbody>'+\
'                            <tr>'+\
'                                <td valign=3D"bottom" style=3D"border-colla='+\
'pse:collapse; padding:20px 16px 12px">'+\
'                                    <div style=3D"text-align:center" align='+\
'=3D"center">'+\
'                                        <!-- todo: insert logo -->'+\
'                                    </div>'+\
'                                </td>'+\
'                            </tr>'+\
'                        </tbody>'+\
'                    </table>'+\
'                </td>'+\
'            </tr>'+\
''+\
'            <tr>'+\
'                <td valign=3D"top" style=3D"border-collapse:collapse">'+\
'                    <table align=3D"center" style=3D"background:white; bord='+\
'er-collapse:collapse; border-radius:8px; border-spacing:0; margin-bottom:16='+\
'px; padding:0">'+\
'                        <tbody>'+\
'                            <tr>'+\
'                                <td style=3D"border-collapse:collapse; padd='+\
'ing:32px; vertical-align:top; width:546px" valign=3D"top" width=3D"546">'+\
'                                    <div style=3D"margin:0 auto; max-width:='+\
'600px">'+\
'                                        <div style=3D"background:white; bor='+\
'der-radius:8px; margin-bottom:16px">'+\
'=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20='+\
'=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20=20'+\
'    <h2 style=3D"color:#2ab27b; line-height:30px; margin:0 0 12px">Password='+\
' Restoration</h2>'+\
'<p style=3D\'font-family:"Lucida Grande", "Lucida Sans Unicode", "Lucida San='+\
's", Verdana, Tahoma, sans-serif; font-size:18px; line-height:24px; margin:0='+\
" 0 16px'>"+\
'=20=20=20=20'+\
"        You've received this e-mail because you requested to reset the pass="+\
'word for your user account. Press the button bellow to complete restoration.'+\
'=20=20=20=20'+\
'</p>'+\
''+\
'<div style=3D"margin:32px 0; text-align:center" align=3D"center">'+\
'    <table style=3D"background:#2AA4F5; border-collapse:separate; border-ra='+\
'dius:4px; border-spacing:0; display:inline-block; padding:8px 18px">'+\
'        <tbody>'+\
'            <tr>'+\
'                <td style=3D"border-collapse:collapse">'+\
'                    <a href=3D"https://communitystaging.pekama.com/accounts='+\
'/password/reset/NzE3MQ/4z0-0402edd89b2a0b90b701/" align=3D"center" target='+\
'=3D"_blank" style=3D"color:white; display:inline-block; font-size:20px; fon='+\
't-weight:normal; letter-spacing:1px; line-height:26px; text-decoration:none='+\
'">Reset Password</a>'+\
'                </td>'+\
'            </tr>'+\
'       </tbody>'+\
'   </table>'+\
'</div>'+\
''+\
'<p style=3D\'color:#aaa; font-family:"Lucida Grande", "Lucida Sans Unicode",='+\
' "Lucida Sans", Verdana, Tahoma, sans-serif; font-size:12px; line-height:20='+\
'px; margin:0 auto 32px; max-width:100%; text-align:center\' align=3D"center">'+\
'    You may copy/paste this link into your browser:'+\
''+\
'    <a href=3D"https://communitystaging.pekama.com/accounts/password/reset/='+\
'NzE3MQ/4z0-0402edd89b2a0b90b701/" align=3D"center" target=3D"_blank" style='+\
'=3D"color:#439fe0; font-weight:normal; text-decoration:none">'+\
'        https://communitystaging.pekama.com/accounts/password/reset/NzE3MQ/='+\
'4z0-0402edd89b2a0b90b701/'+\
'    </a>'+\
'</p>'+\
''+\
'                                       </div>'+\
'                                   </div>'+\
'                               </td>'+\
'                           </tr>'+\
'                       </tbody>'+\
'                   </table>'+\
'               </td>'+\
'            </tr>'+\
''+\
'            <tr>'+\
'               <td style=3D"border-collapse:collapse">'+\
'                    <table align=3D"center" style=3D"background:white; bord='+\
'er-collapse:collapse; border-spacing:0; color:#989ea6; margin-top:16px; pad='+\
'ding:0; width:100%" width=3D"100%">'+\
'                        <tbody>'+\
'                            <tr>'+\
'                                <td style=3D"border-collapse:collapse; heig='+\
'ht:5px" height=3D"5"></td>'+\
'                            </tr>'+\
'                            <tr>'+\
'                                <td style=3D"border-collapse:collapse; padd='+\
'ing:16px 8px 24px; text-align:center; vertical-align:top" align=3D"center" ='+\
'valign=3D"top">'+\
'                                    <div style=3D"margin:0 auto; max-width:='+\
'600px">'+\
'                                        <p style=3D\'font-family:"Lucida Gra='+\
'nde", "Lucida Sans Unicode", "Lucida Sans", Verdana, Tahoma, sans-serif; fo='+\
"nt-size:12px; line-height:20px; margin:16px 0'>Pekama</p>"+\
'                                    </div>'+\
'                                </td>'+\
'                            </tr>'+\
'                        </tbody>'+\
'                    </table>'+\
'                </td>'+\
'            </tr>'+\
'        </tbody>'+\
'    </table>'+\
''+\
'<img src=3D"https://u1528369.ct.sendgrid.net/wf/open?upn=3DFhKIrNJz0J-2FLui='+\
'-2BhorTXHQ9Z-2F4kSD5ANt3zKxMXM2XXQIUnaL2oQkHrCKTm9rHgNBaapc06JSm4E-2BH-2Fd9='+\
'gYpV8cVu8wxvWs13FfFNJWrRdFMo40T2hggQ1ibSXuOiNuZnn46HBEnYehDY-2BgHws4T2Vl0xh='+\
'zweiyoo98i88xfVWIjRuJN7I69oUePzebFh6n-2BF0EMc2-2Bx6-2BYi6vdnZRFlHHSN6IBFwNz='+\
'rpkYFzYsjZeD3cbdQzYCC5HBiMo8TqY6nfdM5v1bkDOIetGB7-2BBkLs9-2Fv-2F1xGcsLa0QPM='+\
'-2Ba2Fk7IhPXAbt-2F1e8oH4Zz-2FKRqYf" alt=3D"" width=3D"1" height=3D"1" borde='+\
'r=3D"0" style=3D"height:1px !important;width:1px !important;border-width:0 ='+\
'!important;margin-top:0 !important;margin-bottom:0 !important;margin-right:='+\
'0 !important;margin-left:0 !important;padding-top:0 !important;padding-bott='+\
'om:0 !important;padding-right:0 !important;padding-left:0 !important;"/>'+\
'</body>'+\
'</html>'+\
''+\
'--cb488745a2d25dc04f55648f81171afc418ce3602b73cd2ee5ec4a83f980--'


try:
    print(mailbox.getwelcome())  # show welcome message
    mailbox.user(username)
    mailbox.pass_(password)
    numMessages = len(mailbox.list()[1])
    print("Total no. of Email : ", numMessages)
    for i in range(numMessages):
        for message in mailbox.retr(i + 1)[1]:
    #         print(message)
            msg = email.message_from_bytes(message)
            print(msg.is_multipart())
            for part in msg.walk():
                pass
        # print(part.get_content_type())
        # if part.get_content_type() == 'text/plain':
        #     print(part.get_payload())
finally:
        # print(type(message))
    mailbox.quit()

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