# from tkinter import (
#     Tk,
#     Label,
#     Frame,
#     Entry,
#     Button,
#     messagebox,
#     Toplevel,
#     simpledialog,
#     filedialog,
# )
# from tkinter.ttk import Style, Treeview, Scrollbar
# from tkinter.ttk import Combobox
# import time
# from PIL import Image, ImageTk  # pip install pillow on cmd or terminal
# import random
# import generator
# import sqlite3
# import mailing
# from tkcalendar import Calendar
# from datetime import date
# import os, shutil, re

# generator.generate_tables()

# list_logos = [
#     "logo.jpg",
#     "logo1.jpg",
#     "logo2.png",
#     "logo3.jpg",
#     "logo4.jpg",
#     "logo5.png",
# ]

# root = Tk()
# root.state("zoomed")
# root.resizable(width=False, height=False)
# root.configure(bg="powder blue")


# def update_time():
#     dt = time.strftime("%A,%d-%b-%Y ⏰%r")
#     lbl_dt.config(text=dt)
#     root.after(1000, update_time)


# def update_logo():
#     logo = random.choice(list_logos)
#     img = Image.open(logo).resize((300, 150))
#     img_pil = ImageTk.PhotoImage(img, master=root)
#     lbl_logo.configure(image=img_pil)
#     lbl_logo.image = img_pil
#     root.after(1000, update_logo)


# def fp_frame():
#     def call_main_frame():
#         frm.destroy()
#         main_frame()

#     def reset():
#         e_acn.delete(0, "end")
#         e_email.delete(0, "end")
#         e_adhar.delete(0, "end")
#         e_acn.focus()

#     def send_otp():
#         uacn = e_acn.get()
#         uemail = e_email.get()
#         uadhar = e_adhar.get()

#         if len(uacn) == 0 or len(uemail) == 0 or len(uadhar) == 0:
#             messagebox.showerror("Forgot Password", "Empty fields are not allowed")
#             return

#         if not re.fullmatch(r"[a-zA-Z0-9_.]+@[a-zA-Z0-9]+\.[a-zA-Z]+", uemail):
#             messagebox.showerror("Forgot Password", "Incorrect format of email")
#             return

#         conobj = sqlite3.connect(database="bank.sqlite")
#         curobj = conobj.cursor()
#         query = "select name,email,password from account where acno=? and email=? and adhar=?"
#         curobj.execute(query, (uacn, uemail, uadhar))
#         row = curobj.fetchone()
#         if row == None:
#             messagebox.showerror("Password Recovery", "Record not found")
#             return
#         else:
#             otp = generator.generate_otp()
#             utext = f"""Dear {row[0]},
#             Kindly use otp {otp} to recover password of your account {uacn} in our bank.
            
#             Thanks,
#             ABC Bank,Noida
#             """
#             conobj.close()
#         try:
#             mailing.send_close_otp(row[1], "otp to recover password", utext)
#             messagebox.showinfo("Account", "otp has been sent to your mail")
#             attmpt = 1
#             while attmpt <= 3:
#                 uotp = simpledialog.askstring("OTP", "Enter OTP")
#                 if str(otp) == uotp:
#                     messagebox.showinfo("Password Recovery", row[2])
#                     break
#                 else:
#                     messagebox.showerror("Password Recovery", "invalid otp")
#                     attmpt += 1
#                     if attmpt == 4:
#                         messagebox.showerror(
#                             "Password Recovery",
#                             "max attamptes completed ,you need to resend otp",
#                         )
#         except:
#             msg = """Something went wrong
#                 Kindly check internet connectivity or mail id"""
#             messagebox.showerror("Account", msg)

#     frm = Frame(root, highlightbackground="black", highlightthickness=2)
#     frm.configure(bg="green")
#     frm.place(relx=0, rely=0.15, relwidth=1, relheight=0.75)

#     btn_back = Button(
#         frm,
#         text="back",
#         bg="powder blue",
#         command=call_main_frame,
#         font=("arial", 15, "bold"),
#         bd=5,
#     )
#     btn_back.place(relx=0, rely=0)

#     lbl_acn = Label(
#         frm, text="🔑ACN", font=("arial", 20, "bold"), bg="brown", fg="white"
#     )
#     lbl_acn.place(relx=0.3, rely=0.1)

#     e_acn = Entry(frm, font=("arial", 20, "bold"), bd=5)
#     e_acn.place(relx=0.4, rely=0.1)
#     e_acn.focus()

#     lbl_email = Label(
#         frm, text="Email", font=("arial", 20, "bold"), bg="brown", fg="white"
#     )
#     lbl_email.place(relx=0.3, rely=0.2)

#     e_email = Entry(frm, font=("arial", 20, "bold"), bd=5)
#     e_email.place(relx=0.4, rely=0.2)

#     lbl_adhar = Label(
#         frm, text="Adhar", font=("arial", 20, "bold"), bg="brown", fg="white"
#     )
#     lbl_adhar.place(relx=0.3, rely=0.3)

#     e_adhar = Entry(frm, font=("arial", 20, "bold"), bd=5)
#     e_adhar.place(relx=0.4, rely=0.3)

#     btn_otp = Button(
#         frm,
#         text="Send otp",
#         bg="powder blue",
#         command=send_otp,
#         font=("arial", 15, "bold"),
#         bd=5,
#     )
#     btn_otp.place(relx=0.45, rely=0.4)

#     btn_reset = Button(
#         frm,
#         text="Reset",
#         bg="powder blue",
#         command=reset,
#         font=("arial", 15, "bold"),
#         bd=5,
#     )
#     btn_reset.place(relx=0.55, rely=0.4)


# def customer_frame(cust_tup):
#     frm = Frame(root, highlightbackground="black", highlightthickness=2)
#     frm.configure(bg="pink")
#     frm.place(relx=0, rely=0.15, relwidth=1, relheight=0.75)

#     def logout():
#         frm.destroy()
#         main_frame()

#     def details():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.2, rely=0.2, relwidth=0.7, relheight=0.7)
#         ifrm.configure(bg="white")

#         lbl_title = Label(
#             ifrm,
#             text="This is details screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         conobj = sqlite3.connect(database="bank.sqlite")
#         curobj = conobj.cursor()
#         query = "select * from account where acno=?"
#         curobj.execute(query, (cust_tup[0],))
#         tup = curobj.fetchone()
#         conobj.close()

#         details = f"""
# {'Account no.':25}\n
# {'Customer Name':25}\n
# {'Customer Email':25}\n
# {'Customer Mob':25}\n
# {'Available Bal':25}\n
# {'Customer Adr':25}\n
# {'ACN Open Date':25}
# """
#         lbl_details = Label(
#             ifrm,
#             text=details,
#             font=(
#                 "arial",
#                 15,
#             ),
#             bg="white",
#             fg="black",
#             justify="left",
#         )
#         lbl_details.place(relx=0.2, rely=0.2)

#         details_values = f"""
# {tup[0]:>25}\n
# {tup[1]:>25}\n
# {tup[5]:>25}\n
# {tup[6]:>25}\n
# {tup[7]:>25}\n
# {tup[8]:>25}\n
# {tup[10]:>25}
# """
#         lbl_details_values = Label(
#             ifrm,
#             text=details_values,
#             font=(
#                 "arial",
#                 15,
#             ),
#             bg="white",
#             fg="purple",
#             justify="left",
#         )
#         lbl_details_values.place(relx=0.4, rely=0.2)

#     def edit():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.2, rely=0.2, relwidth=0.7, relheight=0.7)
#         ifrm.configure(bg="white")

#         lbl_title = Label(
#             ifrm,
#             text="This is edit details screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         conobj = sqlite3.connect(database="bank.sqlite")
#         curobj = conobj.cursor()
#         query = "select * from account where acno=?"
#         curobj.execute(query, (cust_tup[0],))
#         tup = curobj.fetchone()
#         conobj.close()

#         def edit_db():
#             uname = e_name.get()
#             uemail = e_email.get()
#             umob = e_mob.get()
#             uadr = e_adr.get()
#             uadhar = e_adhar.get()
#             upan = e_pan.get()
#             upass = e_pass.get()

#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "update account set name=?,password=?,adhar=?,mob=?,email=?,pan=?,adr=? where acno=?"

#             curobj.execute(
#                 query, (uname, upass, uadhar, umob, uemail, upan, uadr, cust_tup[0])
#             )
#             conobj.commit()
#             conobj.close()
#             messagebox.showinfo("Edit Details", "Details updated successfully")

#         lbl_name = Label(ifrm, text="Name", font=("arial", 15), bg="white")
#         lbl_name.place(relx=0.1, rely=0.1)

#         e_name = Entry(ifrm, bd=5, font=("arial", 15))
#         e_name.focus()
#         e_name.place(relx=0.1, rely=0.15)

#         lbl_email = Label(ifrm, text="Email", font=("arial", 15), bg="white")
#         lbl_email.place(relx=0.1, rely=0.3)

#         e_email = Entry(ifrm, bd=5, font=("arial", 15))
#         e_email.place(relx=0.1, rely=0.35)

#         lbl_mob = Label(ifrm, text="Mob", font=("arial", 15), bg="white")
#         lbl_mob.place(relx=0.1, rely=0.5)

#         e_mob = Entry(ifrm, bd=5, font=("arial", 15))
#         e_mob.place(relx=0.1, rely=0.55)

#         lbl_adr = Label(ifrm, text="Adr", font=("arial", 15), bg="white")
#         lbl_adr.place(relx=0.5, rely=0.5)

#         e_adr = Entry(ifrm, bd=5, font=("arial", 15))
#         e_adr.place(relx=0.5, rely=0.55)

#         lbl_adhar = Label(ifrm, text="Adhar", font=("arial", 15), bg="white")
#         lbl_adhar.place(relx=0.5, rely=0.1)

#         e_adhar = Entry(ifrm, bd=5, font=("arial", 15))
#         e_adhar.place(relx=0.5, rely=0.15)

#         lbl_pan = Label(ifrm, text="PAN", font=("arial", 15), bg="white")
#         lbl_pan.place(relx=0.5, rely=0.3)

#         e_pan = Entry(ifrm, bd=5, font=("arial", 15))
#         e_pan.place(relx=0.5, rely=0.35)

