from tkinter import *
from tkinter.ttk import *

root = Tk()
root.title("My Notepad")
menubar = Menu(root)
file = Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=file)
file.add_command(label="New", command=None)
file.add_command(label="Save", command=None)
file.add_separator()
file.add_command(label="Exit", command=root.destroy)

edit = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Edit", menu=edit)
edit.add_command(label="Cut", command=None)
edit.add_command(label="Copy", command=None)
edit.add_command(label="Paste", command=None)

root.config(menu=menubar)

mainloop()
