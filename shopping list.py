from tkinter import*
from tkinter import ttk 
from datetime import datetime
from tkinter import messagebox
import sqlite3

con = sqlite3.connect("customer data.db")
cursor = con.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS Bill_history(Bill_id INTEGER PRIMARY KEY AUTOINCREMENT, Customer_name TEXT, Phone_number INTEGER,Bill_date TEXT, Bill_time TEXT,Grand_total REAL)")

cursor.execute("CREATE TABLE IF NOT EXISTS Bill_items(Item_id INTEGER PRIMARY KEY AUTOINCREMENT,Bill_id INTEGER,Barcode TEXT,Product TEXT,Price REAL,Quantity INTEGER,Total REAL)")

con.commit()

#main window

window = Tk()
window.title("Shopping List Manager")
window.geometry("900x600")
window.config(bg="light gray")

# VARIABLES

grand_total = 0

# TITLE

Label(window,text="SHOPPING LIST MANAGER - BILLING SYSTEM",font=("Times New Roman",20,"bold"), bg="Dark Blue", fg="white", pady=12).pack(fill=X)

#datetime 

current_date = datetime.now().strftime("%d-%m-%Y")
current_time = datetime.now().strftime("%I:%M %p")

Label(window, text="DATE :", font=("Arial",13, "bold"),bg="light gray").place(x=20, y=70)
Label(window, text=current_date, font=("Arial",13),bg="light gray").place(x=90, y=70)

Label(window, text="TIME :", font=("Arial",13,"bold"),bg="light gray").place(x=20, y=110)
Label(window, text=current_time, font=("Arial",13),bg="light gray").place(x=90, y=110)

# CUSTOMER DETAILS

Label(window, text="Customer Name", font=("Arial", 12),bg="light gray").place(x=50, y=200)
customer_entry = Entry(window, font=("Arial", 12), width=25)
customer_entry.place(x=200, y=200)

Label(window, text="Phone Number", font=("Arial", 12), bg="light gray").place(x=50, y=250)
phone_entry = Entry(window, font=("Arial", 12), width=25)
phone_entry.place(x=200, y=250)

# PRODUCT DETAILS

Label(window, text="Barcode", font=("Arial", 12), bg="light gray").place(x=50, y=300)
barcode_entry = Entry(window, font=("Arial", 12), width=25)
barcode_entry.place(x=200, y=300)

Label(window, text="Product", font=("Arial", 12), bg="light gray").place(x=50, y=350)
product_entry = Entry(window, font=("Arial", 12), width=25)
product_entry.place(x=200, y=350)

Label(window, text="Price", font=("Arial", 12), bg="light gray").place(x=50, y=400)
price_entry = Entry(window, font=("Arial", 12), width=25)
price_entry.place(x=200, y=400)

Label(window, text="Quantity", font=("Arial", 12), bg="light gray").place(x=50, y=450)
quantity_entry = Entry(window, font=("Arial", 12), width=25)
quantity_entry.place(x=200, y=450)

Label(window,text="SHOPPING CART",font=("Times New Roman",18,"bold"),bg="light gray",fg="#2C3E50").place(x=835,y=100)

# BUTTON

add_button = Button(
    window, text="Add Item", font=("Arial", 12, "bold"), bg="green", fg="white", width=15)
add_button.place(x=150, y=530)

# SHOPPING CART

columns = ("Barcode", "Product", "Price", "Qty", "Total")

cart = ttk.Treeview(window, columns=columns, show="headings", height=15)

for col in columns:
    cart.heading(col, text=col)
    cart.column(col, width=150, anchor=CENTER)

cart.place(x=530, y=150)

#GRAND TOTAL

total_label = Label( window, text="Grand Total : ₹0", font=("Arial",16, "bold"), bg="white", fg="blue")
total_label.place(x=850, y=500)

#OTHER BUTTONS

save_button = Button(window,text="Save",font=("Arial", 12, "bold"),bg="blue",fg="white",width=15)
save_button.place(x=680, y=550)

clear_button = Button( window, text="Clear", font=("Arial", 12, "bold"), bg="orange", width=15)
clear_button.place(x=855, y=550)

def exit_app():
    con.close()         
    window.destroy()     
exit_button = Button(window,text="Exit",font=("Arial", 12, "bold"),bg="#E74C3C",fg="white",width=15,command=exit_app)

exit_button.place(x=1030, y=550)

#ADD ITEM FUNCTIONS

def add_item():

    global grand_total

    barcode = barcode_entry.get()
    product = product_entry.get()
    price = price_entry.get()
    quantity = quantity_entry.get()

    if barcode == "" or product == "" or price == "" or quantity == "":
        return

    total = int(price) * int(quantity)

    cart.insert(
        "",
        END,
        values=(barcode, product, price, quantity, total)
    )

    grand_total += total

    total_label.config(text=f"Grand Total : ₹{grand_total}")

    barcode_entry.delete(0, END)
    product_entry.delete(0, END)
    price_entry.delete(0, END)
    quantity_entry.delete(0, END)

# Connect Add button

add_button.config(command=add_item)

# Connect Save button

def save_data():

    if customer_entry.get() == "" or phone_entry.get() == "":
        messagebox.showwarning("Warning", "Enter customer details!")
        return

    if len(cart.get_children()) == 0:
        messagebox.showwarning("Warning", "Add at least one product!")
        return

    cursor.execute("INSERT INTO Bill_history(Customer_name, Phone_number, Bill_date, Bill_time, Grand_total)VALUES (?,?,?,?,?)",
    (customer_entry.get(), phone_entry.get(), current_date, current_time, grand_total))

    bill_id = cursor.lastrowid

    for row in cart.get_children():

        values = cart.item(row)["values"]

        cursor.execute("INSERT INTO Bill_items(Bill_id, Barcode, Product, Price, Quantity, Total)VALUES(?,?,?,?,?,?)",
            (
                bill_id,
                values[0],
                values[1],
                values[2],
                values[3],
                values[4]
            )
        )

    con.commit()

    messagebox.showinfo("Success", "Data Saved Successfully!")

    clear_all()
    
save_button.config(command=save_data)


# CLEAR ALL

def clear_all():

    global grand_total

    customer_entry.delete(0, END)
    phone_entry.delete(0, END)

    barcode_entry.delete(0, END)
    product_entry.delete(0, END)
    price_entry.delete(0, END)
    quantity_entry.delete(0, END)

    for item in cart.get_children():
        cart.delete(item)

    grand_total = 0

    total_label.config(text="Grand Total : ₹0")


clear_button.config(command=clear_all)


window.mainloop()