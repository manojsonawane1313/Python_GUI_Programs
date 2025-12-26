
from tkinter import*
from PIL import ImageTk
from PIL import Image


root = Tk()
root.geometry("800x600")

image=Image.open("pic.jpg")
photo=ImageTk.PhotoImage(image)
label=Label(image=photo)
label.pack()


root.mainloop()