#         lbl_pass = Label(ifrm, text="Pass", font=("arial", 15), bg="white")
#         lbl_pass.place(relx=0.1, rely=0.7)

#         e_pass = Entry(ifrm, bd=5, font=("arial", 15))
#         e_pass.place(relx=0.1, rely=0.75)

#         e_name.insert(0, tup[1])
#         e_email.insert(0, tup[5])
#         e_mob.insert(0, tup[6])
#         e_pan.insert(0, tup[4])
#         e_adhar.insert(0, tup[3])
#         e_adr.insert(0, tup[8])
#         e_pass.insert(0, tup[2])

#         btn_update = Button(
#             ifrm,
#             bd=5,
#             font=("arial", 15),
#             text="update",
#             bg="powder blue",
#             command=edit_db,
#         )
#         btn_update.place(relx=0.5, rely=0.75)

#         btn_reset = Button(
#             ifrm, bd=5, font=("arial", 15), text="Reset", bg="powder blue"
#         )
#         btn_reset.place(relx=0.6, rely=0.75)

#     def deposit():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.2, rely=0.2, relwidth=0.7, relheight=0.7)
#         ifrm.configure(bg="white")

#         def deposit_db():
#             uamt = float(e_amt.get())
#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select bal from account where acno=?"
#             curobj.execute(query, (cust_tup[0],))
#             ubal = curobj.fetchone()[0]
#             conobj.close()

#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query1 = "update account set bal=bal+? where acno=?"
#             query2 = "insert into txn_history values(?,?,?,?,?,?)"

#             curobj.execute(query1, (uamt, cust_tup[0]))
#             curobj.execute(
#                 query2,
#                 (
#                     None,
#                     cust_tup[0],
#                     uamt,
#                     "CR.",
#                     ubal + uamt,
#                     time.strftime("%d-%m-%Y %r"),
#                 ),
#             )
#             conobj.commit()
#             conobj.close()
#             messagebox.showinfo(
#                 "Deposit",
#                 f"""Amount {uamt} deposited,
#                                 Updated Bal:{ubal+uamt}""",
#             )

#         lbl_title = Label(
#             ifrm,
#             text="This is deposit screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         lbl_amt = Label(
#             ifrm, text="Amount", font=("arial", 20, "bold"), bg="white", fg="black"
#         )
#         lbl_amt.place(relx=0.28, rely=0.2)

#         e_amt = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
#         e_amt.place(relx=0.4, rely=0.2)

#         btn_deposit = Button(
#             ifrm,
#             bd=5,
#             font=("arial", 15),
#             text="deposit",
#             bg="powder blue",
#             command=deposit_db,
#         )
#         btn_deposit.place(relx=0.4, rely=0.35)

#     def withdraw():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.2, rely=0.2, relwidth=0.7, relheight=0.7)
#         ifrm.configure(bg="white")

#         lbl_title = Label(
#             ifrm,
#             text="This is withdraw screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         def withdraw_db():
#             uamt = float(e_amt.get())
#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select bal from account where acno=?"
#             curobj.execute(query, (cust_tup[0],))
#             ubal = curobj.fetchone()[0]
#             conobj.close()
#             if ubal >= uamt:

#                 conobj = sqlite3.connect(database="bank.sqlite")
#                 curobj = conobj.cursor()
#                 query1 = "update account set bal=bal-? where acno=?"
#                 query2 = "insert into txn_history values(?,?,?,?,?,?)"

#                 curobj.execute(query1, (uamt, cust_tup[0]))
#                 curobj.execute(
#                     query2,
#                     (
#                         None,
#                         cust_tup[0],
#                         uamt,
#                         "DB.",
#                         ubal - uamt,
#                         time.strftime("%d-%m-%Y %r"),
#                     ),
#                 )
#                 conobj.commit()
#                 conobj.close()
#                 messagebox.showinfo(
#                     "Withdraw",
#                     f"""Amount {uamt} withdrawn,
#                                     Updated Bal:{ubal-uamt}""",
#                 )
#             else:
#                 messagebox.showerror("Withdraw", f"Insufficient Bal:{ubal}")

#         lbl_amt = Label(
#             ifrm, text="Amount", font=("arial", 20, "bold"), bg="white", fg="black"
#         )
#         lbl_amt.place(relx=0.28, rely=0.2)

#         e_amt = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
#         e_amt.place(relx=0.4, rely=0.2)

#         btn_withdraw = Button(
#             ifrm,
#             bd=5,
#             font=("arial", 15),
#             text="withdraw",
#             bg="powder blue",
#             command=withdraw_db,
#         )
#         btn_withdraw.place(relx=0.4, rely=0.35)

#     def transfer():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.2, rely=0.2, relwidth=0.7, relheight=0.7)
#         ifrm.configure(bg="white")

#         lbl_title = Label(
#             ifrm,
#             text="This is transfer screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         def transfer_db():
#             toacn = e_to.get()
#             uamt = float(e_amt.get())

#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select * from account where acno=?"
#             curobj.execute(query, (toacn,))
#             to_details = curobj.fetchone()
#             conobj.close()
#             if to_details == None:
#                 messagebox.showerror("Transfer", f"To ACN does not exist:{toacn}")
#                 return

#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select bal from account where acno=?"
#             curobj.execute(query, (cust_tup[0],))
#             ubal = curobj.fetchone()[0]
#             conobj.close()
#             if ubal >= uamt:

#                 conobj = sqlite3.connect(database="bank.sqlite")
#                 curobj = conobj.cursor()
#                 query1 = "update account set bal=bal-? where acno=?"
#                 query2 = "update account set bal=bal+? where acno=?"

#                 query3 = "insert into txn_history values(?,?,?,?,?,?)"
#                 query4 = "insert into txn_history values(?,?,?,?,?,?)"

#                 curobj.execute(query1, (uamt, cust_tup[0]))
#                 curobj.execute(query2, (uamt, toacn))
#                 curobj.execute(
#                     query3,
#                     (
#                         None,
#                         cust_tup[0],
#                         uamt,
#                         "DB.",
#                         ubal - uamt,
#                         time.strftime("%d-%m-%Y %r"),
#                     ),
#                 )
#                 curobj.execute(
#                     query4,
#                     (
#                         None,
#                         toacn,
#                         uamt,
#                         "CR.",
#                         ubal + uamt,
#                         time.strftime("%d-%m-%Y %r"),
#                     ),
#                 )

#                 conobj.commit()
#                 conobj.close()
#                 messagebox.showinfo(
#                     "Transfer",
#                     f"""Amount {uamt} transfered,
#                                     Updated Bal:{ubal-uamt}""",
#                 )
#             else:
#                 messagebox.showerror("Transfer", f"Insufficient Bal:{ubal}")

#         lbl_to = Label(
#             ifrm, text="To ACN", font=("arial", 20, "bold"), bg="white", fg="black"
#         )
#         lbl_to.place(relx=0.28, rely=0.2)

#         e_to = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
#         e_to.place(relx=0.4, rely=0.2)

#         lbl_amt = Label(
#             ifrm, text="Amount", font=("arial", 20, "bold"), bg="white", fg="black"
#         )
#         lbl_amt.place(relx=0.28, rely=0.3)

#         e_amt = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
#         e_amt.place(relx=0.4, rely=0.3)

#         btn_transfer = Button(
#             ifrm,
#             bd=5,
#             font=("arial", 15),
#             text="transfer",
#             bg="powder blue",
#             command=transfer_db,
#         )
#         btn_transfer.place(relx=0.4, rely=0.45)

#     def history():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.2, rely=0.2, relwidth=0.7, relheight=0.7)
#         ifrm.configure(bg="white")

#         lbl_title = Label(
#             ifrm,
#             text="This is history screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         conobj = sqlite3.connect(database="bank.sqlite")
#         curobj = conobj.cursor()
#         query = "select * from txn_history where acno=?"
#         curobj.execute(query, (cust_tup[0],))
#         txn_data = curobj.fetchall()
#         conobj.close()

#         tv = Treeview(ifrm)
#         tv.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.4)

#         style = Style()
#         style.configure(
#             "Treeview.Heading", font=("Arial", 15, "bold"), foreground="black"
#         )

#         sb = Scrollbar(ifrm, orient="vertical", command=tv.yview)
#         sb.place(relx=0.9, rely=0.1, relheight=0.4)
#         tv.configure(yscrollcommand=sb.set)

#         tv["columns"] = ("txn date", "txn amount", "txn type", "updated bal")
#         tv.column("txn date", width=250, anchor="c")
#         tv.column("txn amount", width=150, anchor="c")
#         tv.column("txn type", width=150, anchor="c")
#         tv.column("updated bal", width=150, anchor="c")

#         tv.heading("txn date", text="txn date")
#         tv.heading("txn amount", text="txn amount")
#         tv.heading("txn type", text="txn type")
#         tv.heading("updated bal", text="updated bal")

#         tv["show"] = "headings"

#         for row in txn_data:
#             tv.insert("", "end", values=(row[5], row[2], row[3], row[4]))
#             tv.insert("", "end", values=("", "", "", ""))

#     def update_pic():
#         filepath = filedialog.askopenfilename()
#         shutil.copy(filepath, f"{cust_tup[0]}.jpg")
#         img_profile = Image.open(f"{cust_tup[0]}.jpg").resize((200, 150))
#         img_profilepil = ImageTk.PhotoImage(img_profile, master=root)
#         lbl_profilepic = Label(frm, image=img_profilepil)
#         lbl_profilepic.image = img_profilepil
#         lbl_profilepic.place(relx=0, rely=0.05)

#     lbl_wel = Label(
#         frm, text=f"Welcome,{cust_tup[1]}", font=("arial", 20, "bold"), bg="pink"
#     )
#     lbl_wel.place(relx=0, rely=0)

#     btn_logout = Button(
#         frm,
#         text="Logout",
#         bg="powder blue",
#         font=("arial", 15, "bold"),
#         bd=5,
#         command=logout,
#     )
#     btn_logout.place(relx=0.93, rely=0)

#     if os.path.exists(f"{cust_tup[0]}.jpg"):
#         img_profile = Image.open(f"{cust_tup[0]}.jpg").resize((200, 150))
#     else:
#         img_profile = Image.open("default.jpg").resize((200, 150))
#     img_profilepil = ImageTk.PhotoImage(img_profile, master=root)
#     lbl_profilepic = Label(frm, image=img_profilepil)
#     lbl_profilepic.image = img_profilepil
#     lbl_profilepic.place(relx=0, rely=0.05)

