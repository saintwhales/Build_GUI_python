from tkinter import *

root = Tk()
root.title("Movie List")
root.geometry("400x400")

Label(root, text="Movie Collection").place(x=200, y=50)

frame = Frame(root, bg="purple", bd=3, width=500, height=500)
frame.place(x=200, y=200)
Label(frame, text="Select a Movie", bg="purple").place(x=200, y=100)
listbox = Listbox(frame, height=8, width=25, selectmode=MULTIPLE)
listbox.place(x=200, y=300)
movies = [
    "Avengers Doomsday",
    "Sonic 3",
    "Avatar",
    "Mision Imposible",
    "Harry Potter",
    "Dune",
    "The Lion King",
    "Iron Man",
    "Spider-Man",
    "Kung Fu Panda",
]

for movies in movies:
    listbox.insert(END, movies)
scrollbar = Scrollbar(frame)
scrollbar.pack(side=RIGHT, fill=Y)
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)


def select_movie():
    selected = listbox.curselection()
    if selected:
        titles = []
        for index in selected:
            movie = listbox.get(index)
            titles.append(movie)
        result.config(text="Selected movies: \n" + "\n".join(titles))
    else:
        result.config(text="please select atleast one movie !")


Button(root, text="Selected Movies", command=select_movie).pack()
result = Label(root, text="")
result.pack()
root.mainloop()
