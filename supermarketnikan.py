import os
import customtkinter as ctk
from tkinter import messagebox

PRODUCT_FILE = "product.txt"
ADMIN_PASSWORD = "1234"

products_data = {}
customer_entries = {}
admin_entries = {}
app1 = None

def initialize_product_file():
    if not os.path.exists(PRODUCT_FILE):
        with open(PRODUCT_FILE, "w", encoding="utf-8") as f:
            f.write("sib,15000\n")
            f.write("shir,22000\n")
            f.write("nan,5000\n")

def load_products():
    global products_data
    products_data.clear()
    initialize_product_file()
    try:
        with open(PRODUCT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if "," in line:
                    try:
                        name, price = line.strip().split(",", 1)
                        products_data[name.strip()] = float(price.strip())
                    except ValueError:
                        continue
    except Exception as e:
        messagebox.showerror("File Error", f"Could not load products: {e}")
    return products_data



def save_products(products):
    with open(PRODUCT_FILE, "w", encoding="utf-8") as f:
        for name, price in products.items():
            f.write(f"{name},{price:.0f}\n")

def clear_window():
    if app1:
        for all_widgets in app1.winfo_children():
            all_widgets.destroy()

def delete_product_admin(product_name):
    if messagebox.askyesno("Confirm Deletion", f"'Aya az hazf {product_name} motmaen hastid ?'"):
        global products_data
        products_data.pop(product_name, None)
        save_products(products_data)
        show_admin_panel()


def add_product_popup():
    win = ctk.CTkToplevel(app1)
    win.title("Add new product")
    win.geometry("300x250")

    ctk.CTkLabel(win, text="Product name :", font=("Arial", 14)).place(x=50, y=20)
    name_entry = ctk.CTkEntry(win, width=200)
    name_entry.place(x=50, y=45)

    ctk.CTkLabel(win, text="Price(Tooman):", font=("Arial", 14)).place(x=50, y=80)
    price_entry = ctk.CTkEntry(win, width=200)
    price_entry.place(x=50, y=105)

    def save_new():
        global products_data
        name = name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Nam mahsol nemitavanad khali bashad.")
            return
        try:
            price = float(price_entry.get())
            if price <= 0:
                messagebox.showerror("Error", "Gheymat bayad adad mosbat bashad")
                return

            products_data[name] = price
            save_products(products_data)
            messagebox.showinfo("Info", f"Mahsool '{name}' ezafe shod.")
            win.destroy()
            show_admin_panel()
        except ValueError:
            messagebox.showerror("Error", "Gheymat bayad yek adad motabar bashad !")

    ctk.CTkButton(win, text="Save", font=("Arial", 16), fg_color="black", text_color="white", command=save_new).place(x=85, y=160)


def save_admin_changes():
    global products_data, admin_entries
    new_products = {}

    for original_name, (n_entry, p_entry) in admin_entries.items():
        new_name = n_entry.get().strip()
        try:
            new_price = float(p_entry.get())
            if new_name and new_price > 0:
                new_products[new_name] = new_price
            elif new_name and new_price <= 0:
                messagebox.showerror("Error", f"Gheymat '{new_name}' namotabar ast.")
                return
        except ValueError:
            messagebox.showerror("Error", f"Gheymat baraye '{new_name}' namotabar ast!")
            return

    products_data = new_products
    save_products(products_data)
    messagebox.showinfo("Info", "Taghirat ba movafaghiat sabt shod.")

def show_admin_panel():
    clear_window()
    app1.title("Admin Panel")
    global admin_entries
    admin_entries.clear()

    ctk.CTkLabel(app1, text="Admin panel",text_color="red", font=("Arial", 30, "bold")).place(x=215, y=20)

    frame = ctk.CTkFrame(app1,fg_color="black", width=500, height=350)
    frame.place(x=50, y=80)

    load_products()

    if not products_data:
        ctk.CTkLabel(frame, text="Hiach mahsoli yaft nashod.", font=("Arial", 16)).place(x=150, y=20)
        return

    row_y_offset = 10

    for name, price in products_data.items():
        row = ctk.CTkFrame(frame, width=480, height=35)
        row.place(x=10, y=row_y_offset)

        name_entry = ctk.CTkEntry(row, width=150, font=("Arial", 14))
        name_entry.insert(0, name)
        name_entry.place(x=10, y=5)

        price_entry = ctk.CTkEntry(row, width=100, font=("Arial", 14))
        price_entry.insert(0, str(price))
        price_entry.place(x=170, y=5)

        del_btn = ctk.CTkButton(row, text="Delete",text_color="black", width=60, fg_color="#aa3333",
                                command=lambda n=name: delete_product_admin(n))
        del_btn.place(x=390, y=5)

        admin_entries[name] = (name_entry, price_entry)
        row_y_offset += 45

    frame.update_idletasks()

    ctk.CTkButton(app1, text="Add product",fg_color="black",text_color="white", font=("Arial", 16),command=add_product_popup).place(x=150, y=460)
    ctk.CTkButton(app1, text="Save changes",fg_color="black",text_color="white", font=("Arial", 16),command=save_admin_changes).place(x=320, y=460)
    ctk.CTkButton(app1, text="Back",fg_color="black",text_color="white", font=("Arial", 16),command=login).place(x=240, y=500)

def show_customer_page():
    clear_window()
    app1.title("Products")
    global customer_entries
    customer_entries.clear()

    ctk.CTkLabel(app1, text="Products list",text_color="green", font=("Arial", 30, "bold")).place(x=210, y=17)

    frame = ctk.CTkFrame(app1,fg_color="#05B01A", width=500, height=350)
    frame.place(x=50, y=80)

    y_offset = 10
    load_products()

    for name, price in products_data.items():
        row = ctk.CTkFrame(frame,fg_color="#05B01A", width=480, height=30)
        row.place(x=10, y=y_offset)

        ctk.CTkLabel(row, text=f"{name} - {price:,.0f} Tooman",text_color="black", font=("Arial", 20)).place(x=10, y=5)

        entry = ctk.CTkEntry(row, width=60, placeholder_text="0")
        entry.place(x=380, y=3)
        customer_entries[name] = entry
        y_offset += 35

    ctk.CTkButton(app1, text="Factor",fg_color="black",text_color="white", font=("Arial", 16),command=show_invoice_page).place(x=230, y=450)
    ctk.CTkButton(app1, text="Back",fg_color="black",text_color="white", font=("Arial", 16),command=login).place(x=230, y=500)


def show_invoice_page():
    card = {}
    for name, entry in customer_entries.items():
        try:
            qty = int(entry.get() or 0)
            if qty > 0:
                card[name] = (qty, products_data[name])
        except ValueError:
            messagebox.showerror("Error", f"Vorodi baraye '{name}' namotabar ast!")
            return

    if not card:
        messagebox.showwarning("Error", "Hich kalaie entekhab nashode ast.")
        return

    clear_window()
    app1.title("Invoice")

    total = 0
    y_offset = 80

    ctk.CTkLabel(app1, text="Final invoice", font=("Arial", 24, "bold")).place(x=230, y=20)

    frame = ctk.CTkFrame(app1,fg_color="white", width=500, height=300)
    frame.place(x=50, y=80)

    for name, (qty, price) in card.items():
        line_total = qty * price
        total += line_total
        line_text = f"{name} x {qty} = {line_total:,.0f} Tooman"

        ctk.CTkLabel(frame, text=line_text,text_color="black", font=("Arial", 16, "bold")).place(x=20, y=y_offset, anchor="w")
        y_offset += 35

    ctk.CTkLabel(frame, text=f"\nTotal : {total:,.0f} Tooman",text_color="black", font=("Arial", 18, "bold")).place(x=20, y=y_offset,anchor="w")

    ctk.CTkButton(app1, text="Final purchase", fg_color="black", text_color="white", font=("Arial", 16),command=lambda: confirm_purchase()).place(x=150, y=480)
    ctk.CTkButton(app1, text="Back to shopping", fg_color="black", text_color="white", font=("Arial", 16),command=show_customer_page).place(x=330, y=480)


def confirm_purchase():
    messagebox.showinfo("Info", "Kharid shoma ba movafaghiat sabt shod. Mamnon az shoma .")
    login()

def account():
    clear_window()
    app1.title("Admin Login")

    ctk.CTkLabel(app1, text="Password :", font=("Arial", 20)).place(x=155, y=100)
    entpass = ctk.CTkEntry(app1, show="*", width=180)
    entpass.place(x=260, y=100)

    def checkpass():
        if entpass.get() == ADMIN_PASSWORD:
            show_admin_panel()
        else:
            messagebox.showerror("Error", "Password is incorrect!")

    ctk.CTkButton(app1, text="Login", font=("Arial", 20), fg_color="black", text_color="white", command=checkpass).place(x=230, y=180)
    ctk.CTkButton(app1, text="Back", font=("Arial", 20), fg_color="black", text_color="white", command=login).place(x=230, y=220)

initialize_product_file()

def login():
    clear_window()
    app1.title("Login")

    ctk.CTkLabel(app1, text="SuperMarket NIKAN", font=("Arial", 30, "bold"), text_color="green").place(x=150, y=80)

    ctk.CTkButton(app1, text="Customer", width=250, height=60, font=("Arial", 20), fg_color="black",text_color="white", command=show_customer_page).place(x=175, y=190)
    ctk.CTkButton(app1, text="Admin", width=250, height=60, font=("Arial", 20), fg_color="black",text_color="white", command=account).place(x=175, y=270)


if __name__ == "__main__":
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")

    app1 = ctk.CTk()
    app1.title("Login")
    app1.geometry("600x580")

    login()
    app1.mainloop()