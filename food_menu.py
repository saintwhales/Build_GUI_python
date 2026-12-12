from tkinter import *
from tkinter.ttk import *
from tkinter import ttk

root = Tk()
root.title = "Food Menu"
root.geometry("600x400")
root.configure(bg="red")

Label(root, text="Email").place(x=50, y=50)
Label(root, text="Password").place(x=50, y=80)

email_entry = Entry(root, width=40)
email_entry.place(x=120, y=50)
password_entry = Entry(root, width=40)
password_entry.place(x=120, y=80)

Label(
    root,
    text="What food would you like: Chicken sandwich, Beef burger, Pizza, Salad or None?",
).place(x=30, y=140)
s1 = Spinbox(root, values=("Chicken sandwich", "Beef burger", "Pizza", "Salad", "None"))
s1.place(x=200, y=160)

Label(
    root,
    text="What drink would you like: Coke, Fanta, Dr Pepper, Water or None?",
).place(x=50, y=190)
s2 = Spinbox(root, values=("Coke", "Fanta", "Dr Pepper", "Water", "None"))
s2.place(x=200, y=210)

Label(
    root,
    text="What dessert would you like: Ice Cream, Ice lolly, Brownie, Cake or None?",
).place(x=40, y=240)
s3 = Spinbox(root, values=("Ice Cream", "Ice Lolly", "Brownie", "Cake", "None"))
s3.place(x=200, y=260)


progress = Progressbar(root, orient=HORIZONTAL, length=100, mode="determinate")
progress.place(x=240, y=340)


def save_order():
    email = email_entry.get()
    password = password_entry.get()
    food = s1.get()
    drink = s2.get()
    dessert = s3.get()
    print("Email:", email)
    print("Password:", password)
    print("Food:", food)
    print("Drink:", drink)
    print("Dessert:", dessert)

    import time

    progress["value"] = 10
    root.update_idletasks()
    time.sleep(1)

    progress["value"] = 30
    root.update_idletasks()
    time.sleep(1)

    progress["value"] = 40
    root.update_idletasks()
    time.sleep(1)

    progress["value"] = 67
    root.update_idletasks()
    time.sleep(1)

    progress["value"] = 99
    root.update_idletasks()
    time.sleep(1)

    progress["value"] = 100


submit_btn = ttk.Button(
    root,
    text="Submit Order",
    width=30,
    command=save_order,
)
submit_btn.place(x=150, y=300)


root.mainloop()