#     btn_update_pic = Button(
#         frm,
#         text="🔄",
#         bg="powder blue",
#         command=update_pic,
#         font=("arial", 15, "bold"),
#         bd=5,
#     )
#     btn_update_pic.place(relx=0.16, rely=0.19)

#     btn_details = Button(
#         frm,
#         text="View Details",
#         bg="powder blue",
#         command=details,
#         font=("arial", 15, "bold"),
#         bd=5,
#         width=16,
#     )
#     btn_details.place(relx=0, rely=0.3)

#     btn_edit = Button(
#         frm,
#         text="Edit Details",
#         bg="white",
#         command=edit,
#         font=("arial", 15, "bold"),
#         bd=5,
#         width=16,
#     )
#     btn_edit.place(relx=0, rely=0.4)

#     btn_deposit = Button(
#         frm,
#         text="Deposit Amt",
#         bg="green",
#         fg="white",
#         command=deposit,
#         font=("arial", 15, "bold"),
#         bd=5,
#         width=16,
#     )
#     btn_deposit.place(relx=0, rely=0.5)

#     btn_withdraw = Button(
#         frm,
#         text="Withdraw Amt",
#         bg="red",
#         fg="white",
#         command=withdraw,
#         font=("arial", 15, "bold"),
#         bd=5,
#         width=16,
#     )
#     btn_withdraw.place(relx=0, rely=0.6)

#     btn_transfer = Button(
#         frm,
#         text="Transfer Amt",
#         bg="white",
#         fg="red",
#         command=transfer,
#         font=("arial", 15, "bold"),
#         bd=5,
#         width=16,
#     )
#     btn_transfer.place(relx=0, rely=0.7)

#     btn_history = Button(
#         frm,
#         text="View History",
#         bg="powder blue",
#         fg="black",
#         command=history,
#         font=("arial", 15, "bold"),
#         bd=5,
#         width=16,
#     )
#     btn_history.place(relx=0, rely=0.8)


# def admin_frame():
#     frm = Frame(root, highlightbackground="black", highlightthickness=2)
#     frm.configure(bg="pink")
#     frm.place(relx=0, rely=0.15, relwidth=1, relheight=0.75)

#     def logout():
#         frm.destroy()
#         main_frame()

#     def open():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.1, rely=0.17, relwidth=0.8, relheight=0.7)
#         ifrm.configure(bg="white")

#         def save():
#             uname = e_name.get()
#             uemail = e_email.get()
#             umob = e_mob.get()
#             uadr = e_adr.get()
#             uadhar = e_adhar.get()
#             upan = e_pan.get()
#             udob = e_dob.get()
#             ubal = 0
#             upass = generator.generate_password()
#             uopendate = time.strftime("%d-%b-%Y %r")

#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "insert into account values(?,?,?,?,?,?,?,?,?,?,?)"
#             curobj.execute(
#                 query,
#                 (
#                     None,
#                     uname,
#                     upass,
#                     uadhar,
#                     upan,
#                     uemail,
#                     umob,
#                     ubal,
#                     uadr,
#                     udob,
#                     uopendate,
#                 ),
#             )
#             conobj.commit()
#             conobj.close()
#             messagebox.showinfo("Account", "Account opened successfully")
#             e_name.delete(0, "end")
#             e_name.focus()

#             e_email.delete(0, "end")
#             e_mob.delete(0, "end")
#             e_pan.delete(0, "end")
#             e_adhar.delete(0, "end")
#             e_adr.delete(0, "end")
#             e_dob.delete(0, "end")

#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select max(acno) from account"
#             curobj.execute(query)
#             uacn = curobj.fetchone()[0]
#             usub = "Account Opened in ABC Bank"
#             utext = f"""Dear {uname},
#             We have successfully opened your account in our bank.
#             Your ACN={uacn}
#             Your Pass={upass}

#             Thanks,
#             ABC Bank,Noida
#             """
#             try:
#                 mailing.send_acn_cred(uemail, usub, utext)
#                 messagebox.showinfo("Account", "Credential has been sent to your mail")
#             except:
#                 msg = """Something went wrong
#                 Kindly check internet connectivity or mail id"""
#                 messagebox.showerror("Account", msg)

#         lbl_title = Label(
#             ifrm,
#             text="This open account screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         lbl_name = Label(ifrm, text="Name", font=("arial", 15), bg="white")
#         lbl_name.place(relx=0.1, rely=0.1)

#         e_name = Entry(ifrm, bd=5, font=("arial", 15))
#         e_name.focus()
#         e_name.place(relx=0.1, rely=0.15)

#         lbl_email = Label(ifrm, text="Email", font=("arial", 15), bg="white")
#         lbl_email.place(relx=0.1, rely=0.3)

#         e_email = Entry(ifrm, bd=5, font=("arial", 15))
#         e_email.place(relx=0.1, rely=0.35)

#         lbl_mob = Label(ifrm, text="Mob", font=("arial", 15), bg="white")
#         lbl_mob.place(relx=0.1, rely=0.5)

#         e_mob = Entry(ifrm, bd=5, font=("arial", 15))
#         e_mob.place(relx=0.1, rely=0.55)

#         lbl_adr = Label(ifrm, text="Adr", font=("arial", 15), bg="white")
#         lbl_adr.place(relx=0.1, rely=0.7)

#         e_adr = Entry(ifrm, bd=5, font=("arial", 15))
#         e_adr.place(relx=0.1, rely=0.75)

#         lbl_adhar = Label(ifrm, text="Adhar", font=("arial", 15), bg="white")
#         lbl_adhar.place(relx=0.5, rely=0.1)

#         e_adhar = Entry(ifrm, bd=5, font=("arial", 15))
#         e_adhar.place(relx=0.5, rely=0.15)

#         lbl_pan = Label(ifrm, text="PAN", font=("arial", 15), bg="white")
#         lbl_pan.place(relx=0.5, rely=0.3)

#         e_pan = Entry(ifrm, bd=5, font=("arial", 15))
#         e_pan.place(relx=0.5, rely=0.35)

#         lbl_dob = Label(ifrm, text="DOB", font=("arial", 15), bg="white")
#         lbl_dob.place(relx=0.5, rely=0.5)

#         e_dob = Entry(ifrm, bd=5, font=("arial", 15))
#         e_dob.place(relx=0.5, rely=0.55)

#         def open_calendar():
#             top = Toplevel(ifrm)
#             top.title("Select Date")
#             top.geometry("250x240+700+600")
#             top.grab_set()  # Make the calendar modal (blocks other windows)

#             # Create a Calendar widget
#             cal = Calendar(
#                 top,
#                 selectmode="day",
#                 year=date.today().year,
#                 month=date.today().month,
#                 day=date.today().day,
#                 date_pattern="dd-mm-yyyy",
#             )
#             cal.pack(pady=10)

#             # Function to get the selected date
#             def pick_date():
#                 selected = cal.get_date()
#                 e_dob.delete(0, "end")
#                 e_dob.insert(0, selected)
#                 top.destroy()

#             Button(top, text="Select", command=pick_date).pack(pady=5)

#         btn = Button(ifrm, text="📅", command=open_calendar)
#         btn.place(relx=0.71, rely=0.55)

#         btn_save = Button(
#             ifrm, bd=5, font=("arial", 15), text="Save", bg="powder blue", command=save
#         )
#         btn_save.place(relx=0.5, rely=0.65)

#         btn_reset = Button(
#             ifrm, bd=5, font=("arial", 15), text="Reset", bg="powder blue"
#         )
#         btn_reset.place(relx=0.6, rely=0.65)

#     def close():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.1, rely=0.17, relwidth=0.8, relheight=0.7)
#         ifrm.configure(bg="white")

#         def send_otp():
#             uacn = e_acn.get()
#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select name,email,password from account where acno=?"
#             curobj.execute(query, (uacn,))
#             row = curobj.fetchone()
#             if row == None:
#                 messagebox.showerror("View", "Record not found")
#             else:
#                 otp = generator.generate_otp()
#                 utext = f"""Dear {row[0]},
#             Kindly share otp {otp} with bank to close your account in our bank.
            
#             Thanks,
#             ABC Bank,Noida
#             """
#                 conobj.close()
#             try:
#                 mailing.send_close_otp(row[1], "otp to close account", utext)
#                 messagebox.showinfo("Account", "otp has been sent to customer mail")
#                 attmpt = 1
#                 while attmpt <= 3:
#                     uotp = simpledialog.askstring("OTP", "Enter OTP")
#                     if str(otp) == uotp:
#                         conobj = sqlite3.connect(database="bank.sqlite")
#                         curobj = conobj.cursor()
#                         query = "delete from account where acno=?"
#                         curobj.execute(query, (uacn,))
#                         conobj.commit()
#                         conobj.close()
#                         messagebox.showinfo("close", "Account closed!")
#                         break
#                     else:
#                         messagebox.showerror("close", "invalid otp")
#                         attmpt += 1
#                         if attmpt == 4:
#                             messagebox.showerror(
#                                 "close",
#                                 "max attamptes completed ,you need to resend otp",
#                             )
#             except:
#                 msg = """Something went wrong
#                 Kindly check internet connectivity or mail id"""
#                 messagebox.showerror("Account", msg)

#         lbl_title = Label(
#             ifrm,
#             text="This close account screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         lbl_acn = Label(
#             ifrm, text="ACN", font=("arial", 20, "bold"), bg="purple", fg="white"
#         )
#         lbl_acn.place(relx=0.3, rely=0.2)

#         e_acn = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
#         e_acn.place(relx=0.4, rely=0.2)
#         e_acn.focus()

#         btn_otp = Button(
#             ifrm,
#             text="Send OTP",
#             bg="powder blue",
#             command=send_otp,
#             font=("arial", 15, "bold"),
#             bd=5,
#         )
#         btn_otp.place(relx=0.5, rely=0.4)

#     def view():
#         ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
#         ifrm.place(relx=0.1, rely=0.17, relwidth=0.8, relheight=0.7)
#         ifrm.configure(bg="white")

