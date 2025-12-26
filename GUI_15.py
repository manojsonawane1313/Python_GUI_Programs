from tkinter import *

def func(event):
    print(f"Function is working. Coordinates: {event.x}, {event.y}")

def fuck2(event):
    print("plese click twice for exit")

root = Tk()
root.geometry("700x550")
root.title("Events in Tkinter")

widget = Button(root, text="Click me")
widget.pack()

close=Button(root,text="close widndow")
close.pack()

# Bind the left mouse button click event to the `func` function
widget.bind("<Button-1>", func)
close.bind("<Button-1>",fuck2)
close.bind("<Double-1>", quit)


root.mainloop()
