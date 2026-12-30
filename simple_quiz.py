from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Python Quiz")
root.geometry("300x200")

Label(
    root, text="Which keyword defines a function in Python?", font=("Arial", 14)
).pack(pady=7)


def correct():
    messagebox.showinfo("showinfo", "Correct Answer!")


def incorrect():
    messagebox.showinfo("showinfo", "Wrong! Try again.")


def_btn = Button(root, text="def", command=correct)
def_btn.pack(pady=7)

function_btn = Button(root, text="function", command=incorrect)
function_btn.pack(pady=7)

root.mainloop()
