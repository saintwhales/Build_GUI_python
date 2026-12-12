from tkinter import *

root = Tk()
root.title("Student Selector")
root.geometry("350x350")

frame = Frame(root, bg="lightblue", bd=3)
frame.pack(padx=20, pady=20)
Label(frame, text="Select a Student", bg="lightblue").pack()
listbox = Listbox(frame, height=8, width=25, selectmode=MULTIPLE)
listbox.pack(side=LEFT)
students = [
    "Aarav",
    "Amelia",
    "Thomas",
    "Matthew",
    "Oliver",
    "Sam",
    "Henry",
    "Alex",
    "James",
    "Laolu",
    "Zara",
]

for students in students:
    listbox.insert(END, students)
scrollbar = Scrollbar(frame)
scrollbar.pack(side=RIGHT, fill=Y)
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)


def select_student():
    selected = listbox.curselection()
    if selected:
        names = []
        for index in selected:
            name = listbox.get(index)
            names.append(name)
        result.config(text="Selected Stduents: \n" + "\n".join(names))
    else:
        result.config(text="please select atleast one student !")


Button(root, text="Selected Student", command=select_student).pack()
result = Label(root, text="")
result.pack()
root.mainloop()
