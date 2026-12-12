from tkinter import *
from tkinter.ttk import *
from tkinter import ttk

root = Tk()
root.title = "Bakery Order Form"
root.geometry("600x400")

Label(root, text="Breakfast Menu", font=("Times New Roman", 30, "bold")).place(
    x=220, y=20
)

Label(root, text="Donuts(£2):").place(x=150, y=90)
Label(root, text="Muffins(£3):").place(x=150, y=120)
Label(root, text="Coffee(£4):").place(x=150, y=150)

s1 = Spinbox(root, values=("0", "1", "2", "3", "4", "5"))
s1.place(x=230, y=90)
s2 = Spinbox(root, values=("0", "1", "2", "3", "4", "5"))
s2.place(x=230, y=120)
s3 = Spinbox(root, values=("0", "1", "2", "3", "4", "5"))
s3.place(x=230, y=150)


def place_order():
    donuts = s1.get()
    muffins = s2.get()
    coffee = s3.get()
    print("Donuts:", donuts)
    print("Muffins:", muffins)
    print("Coffee:", coffee)


order_btn = ttk.Button(
    root,
    text="Place Order",
    width=30,
    command=place_order,
)
order_btn.place(x=150, y=300)


root.mainloop()
