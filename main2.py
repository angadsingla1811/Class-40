#Learning about message box

from tkinter import *
from tkinter import messagebox

window = Tk()
window.geometry("100x200")
window.title("Stay Alert!!!")

def msg():
    messagebox.showwarning("Alert!", "Virus Found!")

button = Button(text="Find Virus", command = msg)
button.place(x=30, y=80)

window.mainloop()