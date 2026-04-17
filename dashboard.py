from tkinter import *
from PIL import Image, ImageTk
import mysql.connector
from tkinter import ttk, messagebox
from employee import employeeClass
from supplier import SupplierClass
from category import category
from product import products
from sales import SaleClass
import os
import time


class IMS:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1350x700+0+0')
        self.root.title("Inventory Management System | Developed by ThanHtikeZaw")
        self.root.config(bg='white')

        # BASE PATH (IMPORTANT FIX)
        self.base_dir = os.path.dirname(__file__)

        # ---------------- TITLE ----------------
        img1_path = os.path.join(self.base_dir, "images", "logo1.PNG")
        self.icon = Image.open(img1_path)
        self.icon = self.icon.resize((140, 70), Image.Resampling.LANCZOS)
        self.icon = ImageTk.PhotoImage(self.icon)

        title = Label(
            self.root,
            text='Inventory Management System',
            image=self.icon,
            compound='left',
            font=('Times New Roman', 40, 'bold'),
            bg='#010c48',
            fg='white',
            anchor='w',
            padx=20
        )
        title.place(x=0, y=0, relwidth=1, height=70)

        # ---------------- LOGOUT ----------------
        btn_logout = Button(
            self.root,
            text='Logout',
            command=self.logout,
            font=('Times New Roman', 15, 'bold'),
            bg='white',
            fg='#010c48'
        )
        btn_logout.place(x=1150, y=10, width=150, height=50)

        # ---------------- CLOCK ----------------
        self.lbl_clock = Label(
            self.root,
            text='Welcome to Inventory Management System',
            font=('Times New Roman', 15, 'bold'),
            bg='#4d636d',
            fg='white'
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        # ---------------- LEFT MENU ----------------
        img2_path = os.path.join(self.base_dir, "images", "Lmenu.PNG")
        self.MenuLogo = Image.open(img2_path)
        self.MenuLogo = self.MenuLogo.resize((200, 200), Image.Resampling.LANCZOS)
        self.MenuLogo = ImageTk.PhotoImage(self.MenuLogo)

        Leftmenu = Frame(self.root, bd=2, relief=RIDGE, bg='white')
        Leftmenu.place(x=0, y=102, width=200, height=585)

        lbl_menulogo = Label(Leftmenu, image=self.MenuLogo)
        lbl_menulogo.pack(side=TOP, fill=X)

        Label(Leftmenu, text='Menu', font=('Times New Roman', 20, 'bold'),
              bg='#009688', fg='black').pack(side=TOP, fill=X)

        Button(Leftmenu, text='Employees', command=self.employee,
               font=('Times New Roman', 20, 'bold'), bg='white').pack(fill=X)

        Button(Leftmenu, text='Supplier', command=self.supplier,
               font=('Times New Roman', 20, 'bold'), bg='white').pack(fill=X)

        Button(Leftmenu, text='Category', command=self.category,
               font=('Times New Roman', 20, 'bold'), bg='white').pack(fill=X)

        Button(Leftmenu, text='Products', command=self.product,
               font=('Times New Roman', 20, 'bold'), bg='white').pack(fill=X)

        Button(Leftmenu, text='Sales', command=self.sale,
               font=('Times New Roman', 20, 'bold'), bg='white').pack(fill=X)

        Button(Leftmenu, text='Exit',
               command=self.root.quit,
               font=('Times New Roman', 20, 'bold'),
               bg='white').pack(fill=X)

        # ---------------- DASHBOARD BOXES ----------------
        self.lbl_employee = Label(self.root, text='Total Employee\n[0]',
                                  bd=5, relief=RIDGE, bg='#33bbf9', fg='white',
                                  font=('goudy old style', 20, 'bold'))
        self.lbl_employee.place(x=300, y=120, height=150, width=300)

        self.lbl_supplier = Label(self.root, text='Total Supplier\n[0]',
                                  bd=5, relief=RIDGE, bg='#ff5722', fg='white',
                                  font=('goudy old style', 20, 'bold'))
        self.lbl_supplier.place(x=650, y=120, height=150, width=300)

        self.lbl_category = Label(self.root, text='Total Category\n[0]',
                                  bd=5, relief=RIDGE, bg='#009688', fg='white',
                                  font=('goudy old style', 20, 'bold'))
        self.lbl_category.place(x=1000, y=120, height=150, width=300)

        self.lbl_product = Label(self.root, text='Total Product\n[0]',
                                 bd=5, relief=RIDGE, bg='#607d8b', fg='white',
                                 font=('goudy old style', 20, 'bold'))
        self.lbl_product.place(x=300, y=300, height=150, width=300)

        self.lbl_sales = Label(self.root, text='Total Sales\n[0]',
                               bd=5, relief=RIDGE, bg='#ffc107', fg='white',
                               font=('goudy old style', 20, 'bold'))
        self.lbl_sales.place(x=650, y=300, height=150, width=300)

        # ---------------- FOOTER ----------------
        Label(self.root,
              text='IMS | Developed by ThanHtikeZaw',
              font=('Times New Roman', 10, 'bold'),
              bg='#4d636d', fg='white').pack(side=BOTTOM, fill=X)

        self.update_content()

    # ---------------- MODULE WINDOWS ----------------
    def employee(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = employeeClass(self.new_win)

    def supplier(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = SupplierClass(self.new_win)

    def category(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = category(self.new_win)

    def product(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = products(self.new_win)

    def sale(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = SaleClass(self.new_win)

    # ---------------- UPDATE DASHBOARD ----------------
    def update_content(self):
        try:
            db = mysql.connector.connect(
                host='localhost',
                user='root',
                passwd='YOUR_PASSWORD',   # CHANGE THIS
                database='ims'
            )
            cur = db.cursor()

            cur.execute("SELECT * FROM product")
            self.lbl_product.config(text=f"Total Product\n[{len(cur.fetchall())}]")

            cur.execute("SELECT * FROM supplier")
            self.lbl_supplier.config(text=f"Total Supplier\n[{len(cur.fetchall())}]")

            cur.execute("SELECT * FROM category")
            self.lbl_category.config(text=f"Total Category\n[{len(cur.fetchall())}]")

            cur.execute("SELECT * FROM employee")
            self.lbl_employee.config(text=f"Total Employee\n[{len(cur.fetchall())}]")

            bill_path = os.path.join(self.base_dir, "bill")
            bill_count = len(os.listdir(bill_path))
            self.lbl_sales.config(text=f"Total Sales\n[{bill_count}]")

            time_ = time.strftime('%I:%M:%S')
            date_ = time.strftime('%d-%m-%Y')

            self.lbl_clock.config(
                text=f'Welcome | Date: {date_} | Time: {time_}'
            )

            self.lbl_clock.after(1000, self.update_content)

        except Exception as ex:
            messagebox.showerror("Error", str(ex))

    # ---------------- LOGOUT ----------------
    def logout(self):
        self.root.destroy()
        os.system("python login.py")


if __name__ == "__main__":
    root = Tk()
    obj = IMS(root)
    root.mainloop()