#         def view_customer():
#             uacn = e_acn.get()
#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select * from account where acno=?"
#             curobj.execute(query, (uacn,))
#             row = curobj.fetchone()
#             if row == None:
#                 messagebox.showerror("View", "Record not found")
#             else:
#                 msg = f"""
#             {'Name':15}{row[1]}
#             {'Bal':15}{row[7]}
#             {'Mob':15}{row[6]}
#             {'Email':15}{row[5]}
#             {'Open date':15}{row[10]}
#             {'Adhar':15}{row[3]}
#                 """
#                 messagebox.showinfo("View", msg)
#             conobj.close()

#         lbl_title = Label(
#             ifrm,
#             text="This view account screen",
#             font=("arial", 20, "bold"),
#             bg="white",
#             fg="purple",
#         )
#         lbl_title.pack()

#         lbl_acn = Label(
#             ifrm, text="ACN", font=("arial", 20, "bold"), bg="purple", fg="white"
#         )
#         lbl_acn.place(relx=0.3, rely=0.2)

#         e_acn = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
#         e_acn.place(relx=0.4, rely=0.2)
#         e_acn.focus()

#         btn_view = Button(
#             ifrm,
#             text="View",
#             bg="powder blue",
#             command=view_customer,
#             font=("arial", 15, "bold"),
#             bd=5,
#         )
#         btn_view.place(relx=0.7, rely=0.2)

#     lbl_wel = Label(frm, text="Welcome Admin", font=("arial", 20, "bold"), bg="pink")
#     lbl_wel.place(relx=0, rely=0)

#     btn_logout = Button(
#         frm,
#         text="Logout",
#         bg="powder blue",
#         font=("arial", 15, "bold"),
#         bd=5,
#         command=logout,
#     )
#     btn_logout.place(relx=0.93, rely=0)

#     btn_open = Button(
#         frm,
#         text="Open Account",
#         bg="green",
#         command=open,
#         font=("arial", 15, "bold"),
#         bd=5,
#         fg="white",
#     )
#     btn_open.place(relx=0.25, rely=0.1)

#     btn_close = Button(
#         frm,
#         text="Close Account",
#         bg="red",
#         command=close,
#         font=("arial", 15, "bold"),
#         bd=5,
#         fg="white",
#     )
#     btn_close.place(relx=0.45, rely=0.1)

#     btn_view = Button(
#         frm,
#         text="View Account",
#         bg="blue",
#         command=view,
#         font=("arial", 15, "bold"),
#         bd=5,
#         fg="white",
#     )
#     btn_view.place(relx=0.65, rely=0.1)


# def main_frame():
#     def refresh_captch():
#         nonlocal gen_captch
#         gen_captch = generator.generate_captcha()
#         lbl_captch.config(text=gen_captch)

#     def call_fp_frame():
#         frm.destroy()
#         fp_frame()

#     def login():
#         utype = cb_user.get()
#         uacn = e_acn.get()
#         upass = e_pass.get()
#         ucaptcha = e_captcha.get()

#         if len(uacn) == 0:
#             messagebox.showerror("Login", "ACN can't be empty")
#             return

#         if len(upass) == 0:
#             messagebox.showerror("Login", "Pass can't be empty")
#             return

#         if ucaptcha != gen_captch.replace(" ", ""):
#             messagebox.showerror("Login", "Invalid captcha")
#             return

#         if utype == "Admin" and uacn == "-1" and upass == "Admin":
#             frm.destroy()
#             admin_frame()
#         elif utype == "Customer":
#             conobj = sqlite3.connect(database="bank.sqlite")
#             curobj = conobj.cursor()
#             query = "select * from account where acno=? and password=?"
#             curobj.execute(query, (uacn, upass))
#             tup = curobj.fetchone()
#             conobj.close()
#             if tup == None:
#                 messagebox.showerror("Login", "Invalid ACN/Pass")
#             else:
#                 frm.destroy()
#                 customer_frame(tup)
#         else:
#             messagebox.showerror("Login", "Invalid user type")

#     frm = Frame(root, highlightbackground="black", highlightthickness=2)
#     frm.configure(bg="pink")
#     frm.place(relx=0, rely=0.15, relwidth=1, relheight=0.75)

#     lbl_acn = Label(
#         frm, text="🔑ACN", font=("arial", 20, "bold"), bg="brown", fg="white"
#     )
#     lbl_acn.place(relx=0.3, rely=0.1)

#     e_acn = Entry(frm, font=("arial", 20, "bold"), bd=5)
#     e_acn.place(relx=0.4, rely=0.1)
#     e_acn.focus()

#     lbl_pass = Label(
#         frm, text="  Pass ", font=("arial", 20, "bold"), bg="brown", fg="white"
#     )
#     lbl_pass.place(relx=0.3, rely=0.2)

#     e_pass = Entry(frm, font=("arial", 20, "bold"), bd=5, show="*")
#     e_pass.place(relx=0.4, rely=0.2)

#     lbl_user = Label(
#         frm, text=" User  ", font=("arial", 20, "bold"), bg="brown", fg="white"
#     )
#     lbl_user.place(relx=0.3, rely=0.3)

#     cb_user = Combobox(frm, values=["Customer", "Admin"], font=("arial", 20, "bold"))
#     cb_user.current(0)
#     cb_user.place(relx=0.4, rely=0.3)

#     gen_captch = generator.generate_captcha()
#     lbl_captch = Label(
#         frm,
#         text=gen_captch,
#         width=15,
#         font=("Comic Sans MS", 20, "bold"),
#         bg="purple",
#         fg="white",
#     )
#     lbl_captch.place(relx=0.4, rely=0.4)

#     lbl_user_captch = Label(
#         frm, text="Captcha", font=("arial", 20, "bold"), bg="brown", fg="white"
#     )
#     lbl_user_captch.place(relx=0.3, rely=0.5)

#     e_captcha = Entry(frm, font=("arial", 20, "bold"), bd=5)
#     e_captcha.place(relx=0.4, rely=0.5)

#     btn_refresh = Button(
#         frm, text="🔄", bg="powder blue", font=("arial", 15), command=refresh_captch
#     )
#     btn_refresh.place(relx=0.6, rely=0.4)

#     btn_login = Button(
#         frm,
#         text="Login",
#         bg="powder blue",
#         font=("arial", 15, "bold"),
#         bd=5,
#         command=login,
#     )
#     btn_login.place(relx=0.45, rely=0.6)

#     btn_reset = Button(
#         frm, text="Reset", bg="powder blue", font=("arial", 15, "bold"), bd=5
#     )
#     btn_reset.place(relx=0.52, rely=0.6)

#     btn_fp = Button(
#         frm,
#         text="Forgot Password",
#         bg="powder blue",
#         command=call_fp_frame,
#         font=("arial", 15, "bold"),
#         bd=5,
#         width=20,
#     )
#     btn_fp.place(relx=0.42, rely=0.7)


# lbl_title = Label(
#     root,
#     text="Banking Automation",
#     font=("arial", 50, "bold", "underline"),
#     bg="powder blue",
# )
# lbl_title.pack()

# lbl_dt = Label(root, text="", font=("arial", 20, "bold"), bg="powder blue", fg="green")
# lbl_dt.pack()
# update_time()

# img = Image.open("logo.jpg").resize((300, 150))
# img_pil = ImageTk.PhotoImage(img, master=root)
# lbl_logo = Label(root, image=img_pil)
# lbl_logo.place(relx=0, rely=0)
# update_logo()


# lbl_footer = Label(
#     root,
#     text="Developed by:Team DUCAT\n📞9999999999",
#     font=("arial", 20, "bold"),
#     bg="powder blue",
# )

# lbl_footer.pack(side="bottom")

# main_frame()

# root.mainloop()

from tkinter import Tk, Label, Frame, Entry, Button, messagebox, Toplevel, simpledialog, filedialog, Scrollbar, Canvas
import time
from PIL import Image, ImageTk
import random
import generator
import sqlite3
import mailing
from tkcalendar import Calendar
from datetime import date
import os, shutil, re
from tkinter.ttk import Combobox # Re-importing Combobox just for main_frame login

# --- Configuration & Styling ---
# Define a modern color palette
COLOR_PRIMARY = '#4CAF50'      # Green for primary actions/background
COLOR_SECONDARY = '#388E3C'    # Darker Green for buttons/accents
COLOR_BACKGROUND = '#F0F0F0'   # Light Gray for main window background
COLOR_FRAME_BG = '#FFFFFF'     # White for inner content frames
COLOR_TEXT = '#333333'         # Dark Gray for general text
COLOR_ACCENT = '#FFC107'       # Amber for focus/highlight
FONT_TITLE = ('Arial', 32, 'bold')
FONT_HEADING = ('Arial', 18, 'bold')
FONT_BODY = ('Arial', 12)
FONT_BUTTON = ('Arial', 12, 'bold')

generator.generate_tables()

list_logos = ['logo.jpg', 'logo1.jpg', 'logo2.png',
              'logo3.jpg', 'logo4.jpg', 'logo5.png']

root = Tk()
root.title("ABC Bank Automation System")
root.state('zoomed')
root.resizable(width=False, height=False)
root.configure(bg=COLOR_BACKGROUND)

def update_time():
    dt = time.strftime("%A, %d %b %Y | 🕒 %r")
    lbl_dt.config(text=dt)
    root.after(1000, update_time)

def update_logo():
    # In a real app, this should only run once, but maintaining original logic
    logo = random.choice(list_logos)
    img = Image.open(logo).resize((180, 80)) # Smaller, modern logo size
    img_pil = ImageTk.PhotoImage(img, master=root)
    lbl_logo.configure(image=img_pil)
    lbl_logo.image = img_pil
    root.after(5000, update_logo) # Reduced frequency for better performance

# --- Frames and Functions ---

