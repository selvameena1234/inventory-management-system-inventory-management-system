from tkinter import *
from PIL import ImageTk
from tkinter import ttk, messagebox
import mysql.connector
import os
import email_pass
import smtplib
import time


class loginclass:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1350x700+0+0')
        self.root.title("Login System | Developed by ThanHtikeZaw")
        self.root.config(bg='#fafafa')

        # BASE PATH (IMPORTANT FIX)
        self.base_dir = os.path.dirname(__file__)

        # ---------------- IMAGE FIX ----------------
        img_path = os.path.join(self.base_dir, "images", "icover.PNG")
        self.phone_image = ImageTk.PhotoImage(file=img_path)
        Label(self.root, image=self.phone_image, bd=0).place(x=0, y=0)

        # ---------------- LOGIN FRAME ----------------
        login_frame = Frame(self.root, bd=2, relief=RIDGE, bg='white')
        login_frame.place(x=1000, y=50, width=350, height=450)

        title = Label(
            login_frame,
            text='Login System',
            compound='left',
            font=('Elephant', 30, 'bold'),
            bg='#010c48',
            fg='white',
            anchor='w',
            padx=20
        )
        title.place(x=0, y=0, relwidth=1, height=70)

        # ---------------- VARIABLES ----------------
        self.employee_id = StringVar()
        self.password = StringVar()

        # ---------------- USERNAME ----------------
        Label(login_frame, text='Employee ID',
              font=('Andalus', 15), bg='white', fg='#767171').place(x=50, y=100)

        Entry(login_frame, textvariable=self.employee_id,
              font=('times new roman', 15), bg='#ECECEC').place(x=50, y=140, width=250)

        # ---------------- PASSWORD ----------------
        Label(login_frame, text='Password',
              font=('Andalus', 15), bg='white', fg='#767171').place(x=50, y=200)

        Entry(login_frame, textvariable=self.password,
              font=('times new roman', 15), bg='#ECECEC',
              show='*').place(x=50, y=240, width=250)

        # ---------------- LOGIN BUTTON ----------------
        Button(login_frame, text='Log in', command=self.login,
               font=('Arial Rounded MT Bold', 15),
               bg='#00B0F0', cursor='hand2').place(x=50, y=300, width=250, height=35)

        # ---------------- FORGET PASSWORD ----------------
        Button(login_frame, text='Forget Password?',
               command=self.forget_window,
               font=('times new roman', 13),
               bg='white', fg='#00759E', bd=0).place(x=100, y=390)

        # ---------------- REGISTER ----------------
        register_frame = Frame(self.root, bd=2, relief=RIDGE, bg='white')
        register_frame.place(x=1000, y=570, width=350, height=60)

        Label(register_frame, text="Don't have an account?",
              font=('times new roman', 13), bg='white').place(x=40, y=20)

        Button(register_frame, text='Sign UP',
               font=('times new roman', 13, 'bold'),
               bg='white', fg='#00759E', bd=0).place(x=200, y=17)

    # ---------------- LOGIN FUNCTION ----------------
    def login(self):
        try:
            db = mysql.connector.connect(
                host='localhost',
                user='root',
                passwd='selva123',   # CHANGE THIS
                database='ims'
            )
            cur = db.cursor()

            if self.employee_id.get() == '' or self.password.get() == '':
                messagebox.showerror('Error', 'All Fields are required', parent=self.root)
                return

            cur.execute(
                'SELECT utype FROM employee WHERE eid=%s AND passwd=%s',
                (self.employee_id.get(), self.password.get())
            )
            user = cur.fetchone()

            if user is None:
                messagebox.showerror('Error', 'Invalid Username/Password', parent=self.root)
            else:
                if user[0] == 'Admin':
                    self.root.destroy()
                    os.system("python dashboard.py")
                else:
                    self.root.destroy()
                    os.system("python billing.py")

        except Exception as ex:
            messagebox.showerror('Error', f'Error Due to: {str(ex)}', parent=self.root)

    # ---------------- FORGET PASSWORD ----------------
    def forget_window(self):
        try:
            if self.employee_id.get() == '':
                messagebox.showerror('Error', 'Employee ID required', parent=self.root)
                return

            db = mysql.connector.connect(
                host='localhost',
                user='root',
                passwd='selva123@',
                database='ims'
            )
            cur = db.cursor()

            cur.execute('SELECT email FROM employee WHERE eid=%s', (self.employee_id.get(),))
            email = cur.fetchone()

            if email is None:
                messagebox.showerror('Error', 'Invalid Employee ID', parent=self.root)
                return

            self.var_otp = StringVar()
            self.var_new_password = StringVar()
            self.var_conf_password = StringVar()

            self.forget_win = Toplevel(self.root)
            self.forget_win.title('RESET PASSWORD')
            self.forget_win.geometry('400x350+500+100')
            self.forget_win.focus_force()

            Label(self.forget_win, text='Reset Password',
                  font=('goudy old style', 15, 'bold'),
                  bg='#3f51b5', fg='white').pack(side=TOP, fill=X)

            Label(self.forget_win, text='Enter OTP sent to Email',
                  font=('times new roman', 15)).place(x=20, y=60)

            Entry(self.forget_win, textvariable=self.var_otp,
                  font=('times new roman', 15), bg='lightyellow').place(x=20, y=100, width=250, height=30)

            Button(self.forget_win, text='Submit',
                   font=('times new roman', 15), bg='lightblue').place(x=280, y=100, height=30)

            Label(self.forget_win, text='New Password',
                  font=('times new roman', 15)).place(x=20, y=160)

            Entry(self.forget_win, textvariable=self.var_new_password,
                  font=('times new roman', 15), bg='lightyellow').place(x=20, y=190, width=250, height=30)

            Label(self.forget_win, text='Confirm Password',
                  font=('times new roman', 15)).place(x=20, y=225)

            Entry(self.forget_win, textvariable=self.var_conf_password,
                  font=('times new roman', 15), bg='lightyellow').place(x=20, y=255, width=250, height=30)

            Button(self.forget_win, text='Update',
                   state=DISABLED,
                   font=('times new roman', 15),
                   bg='lightblue').place(x=150, y=300, width=100, height=30)

        except Exception as ex:
            messagebox.showerror('Error', f'Error Due to: {str(ex)}', parent=self.root)


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    root = Tk()
    obj = loginclass(root)
    root.mainloop()