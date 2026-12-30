from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Secure Login")
root.geometry("300x250")


def login():
    username = user_entry.get()
    password = pass_entry.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "Fields cannot be empty!")
    else:
        messagebox.showinfo("Login Success", f"Welcome, {username}!")


user_label = Label(root, text="Username:", font=("Arial", 12))
user_label.pack(pady=5)

user_entry = Entry(root, width=25)
user_entry.pack(pady=5)

pass_label = Label(root, text="Password:", font=("Arial", 12))
pass_label.pack(pady=5)

pass_entry = Entry(root, width=25, show="*")
pass_entry.pack(pady=5)

login_btn = Button(root, text="Login", bg="lightgreen", command=login)
login_btn.pack(pady=15)

root.mainloop()
