import gmail

email = "ashishansh2908@gmail.com" # enter mail id here
pwd = ""  # create app pass in given gmail account and write here


def send_acn_cred(uemail, usub, utext):
    con = gmail.GMail(email, pwd)
    msg = gmail.Message(to=uemail, subject=usub, text=utext)
    con.send(msg)


def send_close_otp(uemail, usub, utext):
    con = gmail.GMail(email, pwd)
    msg = gmail.Message(to=uemail, subject=usub, text=utext)
    con.send(msg)
