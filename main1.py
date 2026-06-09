#Event Handling
from tkinter import *

window = Tk()
window.geometry("100x200")
window.title("Event Handler")

#Event handler for key press
def handle_keypress(event):
    print(event.char)

#Bind window to keypress event
window.bind("<Key>", handle_keypress)

#Event handler for mouse click
def handle_click(event):
    print("\nThe button was clicked!!!")

#Bind button to mouse click event
button = Button(text = "Click Me")
button.pack()
button.bind("<Button-1>", handle_click)

window.mainloop()