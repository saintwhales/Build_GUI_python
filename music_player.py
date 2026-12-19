from tkinter import *

root = Tk()
root.title("Music Player")
root.geometry("350x350")

frame1 = Frame(root, bd=3)
frame1.pack(padx=20, pady=20)
Label(frame1, text="Now Playing").pack()
listbox = Listbox(frame1, height=8, width=25)
listbox.pack(side=LEFT)
songs = [
    "Song 1 - The Into",
    "Song 2 - Cool Beats",
    "Song 3 - Python Rap",
    "Song 4 - Coding LoFi",
    "Song 5 - Outro",
]

for song in songs:
    listbox.insert(END, song)

status = Label(root, text="Select a song to play")
status.pack()


def play():

    selected = listbox.curselection()
    if selected:

        playsong = listbox.get(selected[0])
        status.config(text="Now PLaying: " + playsong)


def pause():

    selected = listbox.curselection()
    if selected:

        pausesong = listbox.get(selected[0])
        status.config(text="Song Paused :  " + pausesong)


def next():
    selected = listbox.curselection()

    if selected:
        currentindex = selected[0]

        if currentindex < listbox.size() - 1:
            nextindex = currentindex + 1
        else:
            nextindex = 0

    else:
        nextindex = 0

    listbox.selection_clear(0, END)
    listbox.selection_set(nextindex)
    listbox.activate(nextindex)

    playsong = listbox.get(nextindex)
    status.config(text="Now Playing: " + playsong)


frame2 = Frame(root, bd=3)
frame2.pack(padx=20, pady=20)

Button(frame2, text="Play", command=play).pack()
Button(frame2, text="Pause", command=pause).pack()
Button(frame2, text="Next", command=next).pack()

root.mainloop()
