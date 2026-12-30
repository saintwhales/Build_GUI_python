from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Shopping Cart")
root.geometry("400x450")

header = Frame(root, bd=3)
header.pack(padx=20, pady=20)
Label(header, text="Your Items", font=("Ariel", 30, "bold")).pack()

content = Frame(root, bd=3)
content.pack(padx=20, pady=20)
listbox = Listbox(content, height=10, width=25, selectmode=MULTIPLE)
listbox.pack(side=LEFT)
items = [
    " Item 1",
    " Item 2",
    " Item 3",
    " Item 4",
    " Item 5",
    " Item 6",
    " Item 7",
    " Item 8",
    " Item 9",
    " Item 10",
    " Item 11",
    " Item 12",
    " Item 13",
    " Item 14",
    " Item 15",
    " Item 16",
    " Item 17",
    " Item 18",
    " Item 19",
    " Item 20",
]

for items in items:
    listbox.insert(END, items)

scrollbar = Scrollbar(content)
scrollbar.pack(side=RIGHT, fill=Y)
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

action = Frame(root, bd=3, bg="grey")
action.pack(padx=20, pady=20, side=BOTTOM, fill=X)

style = ttk.Style()
style.theme_use("clam")
style.configure("Yellow.TButton", background="yellow", foreground="black", padding=15)

ttk.Button(action, text="CHECKOUT", style="Yellow.TButton").pack(padx=10)


root.mainloop()
