from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Security Check")
root.geometry("400x250")

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Custom.TButton",
    background="blue",
    foreground="white",
)

Label(root, text="Enter PIN Code").place(x=150, y=60)

pin_entry = Entry(root, width=20, show="*", bd=5)
pin_entry.place(x=110, y=100)

root.mainloop()