def fp_frame():
    def call_main_frame():
        frm.destroy()
        frm_center.destroy()
        main_frame()

    def reset():
        e_acn.delete(0, "end")
        e_email.delete(0, "end")
        e_adhar.delete(0, "end")
        e_acn.focus()

    def send_otp():
        uacn = e_acn.get()
        uemail = e_email.get()
        uadhar = e_adhar.get()

        if len(uacn) == 0 or len(uemail) == 0 or len(uadhar) == 0:
            messagebox.showerror("Forgot Password", "Empty fields are not allowed")
            return

        if not re.fullmatch(r'[a-zA-Z0-9_.]+@[a-zA-Z0-9]+\.[a-zA-Z]+', uemail):
            messagebox.showerror("Forgot Password", "Incorrect format of email")
            return

        conobj = sqlite3.connect(database='bank.sqlite')
        curobj = conobj.cursor()
        query = 'select name,email,password from account where acno=? and email=? and adhar=?'
        curobj.execute(query, (uacn, uemail, uadhar))
        row = curobj.fetchone()
        conobj.close() # Close connection early

        if row == None:
            messagebox.showerror("Password Recovery", "Record not found")
            return
        else:
            otp = generator.generate_otp()
            utext = f'''Dear {row[0]},
Kindly use otp {otp} to recover password of your account {uacn} in our bank.

Thanks,
ABC Bank,Noida
'''
        try:
            mailing.send_close_otp(row[1], "OTP to Recover Password", utext)
            messagebox.showinfo("Account", "OTP has been sent to your mail")
            attmpt = 1
            while attmpt <= 3:
                uotp = simpledialog.askstring("OTP Verification", "Enter OTP to view password", parent=frm_center) # Added parent
                if str(otp) == uotp:
                    messagebox.showinfo("Password Recovery", f"Your Password is: {row[2]}")
                    break
                else:
                    attmpt += 1
                    if attmpt <= 3:
                        messagebox.showerror("Password Recovery", f"Invalid OTP. {4-attmpt} attempt(s) left.")
                    else:
                        messagebox.showerror("Password Recovery", "Maximum attempts completed. Please resend OTP.")
        except Exception as e:
            msg = '''Something went wrong.
Kindly check internet connectivity or email ID.'''
            messagebox.showerror("Account", msg)


    # Modernized Layout (Center the login box)
    frm_center = Frame(root, bg=COLOR_FRAME_BG, bd=1, relief='solid', padx=30, pady=30)
    frm_center.place(relx=0.5, rely=0.5, anchor='center')

    frm = Frame(root, highlightbackground='black', highlightthickness=2, bg=COLOR_BACKGROUND)
    frm.place(relx=0, rely=.15, relwidth=1, relheight=.75)

    lbl_heading = Label(frm_center, text="Forgot Password", font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
    lbl_heading.grid(row=0, column=0, columnspan=2, pady=15)


    lbl_acn = Label(frm_center, text='ACN', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_acn.grid(row=1, column=0, sticky='w', pady=5, padx=10)

    e_acn = Entry(frm_center, font=FONT_BODY, bd=1, relief='solid', width=30)
    e_acn.grid(row=1, column=1, pady=5, padx=10)
    e_acn.focus()

    lbl_email = Label(frm_center, text='Email', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_email.grid(row=2, column=0, sticky='w', pady=5, padx=10)

    e_email = Entry(frm_center, font=FONT_BODY, bd=1, relief='solid', width=30)
    e_email.grid(row=2, column=1, pady=5, padx=10)

    lbl_adhar = Label(frm_center, text='Adhar', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_adhar.grid(row=3, column=0, sticky='w', pady=5, padx=10)

    e_adhar = Entry(frm_center, font=FONT_BODY, bd=1, relief='solid', width=30)
    e_adhar.grid(row=3, column=1, pady=5, padx=10)

    # Button Frame
    btn_frame = Frame(frm_center, bg=COLOR_FRAME_BG)
    btn_frame.grid(row=4, column=0, columnspan=2, pady=20)

    btn_otp = Button(btn_frame, text='Send OTP', bg=COLOR_PRIMARY, fg='white', command=send_otp,
                     font=FONT_BUTTON, bd=0, padx=10, pady=5)
    btn_otp.pack(side='left', padx=10)

    btn_reset = Button(btn_frame, text='Reset', bg=COLOR_ACCENT, fg=COLOR_TEXT, command=reset,
                       font=FONT_BUTTON, bd=0, padx=10, pady=5)
    btn_reset.pack(side='left', padx=10)

    btn_back = Button(frm_center, text='← Back to Login', bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY, command=call_main_frame,
                      font=FONT_BUTTON, bd=0)
    btn_back.grid(row=5, column=0, columnspan=2, pady=10)


def customer_frame(cust_tup):
    # Central frame to hold all customer UI elements
    frm = Frame(root, highlightbackground='black', highlightthickness=1, bg=COLOR_FRAME_BG, relief='flat')
    frm.place(relx=0, rely=.15, relwidth=1, relheight=.75)

    # Sidebar for navigation
    frm_nav = Frame(frm, bg=COLOR_PRIMARY, width=200)
    frm_nav.pack(side='left', fill='y')

    # Main Content Area
    frm_content = Frame(frm, bg=COLOR_FRAME_BG, padx=20, pady=20)
    frm_content.pack(side='right', fill='both', expand=True)

    # Function to clear and display new content
    def show_content(frame_func):
        # Clear previous content
        for widget in frm_content.winfo_children():
            widget.destroy()
        frame_func(frm_content)

    # --- Sub-frame functions (for the main content area) ---

    def f_details(parent):

        lbl_title = Label(parent, text='Account Details', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=2, pady=10)

        conobj = sqlite3.connect(database='bank.sqlite')
        curobj = conobj.cursor()
        query = 'select * from account where acno=?'
        curobj.execute(query, (cust_tup[0],))
        tup = curobj.fetchone()
        conobj.close()

        labels = ['Account No.', 'Customer Name', 'Customer Email', 'Customer Mobile', 'Available Balance', 'Customer Address', 'ACN Open Date']
        values = [tup[0], tup[1], tup[5], tup[6], tup[7], tup[8], tup[10]]

        for i, (label, value) in enumerate(zip(labels, values)):
            Label(parent, text=f"{label}:", font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT, anchor='w', width=20).grid(row=i+1, column=0, sticky='w', padx=10, pady=5)
            Label(parent, text=value, font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_SECONDARY, anchor='w').grid(row=i+1, column=1, sticky='w', padx=10, pady=5)

    def f_edit(parent):
        # This function encapsulates the original edit() logic
        lbl_title = Label(parent, text='Edit Account Details', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=4, pady=10)

        conobj = sqlite3.connect(database='bank.sqlite')
        curobj = conobj.cursor()
        query = 'select * from account where acno=?'
        curobj.execute(query, (cust_tup[0],))
        tup = curobj.fetchone()
        conobj.close()

        def edit_db():
            uname = e_name.get()
            uemail = e_email.get()
            umob = e_mob.get()
            uadr = e_adr.get()
            uadhar = e_adhar.get()
            upan = e_pan.get()
            upass = e_pass.get()

            conobj = sqlite3.connect(database='bank.sqlite')
            curobj = conobj.cursor()
            query = 'update account set name=?,password=?,adhar=?,mob=?,email=?,pan=?,adr=? where acno=?'

            curobj.execute(query, (uname, upass, uadhar, umob, uemail, upan, uadr, cust_tup[0]))
            conobj.commit()
            conobj.close()
            messagebox.showinfo('Edit Details', 'Details updated successfully')


        # Use grid for a clean, two-column layout
        fields = [
            ('Name',            tup[1]),('Adhar',   tup[3]),
            ('Email',           tup[5]),('PAN',     tup[4]),
            ('Mobile',          tup[6]), ('DOB',    tup[9]), # DOB is read-only here
            ('Password',        tup[2]), ('Address',tup[8])
        ]

        entries = {}

        for i, (label_text, value) in enumerate(fields):
            row = (i // 2) + 1
            col_offset = (i % 2) * 2

            lbl = Label(parent, text=f'{label_text}', font=FONT_BODY, bg=COLOR_FRAME_BG)
            lbl.grid(row=row, column=col_offset, sticky='w', padx=10, pady=5)

            ent = Entry(parent, bd=1, relief='solid', font=FONT_BODY, width=25)
            ent.grid(row=row, column=col_offset + 1, sticky='w', padx=10, pady=5)
            ent.insert(0, value)
            entries[label_text.lower().replace(' ', '_')] = ent

        # Map to original entry names
        e_name, e_adhar, e_email, e_pan, e_mob, e_dob, e_pass, e_adr = \
            entries['name'], entries['adhar'], entries['email'], entries['pan'], entries['mobile'], entries['dob'], entries['password'], entries['address']

        # Disable DOB field as it shouldn't be edited by customer
        e_dob.config(state='readonly')
        e_name.focus()

        btn_update = Button(parent, bd=0, font=FONT_BUTTON, text='Update Details',
                            bg=COLOR_PRIMARY, fg='white', command=edit_db, padx=15, pady=5)
        btn_update.grid(row=5, column=0, pady=20, padx=10, sticky='e')

        btn_reset = Button(parent, bd=0, font=FONT_BUTTON, text='Reset Form', bg=COLOR_ACCENT, fg=COLOR_TEXT, padx=15, pady=5)
        btn_reset.grid(row=5, column=1, pady=20, padx=10, sticky='w')

    def f_deposit(parent):
        # This function encapsulates the original deposit() logic
        lbl_title = Label(parent, text='Deposit Funds', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=2, pady=10)

        def deposit_db():
            try:
                uamt = float(e_amt.get())
                if uamt <= 0:
                    messagebox.showerror("Deposit", "Amount must be positive.")
                    return
            except ValueError:
                messagebox.showerror("Deposit", "Invalid amount entered.")
                return

            conobj = sqlite3.connect(database='bank.sqlite')
            curobj = conobj.cursor()
            query = 'select bal from account where acno=?'
            curobj.execute(query, (cust_tup[0],))
            ubal = curobj.fetchone()[0]

            query1 = 'update account set bal=bal+? where acno=?'
            query2 = 'insert into txn_history values(?,?,?,?,?,?)'

            curobj.execute(query1, (uamt, cust_tup[0]))
            curobj.execute(query2, (None, cust_tup[0], uamt, 'CR.',
                                   ubal+uamt, time.strftime("%d-%m-%Y %r")))
            conobj.commit()
            conobj.close()
            messagebox.showinfo("Deposit", f"Amount {uamt:.2f} deposited.\nNew Balance: {ubal+uamt:.2f}")
            e_amt.delete(0, 'end')

        lbl_amt = Label(parent, text='Amount to Deposit (₹)', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
        lbl_amt.grid(row=1, column=0, sticky='w', padx=10, pady=10)

        e_amt = Entry(parent, font=FONT_BODY, bd=1, relief='solid', width=25)
        e_amt.grid(row=1, column=1, sticky='w', padx=10, pady=10)
        e_amt.focus()

        btn_deposit = Button(parent, bd=0, font=FONT_BUTTON,
                             text='Deposit', bg=COLOR_PRIMARY, fg='white', command=deposit_db, padx=15, pady=5)
        btn_deposit.grid(row=2, column=1, sticky='w', padx=10, pady=20)

    def f_withdraw(parent):
        # This function encapsulates the original withdraw() logic
        lbl_title = Label(parent, text='Withdraw Funds', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=2, pady=10)

        def withdraw_db():
            try:
                uamt = float(e_amt.get())
                if uamt <= 0:
                    messagebox.showerror("Withdraw", "Amount must be positive.")
                    return
            except ValueError:
                messagebox.showerror("Withdraw", "Invalid amount entered.")
                return

            conobj = sqlite3.connect(database='bank.sqlite')
            curobj = conobj.cursor()
            query = 'select bal from account where acno=?'
            curobj.execute(query, (cust_tup[0],))
            ubal = curobj.fetchone()[0]

            if ubal >= uamt:

                query1 = 'update account set bal=bal-? where acno=?'
                query2 = 'insert into txn_history values(?,?,?,?,?,?)'

                curobj.execute(query1, (uamt, cust_tup[0]))
                curobj.execute(query2, (None, cust_tup[0], uamt, 'DB.',
                                       ubal-uamt, time.strftime("%d-%m-%Y %r")))
                conobj.commit()
                conobj.close()
                messagebox.showinfo("Withdraw", f"Amount {uamt:.2f} withdrawn.\nNew Balance: {ubal-uamt:.2f}")
                e_amt.delete(0, 'end')
            else:
                conobj.close()
                messagebox.showerror("Withdraw", f"Insufficient Balance. Available: {ubal:.2f}")

        lbl_amt = Label(parent, text='Amount to Withdraw (₹)', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
        lbl_amt.grid(row=1, column=0, sticky='w', padx=10, pady=10)

        e_amt = Entry(parent, font=FONT_BODY, bd=1, relief='solid', width=25)
        e_amt.grid(row=1, column=1, sticky='w', padx=10, pady=10)
        e_amt.focus()

        btn_withdraw = Button(parent, bd=0, font=FONT_BUTTON,text='Withdraw', bg='#E53935', fg='white', command=withdraw_db, padx=15, pady=5) # Red for danger
        btn_withdraw.grid(row=2, column=1, sticky='w', padx=10, pady=20)

    def f_transfer(parent):
        # This function encapsulates the original transfer() logic
        lbl_title = Label(parent, text='Fund Transfer', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=2, pady=10)

        def transfer_db():
            toacn = e_to.get()

            try:
                if cust_tup[0] == int(toacn):
                    messagebox.showerror("Transfer", "Cannot transfer to your own account.")
                    return
            except ValueError:
                messagebox.showerror("Transfer", "Destination ACN must be a valid number.")
                return

            try:
                uamt = float(e_amt.get())
                if uamt <= 0:
                    messagebox.showerror("Transfer", "Amount must be positive.")
                    return
            except ValueError:
                messagebox.showerror("Transfer", "Invalid amount entered.")
                return

            conobj = sqlite3.connect(database='bank.sqlite')
            curobj = conobj.cursor()

            # Check destination account
            query_to = 'select bal from account where acno=?'
            try:
                curobj.execute(query_to, (toacn,))
                to_bal_row = curobj.fetchone()
            except sqlite3.InterfaceError: # Handle potential issues if toacn isn't convertible
                to_bal_row = None

            if to_bal_row == None:
                conobj.close()
                messagebox.showerror("Transfer", f"Destination ACN does not exist: {toacn}")
                return
            to_bal = to_bal_row[0]

            # Check sender balance
            query_from = 'select bal from account where acno=?'
            curobj.execute(query_from, (cust_tup[0],))
            ubal = curobj.fetchone()[0]

            if ubal >= uamt:

                query1 = 'update account set bal=bal-? where acno=?' # Debit sender
                query2 = 'update account set bal=bal+? where acno=?' # Credit receiver
                query3 = 'insert into txn_history values(?,?,?,?,?,?)' # Sender txn
                query4 = 'insert into txn_history values(?,?,?,?,?,?)' # Receiver txn

                curobj.execute(query1, (uamt, cust_tup[0]))
                curobj.execute(query2, (uamt, toacn))
                curobj.execute(query3, (None, cust_tup[0], uamt, 'DR.',
                                       ubal-uamt, time.strftime("%d-%m-%Y %r")))
                curobj.execute(query4, (None, toacn, uamt, 'CR.',
                                       to_bal+uamt, time.strftime("%d-%m-%Y %r")))

                conobj.commit()
                conobj.close()
                messagebox.showinfo("Transfer", f"Amount {uamt:.2f} transferred to ACN {toacn}.\nNew Balance: {ubal-uamt:.2f}")
                e_to.delete(0, 'end')
                e_amt.delete(0, 'end')
            else:
                conobj.close()
                messagebox.showerror("Transfer", f"Insufficient Balance. Available: {ubal:.2f}")


        lbl_to = Label(parent, text='Destination ACN', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
        lbl_to.grid(row=1, column=0, sticky='w', padx=10, pady=10)

        e_to = Entry(parent, font=FONT_BODY, bd=1, relief='solid', width=25)
        e_to.grid(row=1, column=1, sticky='w', padx=10, pady=10)
        e_to.focus()

        lbl_amt = Label(parent, text='Amount to Transfer (₹)', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
        lbl_amt.grid(row=2, column=0, sticky='w', padx=10, pady=10)

        e_amt = Entry(parent, font=FONT_BODY, bd=1, relief='solid', width=25)
        e_amt.grid(row=2, column=1, sticky='w', padx=10, pady=10)

        btn_transfer = Button(parent, bd=0, font=FONT_BUTTON,
                             text='Transfer Funds', bg=COLOR_SECONDARY, fg='white', command=transfer_db, padx=15, pady=5)
        btn_transfer.grid(row=3, column=1, sticky='w', padx=10, pady=20)

    # Replacing Treeview with basic Tkinter Canvas/Text/Grid for modernization
    def f_history(parent):
        lbl_title = Label(parent, text='Transaction History', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.pack(pady=10)

        conobj = sqlite3.connect(database='bank.sqlite')
        curobj = conobj.cursor()
        query = 'select * from txn_history where acno=?'
        curobj.execute(query, (cust_tup[0],))
        txn_data = curobj.fetchall()
        conobj.close()

        # Frame to contain the scrollable history list
        list_frame = Frame(parent, bg=COLOR_FRAME_BG, bd=1, relief='solid')
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)

        # Canvas for scrolling
        canvas = Canvas(list_frame, bg=COLOR_FRAME_BG, highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)

        # Scrollbar
        vsb = Scrollbar(list_frame, orient="vertical", command=canvas.yview)
        vsb.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=vsb.set)

        # Inner frame to hold transaction entries
        inner_frame = Frame(canvas, bg=COLOR_FRAME_BG)
        canvas.create_window((0, 0), window=inner_frame, anchor="nw")

        # Configure canvas scrolling
        def onFrameConfigure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        inner_frame.bind("<Configure>", onFrameConfigure)

        # Headers
        headers = ['Date/Time', 'Amount (₹)', 'Type', 'New Balance (₹)']
        for i, h in enumerate(headers):
            Label(inner_frame, text=h, font=('Arial', 10, 'bold'), bg=COLOR_PRIMARY, fg='white', bd=1, relief='raised', width=20, padx=5, pady=5).grid(row=0, column=i, sticky='nsew')

        # Data rows
        for i, row in enumerate(txn_data):
            txn_date, txn_amt, txn_type, updated_bal = row[5], row[2], row[3], row[4]

            row_color = '#E8F5E9' if txn_type == 'CR.' else '#FFEBEE' # Light Green/Red background

            Label(inner_frame, text=txn_date, font=FONT_BODY, bg=row_color, fg=COLOR_TEXT, bd=1, relief='groove', width=20, padx=5, pady=5).grid(row=i+1, column=0, sticky='nsew')
            Label(inner_frame, text=f'{txn_amt:.2f}', font=FONT_BODY, bg=row_color, fg=COLOR_TEXT, bd=1, relief='groove', width=20, padx=5, pady=5).grid(row=i+1, column=1, sticky='nsew')
            Label(inner_frame, text=txn_type, font=FONT_BODY, bg=row_color, fg='#333333', bd=1, relief='groove', width=20, padx=5, pady=5).grid(row=i+1, column=2, sticky='nsew')
            Label(inner_frame, text=f'{updated_bal:.2f}', font=FONT_BODY, bg=row_color, fg=COLOR_SECONDARY, bd=1, relief='groove', width=20, padx=5, pady=5).grid(row=i+1, column=3, sticky='nsew')

    # --- Main customer_frame setup ---
    def logout():
        frm.destroy()
        main_frame()

    def update_pic():
        filepath = filedialog.askopenfilename(defaultextension=".jpg",
                                             filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png"), ("All files", "*.*")])
        if filepath:
            try:
                shutil.copy(filepath, f'{cust_tup[0]}.jpg')
                img_profile = Image.open(f'{cust_tup[0]}.jpg').resize((150, 150))
                img_profilepil = ImageTk.PhotoImage(img_profile, master=root)
                lbl_profilepic.configure(image=img_profilepil)
                lbl_profilepic.image = img_profilepil
                messagebox.showinfo("Profile", "Profile picture updated!")
            except Exception as e:
                messagebox.showerror("Profile", "Error updating image.")

    # User Welcome/Logout in header area
    frm_header_cust = Frame(frm, bg=COLOR_FRAME_BG, padx=10, pady=5, bd=0)
    frm_header_cust.pack(side='top', fill='x')

    lbl_wel = Label(frm_header_cust, text=f'Welcome, {cust_tup[1]}', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_wel.pack(side='left', padx=10)

    btn_logout = Button(frm_header_cust, text='Logout', bg='#E53935', fg='white',
                        font=FONT_BUTTON, bd=0, padx=10, pady=5, command=logout)
    btn_logout.pack(side='right', padx=10)

    # Profile Picture in sidebar
    if os.path.exists(f'{cust_tup[0]}.jpg'):
        img_profile = Image.open(f'{cust_tup[0]}.jpg').resize((150, 150))
    else:
        img_profile = Image.open('default.jpg').resize((150, 150)) # Assuming a default.jpg exists

    img_profilepil = ImageTk.PhotoImage(img_profile, master=root)

    lbl_profilepic = Label(frm_nav, image=img_profilepil, bd=1, relief='solid')
    lbl_profilepic.image = img_profilepil
    lbl_profilepic.pack(pady=(20, 5), padx=25)

    btn_update_pic = Button(frm_nav, text='Change Photo', bg=COLOR_SECONDARY, fg='white', command=update_pic,
                            font=FONT_BUTTON, bd=0, padx=10, pady=5)
    btn_update_pic.pack(pady=(0, 20))

    # Navigation Buttons (Standardizing button style)
    def create_nav_button(text, command_func):
        btn = Button(frm_nav, text=text, font=FONT_BUTTON, bd=0, bg=COLOR_PRIMARY, fg='white',
                     activebackground=COLOR_SECONDARY, activeforeground='white',
                     command=lambda: show_content(command_func), width=18, anchor='w', padx=20)
        btn.pack(pady=5, padx=10, fill='x')
        return btn

    create_nav_button('View Details', f_details)
    create_nav_button('Edit Details', f_edit)
    create_nav_button('Deposit Amount', f_deposit)
    create_nav_button('Withdraw Amount', f_withdraw)
    create_nav_button('Transfer Funds', f_transfer)
    create_nav_button('View History', f_history)

    # Show details on load
    show_content(f_details)


def admin_frame():
    # Central frame to hold all admin UI elements
    frm = Frame(root, highlightbackground='black', highlightthickness=1, bg=COLOR_FRAME_BG, relief='flat')
    frm.place(relx=0, rely=.15, relwidth=1, relheight=.75)

    # Admin Header/Navigation Area
    frm_nav = Frame(frm, bg=COLOR_PRIMARY, padx=10, pady=10)
    frm_nav.pack(side='top', fill='x')

    # Main Content Area
    frm_content = Frame(frm, bg=COLOR_FRAME_BG, padx=20, pady=20)
    frm_content.pack(side='right', fill='both', expand=True)

    def logout():
        frm.destroy()
        main_frame()

    # Function to clear and display new content
    def show_content(frame_func):
        # Clear previous content
        for widget in frm_content.winfo_children():
            widget.destroy()
        frame_func(frm_content)

    # --- Sub-frame functions (for the main content area) ---
    def f_open(parent):
        # This function encapsulates the original open() logic

        def save():
            uname = e_name.get()
            uemail = e_email.get()
            umob = e_mob.get()
            uadr = e_adr.get()
            uadhar = e_adhar.get()
            upan = e_pan.get()
            udob = e_dob.get()
            ubal = 0
            upass = generator.generate_password()
            uopendate = time.strftime("%d-%b-%Y %r")

            # Simple validation (more comprehensive validation would be needed)
            if not all([uname, uemail, umob, uadr, uadhar, upan, udob]):
                messagebox.showerror("Open Account", "All fields must be filled.")
                return

            conobj = sqlite3.connect(database='bank.sqlite')
            curobj = conobj.cursor()

            # Check for duplicate Adhar/PAN/Email (best practice)
            curobj.execute('SELECT * FROM account WHERE adhar=? OR pan=? OR email=?', (uadhar, upan, uemail))
            if curobj.fetchone() is not None:
                messagebox.showerror("Open Account", "Account already exists for this Adhar/PAN/Email.")
                conobj.close()
                return

            query = 'insert into account values(?,?,?,?,?,?,?,?,?,?,?)'
            curobj.execute(query, (None, uname, upass, uadhar, upan, uemail, umob, ubal, uadr, udob, uopendate))
            conobj.commit()

            # Get new ACN
            query_acn = 'select max(acno) from account'
            curobj.execute(query_acn)
            uacn = curobj.fetchone()[0]
            conobj.close()

            messagebox.showinfo('Account', 'Account opened successfully!')
            # Clear fields
            for entry in [e_name, e_email, e_mob, e_adr, e_adhar, e_pan, e_dob]:
                entry.delete(0, "end")
            e_name.focus()

            # Email Credentials
            usub = "Account Opened in ABC Bank"
            utext = f'''Dear {uname},
We have successfully opened your account in our bank.
Your ACN: {uacn}
Your Temporary Password: {upass}

Thanks,
ABC Bank, Noida
'''
            try:
                mailing.send_acn_cred(uemail, usub, utext)
                messagebox.showinfo("Email", "Credential has been sent to customer mail")
            except:
                msg = '''Something went wrong while sending email.
Kindly check internet connectivity or mail id.'''
                messagebox.showerror("Email Error", msg)

        # Layout using Grid
        lbl_title = Label(parent, text='Open New Account', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=4, pady=10)

        fields = [('Name', 'e_name'), ('Adhar', 'e_adhar'), ('Email', 'e_email'), ('PAN', 'e_pan'),
                  ('Mobile', 'e_mob'), ('DOB', 'e_dob'), ('Address', 'e_adr')]

        entries = {}

        for i, (label_text, entry_name) in enumerate(fields):
            row = (i // 2) + 1
            col_offset = (i % 2) * 2

            Label(parent, text=f'{label_text}', font=FONT_BODY, bg=COLOR_FRAME_BG).grid(row=row, column=col_offset, sticky='w', padx=10, pady=5)
            ent = Entry(parent, bd=1, relief='solid', font=FONT_BODY, width=25)
            ent.grid(row=row, column=col_offset + 1, sticky='w', padx=10, pady=5)
            entries[entry_name] = ent

        e_name, e_email, e_mob, e_adr, e_adhar, e_pan, e_dob = \
            entries['e_name'], entries['e_email'], entries['e_mob'], entries['e_adr'], entries['e_adhar'], entries['e_pan'], entries['e_dob']

        e_name.focus()

        def open_calendar():
            top = Toplevel(parent)
            top.title("Select Date")
            top.geometry("250x240+700+600")
            top.grab_set()

            cal = Calendar(top, selectmode='day', year=date.today().year,
                           month=date.today().month, day=date.today().day,
                           date_pattern='%d-%m-%Y') # Changed date pattern for consistency with code
            cal.pack(pady=10)

            def pick_date():
                selected = cal.get_date()
                e_dob.delete(0, "end")
                e_dob.insert(0, selected)
                top.destroy()

            Button(top, text="Select", command=pick_date, font=FONT_BUTTON, bg=COLOR_ACCENT, bd=0).pack(pady=5)

        btn_calendar = Button(parent, text="📅", command=open_calendar, font=FONT_BODY, bg=COLOR_FRAME_BG, bd=0)
        btn_calendar.grid(row=4, column=3, sticky='w', padx=(0, 10))

        btn_save = Button(parent, bd=0, font=FONT_BUTTON, text='Create Account',
                          bg=COLOR_PRIMARY, fg='white', command=save, padx=15, pady=5)
        btn_save.grid(row=6, column=1, pady=20, padx=10, sticky='e')

        btn_reset = Button(parent, bd=0, font=FONT_BUTTON, text='Reset Form', bg=COLOR_ACCENT, fg=COLOR_TEXT, padx=15, pady=5)
        btn_reset.grid(row=6, column=2, pady=20, padx=10, sticky='w')

    def f_close(parent):
        # This function encapsulates the original close() logic
        lbl_title = Label(parent, text='Close Account', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=2, pady=10)

        def send_otp():
            uacn = e_acn.get()

            if len(uacn) == 0:
                messagebox.showerror("Close Account", "ACN cannot be empty.")
                return

            conobj = sqlite3.connect(database='bank.sqlite')
            curobj = conobj.cursor()
            query = 'select name,email,password,bal from account where acno=?'
            curobj.execute(query, (uacn,))
            row = curobj.fetchone()
            conobj.close()

            if row == None:
                messagebox.showerror("Close Account", "Record not found for this ACN.")
                return

            name, email, _, balance = row

            if balance > 0:
                messagebox.showerror("Close Account", f"Account has a balance of ₹{balance:.2f}. Balance must be zero to close.")
                return

            otp = generator.generate_otp()
            utext = f'''Dear {name},
Kindly share OTP {otp} with the bank administrator to authorize the closing of your account ({uacn}).

Thanks,
ABC Bank, Noida
'''
            try:
                mailing.send_close_otp(email, "OTP to Close Account", utext)
                messagebox.showinfo("Account", "OTP has been sent to customer mail for verification.")

                attmpt = 1
                while attmpt <= 3:
                    uotp = simpledialog.askstring("OTP Verification", "Enter OTP from customer email", parent=parent)
                    if str(otp) == uotp:
                        conobj = sqlite3.connect(database='bank.sqlite')
                        curobj = conobj.cursor()
                        query_del_acc = "delete from account where acno=?"
                        curobj.execute(query_del_acc, (uacn,))
                        # Note: Ideally also delete from txn_history or set up foreign keys
                        conobj.commit()
                        conobj.close()
                        messagebox.showinfo("Close Account", "Account successfully closed!")
                        e_acn.delete(0, 'end')
                        break
                    else:
                        attmpt += 1
                        if attmpt <= 3:
                            messagebox.showerror("Close Account", f"Invalid OTP. {4-attmpt} attempt(s) left.")
                        else:
                            messagebox.showerror("Close Account", "Maximum attempts completed. Please resend OTP.")
            except Exception as e:
                msg = '''Something went wrong during email/closing process.
Kindly check internet connectivity or ACN/email ID.'''
                messagebox.showerror("Error", msg)


        lbl_acn = Label(parent, text='Customer ACN', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
        lbl_acn.grid(row=1, column=0, sticky='w', padx=10, pady=10)

        e_acn = Entry(parent, font=FONT_BODY, bd=1, relief='solid', width=25)
        e_acn.grid(row=1, column=1, sticky='w', padx=10, pady=10)
        e_acn.focus()

        btn_otp = Button(parent, text='Send OTP to Customer', bg='#E53935', fg='white', command=send_otp,
                         font=FONT_BUTTON, bd=0, padx=15, pady=5)
        btn_otp.grid(row=2, column=1, sticky='w', padx=10, pady=20)

    def f_view(parent):
        # This function encapsulates the original view() logic
        lbl_title = Label(parent, text='View Customer Account', font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
        lbl_title.grid(row=0, column=0, columnspan=2, pady=10)

        def view_customer():
            uacn = e_acn.get()
            if len(uacn) == 0:
                messagebox.showerror("View Account", "ACN cannot be empty.")
                return

            conobj = sqlite3.connect(database='bank.sqlite')
            curobj = conobj.cursor()
            query = 'select * from account where acno=?'
            curobj.execute(query, (uacn,))
            row = curobj.fetchone()
            conobj.close()

            if row == None:
                messagebox.showerror("View", "Record not found")
                # Clear details if not found
                lbl_details.config(text="")
            else:
                details = f'''
Name:           {row[1]}
Balance (₹):    {row[7]:.2f}
Mobile:         {row[6]}
Email:          {row[5]}
Open Date:      {row[10]}
Adhar:          {row[3]}
PAN:            {row[4]}
'''
                lbl_details.config(text=details)


        lbl_acn = Label(parent, text='Enter ACN', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
        lbl_acn.grid(row=1, column=0, sticky='w', padx=10, pady=10)

        e_acn = Entry(parent, font=FONT_BODY, bd=1, relief='solid', width=25)
        e_acn.grid(row=1, column=1, sticky='w', padx=10, pady=10)
        e_acn.focus()

        btn_view = Button(parent, text='View Details', bg=COLOR_SECONDARY, fg='white', command=view_customer,
                          font=FONT_BUTTON, bd=0, padx=15, pady=5)
        btn_view.grid(row=1, column=2, sticky='w', padx=10, pady=10)

        # Details display area
        lbl_details = Label(parent, text='', font=('Courier New', 12), justify='left', bg=COLOR_FRAME_BG, fg=COLOR_TEXT, padx=20, pady=10)
        lbl_details.grid(row=2, column=0, columnspan=3, sticky='w', padx=10, pady=20)


    # Admin Nav Buttons in header frame
    lbl_wel = Label(frm_nav, text='Welcome Admin', font=FONT_HEADING, bg=COLOR_PRIMARY, fg='white')
    lbl_wel.pack(side='left', padx=10)

    btn_logout = Button(frm_nav, text='Logout', bg=COLOR_ACCENT, fg=COLOR_TEXT,
                        font=FONT_BUTTON, bd=0, padx=10, pady=5, command=logout)
    btn_logout.pack(side='right', padx=10)

    # Functional Buttons
    btn_open = Button(frm_nav, text='Open Account', bg='white', command=lambda: show_content(f_open),
                      font=FONT_BUTTON, bd=0, fg=COLOR_PRIMARY, padx=10, pady=5)
    btn_open.pack(side='left', padx=(30, 10))

    btn_close = Button(frm_nav, text='Close Account', bg='white', command=lambda: show_content(f_close),
                       font=FONT_BUTTON, bd=0, fg='#E53935', padx=10, pady=5)
    btn_close.pack(side='left', padx=10)

    btn_view = Button(frm_nav, text='View Account', bg='white', command=lambda: show_content(f_view),
                      font=FONT_BUTTON, bd=0, fg='#1976D2', padx=10, pady=5) # Blue for info
    btn_view.pack(side='left', padx=10)

    # Show default content on load
    show_content(f_open)


def main_frame():
    def refresh_captch():
        nonlocal gen_captch
        gen_captch = generator.generate_captcha()
        lbl_captch.config(text=gen_captch)

    def call_fp_frame():
        frm.destroy()
        frm_login.destroy()
        fp_frame()

    def login():
        utype = cb_user.get()
        uacn = e_acn.get()
        upass = e_pass.get()
        ucaptcha = e_captcha.get()

        if not all([utype, uacn, upass, ucaptcha]):
            messagebox.showerror("Login", "All fields are required.")
            return

        if ucaptcha.replace(' ', '') != gen_captch.replace(' ', ''):
            messagebox.showerror("Login", "Invalid captcha")
            refresh_captch() # Refresh captcha on failure
            return

        if utype == "Admin":
            if uacn == '-1' and upass == 'Admin':
                frm.destroy()
                frm_login.destroy()
                admin_frame()
            else:
                messagebox.showerror("Login", "Invalid Admin ACN/Pass")
        elif utype == "Customer":
            try:
                uacn_int = int(uacn)
                conobj = sqlite3.connect(database='bank.sqlite')
                curobj = conobj.cursor()
                query = 'select * from account where acno=? and password=?'
                curobj.execute(query, (uacn_int, upass))
                tup = curobj.fetchone()
                conobj.close()
                if tup == None:
                    messagebox.showerror('Login', 'Invalid Customer ACN/Pass')
                    refresh_captch()
                else:
                    frm.destroy()
                    frm_login.destroy()
                    customer_frame(tup)
            except ValueError:
                messagebox.showerror('Login', 'ACN must be a number.')
                refresh_captch()
        else:
            messagebox.showerror("Login", "Invalid user type selected.")
            refresh_captch()

    # Modernized Login Frame (Center the login box)
    frm = Frame(root, highlightbackground='black', highlightthickness=2, bg=COLOR_BACKGROUND)
    frm.place(relx=0, rely=.15, relwidth=1, relheight=.75)

    frm_login = Frame(frm, bg=COLOR_FRAME_BG, bd=1, relief='solid', padx=30, pady=30)
    frm_login.place(relx=0.5, rely=0.5, anchor='center')

    lbl_heading = Label(frm_login, text="User Login", font=FONT_HEADING, bg=COLOR_FRAME_BG, fg=COLOR_PRIMARY)
    lbl_heading.grid(row=0, column=0, columnspan=2, pady=15)

    # User Type
    lbl_user = Label(frm_login, text='User Type', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_user.grid(row=1, column=0, sticky='w', pady=5, padx=10)

    # Use Combobox from tkinter.ttk (re-imported above)
    cb_user = Combobox(frm_login, values=['Customer', 'Admin'], font=FONT_BODY, state='readonly', width=28)
    cb_user.current(0)
    cb_user.grid(row=1, column=1, pady=5, padx=10)

    # ACN
    lbl_acn = Label(frm_login, text='Account No.', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_acn.grid(row=2, column=0, sticky='w', pady=5, padx=10)

    e_acn = Entry(frm_login, font=FONT_BODY, bd=1, relief='solid', width=30)
    e_acn.grid(row=2, column=1, pady=5, padx=10)
    e_acn.focus()

    # Password
    lbl_pass = Label(frm_login, text='Password', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_pass.grid(row=3, column=0, sticky='w', pady=5, padx=10)

    e_pass = Entry(frm_login, font=FONT_BODY, bd=1, relief='solid', width=30, show='*')
    e_pass.grid(row=3, column=1, pady=5, padx=10)

    # Captcha Display
    gen_captch = generator.generate_captcha()

    frm_captcha_display = Frame(frm_login, bg=COLOR_FRAME_BG)
    frm_captcha_display.grid(row=4, column=1, sticky='w', pady=5, padx=10)

    lbl_captch = Label(frm_captcha_display, text=gen_captch, width=15, font=('Comic Sans MS', 14, 'bold')
                       , bg=COLOR_SECONDARY, fg='white', bd=1, relief='raised', anchor='center')
    lbl_captch.pack(side='left')

    btn_refresh = Button(frm_captcha_display, text='🔄', bg=COLOR_ACCENT, fg=COLOR_TEXT,
                         font=('arial', 10), command=refresh_captch, bd=0, padx=5, pady=5)
    btn_refresh.pack(side='left', padx=5)

    # Captcha Entry
    lbl_user_captch = Label(frm_login, text='Enter Captcha', font=FONT_BODY, bg=COLOR_FRAME_BG, fg=COLOR_TEXT)
    lbl_user_captch.grid(row=5, column=0, sticky='w', pady=5, padx=10)

    e_captcha = Entry(frm_login, font=FONT_BODY, bd=1, relief='solid', width=30)
    e_captcha.grid(row=5, column=1, pady=5, padx=10)

    # Buttons
    btn_frame = Frame(frm_login, bg=COLOR_FRAME_BG)
    btn_frame.grid(row=6, column=0, columnspan=2, pady=20)

    btn_login = Button(btn_frame, text='Login', bg=COLOR_PRIMARY, fg='white',
                       font=FONT_BUTTON, bd=0, padx=15, pady=5, command=login)
    btn_login.pack(side='left', padx=10)

    btn_reset = Button(btn_frame, text='Reset', bg=COLOR_ACCENT, fg=COLOR_TEXT,
                       font=FONT_BUTTON, bd=0, padx=15, pady=5)
    btn_reset.pack(side='left', padx=10)

    btn_fp = Button(frm_login, text='Forgot Password?', bg=COLOR_FRAME_BG, fg='#1976D2', command=call_fp_frame,
                    font=('arial', 10), bd=0)
    btn_fp.grid(row=7, column=0, columnspan=2, pady=10)


# --- Root Window Setup (Header/Footer) ---

# Header Frame
frm_header = Frame(root, bg=COLOR_PRIMARY, height=100)
frm_header.pack(side='top', fill='x')

# Title (Centered in header)
lbl_title = Label(frm_header, text="ABC Bank Automation System",
                  font=FONT_TITLE, bg=COLOR_PRIMARY, fg='white')
lbl_title.pack(pady=5)

# Date/Time (Under title)
lbl_dt = Label(frm_header, text='', font=('Arial', 12), bg=COLOR_PRIMARY, fg=COLOR_ACCENT)
lbl_dt.pack()
update_time()

# Logo (Placed on the left of the header)
try:
    img = Image.open('logo.jpg').resize((180, 80))
except FileNotFoundError:
    img = Image.new('RGB', (180, 80), color='gray') # Placeholder if logo.jpg is missing
img_pil = ImageTk.PhotoImage(img, master=root)
lbl_logo = Label(root, image=img_pil, bg=COLOR_PRIMARY)
lbl_logo.place(relx=0, rely=0, width=200, height=100)
update_logo() # Start the logo rotation (if logos exist)


# Footer (Standardizing font/color)
lbl_footer = Label(root, text='Developed by: Team DUCAT | 📞 9999999999',
                   font=('Arial', 10), bg=COLOR_BACKGROUND, fg=COLOR_TEXT, pady=10)

lbl_footer.pack(side='bottom', fill='x')

main_frame()

root.mainloop()